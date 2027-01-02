#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""负荷计算、变压器容量与无功补偿（纯算术脚本，不引入新判据数值）。

数值来源（见 SKILL.md 场景 1/2/3 与 references/power-distribution.md）：
- 需要系数法：Pjs = Kx × Pe；Qjs = Pjs × tanφ；Sjs = Pjs / cosφ（《工业与民用配电设计手册》）
- 多组同时系数：有功 K∑p 0.85~0.95、无功 K∑q 0.9~0.97（手册）
- 变压器容量 = Sjs / 负载率，向上取标准容量序列；负载率默认 0.75（GB/T 13462-2008 最佳经济运行区上限）
- 标准容量序列（kVA）：100 125 160 200 250 315 400 500 630 800 1000 1250 1600 2000 2500
- 无功补偿：Qc = P × (tanφ1 − tanφ2)；cosφ 0.8→0.95 每 kW 约 0.42 kvar（手册补偿容量表）

用法示例：
  python3 scripts/load_calc.py --power 500 --kx 0.3 --cosphi 0.8
  python3 scripts/load_calc.py --power 500 --kx 0.3 --cosphi 0.8 --comp-to 0.95
  python3 scripts/load_calc.py --group 300,0.3,0.8 --group 200,0.65,0.8 --coef-p 0.9 --coef-q 0.93
  python3 scripts/load_calc.py --selftest
"""
import argparse
import math
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

STANDARD_KVA = [
    100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500,
]
DEFAULT_LOAD_RATE = 0.75  # GB/T 13462-2008 最佳经济运行区上限


def demand(pe_kw: float, kx: float, cosphi: float):
    """单组需要系数法 → (Pjs kW, Qjs kvar, Sjs kVA)。"""
    pjs = pe_kw * kx
    tanphi = math.tan(math.acos(cosphi))
    qjs = pjs * tanphi
    sjs = pjs / cosphi
    return pjs, qjs, sjs


def transformer_size(sjs_kva: float, load_rate: float = DEFAULT_LOAD_RATE) -> int:
    """Sjs / 负载率 向上取标准容量序列。"""
    required = sjs_kva / load_rate
    for kva in STANDARD_KVA:
        if kva >= required - 1e-9:
            return kva
    raise ValueError(f"超出标准容量序列上限 {STANDARD_KVA[-1]} kVA（需求 {required:.1f} kVA），需多台并列")


def compensation(p_kw: float, cos1: float, cos2: float) -> float:
    """Qc = P × (tanφ1 − tanφ2)，kvar。"""
    t1 = math.tan(math.acos(cos1))
    t2 = math.tan(math.acos(cos2))
    return p_kw * (t1 - t2)


def selftest() -> int:
    # 算例：500kW、Kx=0.3、cosφ=0.8 → Pjs=150kW、Sjs=187.5kVA → 变压器 250kVA
    pjs, qjs, sjs = demand(500, 0.3, 0.8)
    assert abs(pjs - 150.0) < 1e-9
    assert abs(sjs - 187.5) < 1e-9
    assert abs(qjs - 150.0 * 0.75) < 1e-6
    assert transformer_size(sjs) == 250
    # 200kVA 需求 → 200/0.75 = 266.7 → 315kVA
    assert transformer_size(200) == 315
    # 刚好等于标准容量：150/0.75 = 200 → 200kVA
    assert transformer_size(150) == 200
    # 补偿：cosφ 0.8→0.95 每 kW 约 0.42 kvar；500kW → 约 210.7 kvar
    per_kw = compensation(1.0, 0.8, 0.95)
    assert abs(per_kw - 0.4213) < 1e-3, per_kw
    qc = compensation(500, 0.8, 0.95)
    assert abs(qc - 210.66) < 0.5, qc
    # 无需补偿
    assert abs(compensation(500, 0.95, 0.95)) < 1e-9
    print(
        f"selftest ok: Pjs(500kW,Kx0.3)=150kW ; Sjs=187.5kVA -> {transformer_size(sjs)}kVA ; "
        f"Qc(500kW,0.8->0.95)={qc:.1f}kvar"
    )
    return 0


def parse_group(text: str):
    parts = [p.strip() for p in text.split(",")]
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("--group 格式为 Pe,Kx,cosφ，例如 300,0.3,0.8")
    pe, kx, cosphi = (float(x) for x in parts)
    if cosphi <= 0 or cosphi > 1:
        raise argparse.ArgumentTypeError("cosφ 需在 (0, 1] 之间")
    return pe, kx, cosphi


def main() -> int:
    ap = argparse.ArgumentParser(description="负荷计算（需要系数法）/ 变压器容量 / 无功补偿")
    ap.add_argument("--selftest", action="store_true", help="运行内置自检")
    ap.add_argument("--power", type=float, help="设备组总功率 Pe kW（单组模式）")
    ap.add_argument("--kx", type=float, help="需要系数 Kx（单组模式，查手册或经验取值）")
    ap.add_argument("--cosphi", type=float, default=0.8, help="功率因数 cosφ（单组模式，默认 0.8）")
    ap.add_argument("--group", action="append", type=parse_group, help="多组模式：Pe,Kx,cosφ，可重复")
    ap.add_argument("--coef-p", type=float, default=0.9, help="有功同时系数 K∑p（多组模式，手册 0.85~0.95，默认 0.9）")
    ap.add_argument("--coef-q", type=float, default=0.93, help="无功同时系数 K∑q（多组模式，手册 0.9~0.97，默认 0.93）")
    ap.add_argument("--load-rate", type=float, default=DEFAULT_LOAD_RATE, help="变压器负载率上限（默认 0.75，GB/T 13462-2008 最佳经济运行区上限）")
    ap.add_argument("--comp-to", type=float, help="补偿后目标功率因数（给定时计算 Qc）")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    if args.group:
        p_sum = q_sum = s_sum = 0.0
        for i, (pe, kx, cosphi) in enumerate(args.group, 1):
            pjs, qjs, sjs = demand(pe, kx, cosphi)
            p_sum += pjs
            q_sum += qjs
            s_sum += sjs
            print(f"组 {i}：Pe={pe}kW，Kx={kx}，cosφ={cosphi} → Pjs={pjs:.1f}kW，Qjs={qjs:.1f}kvar，Sjs={sjs:.1f}kVA")
        pjs = p_sum * args.coef_p
        qjs = q_sum * args.coef_q
        sjs = math.hypot(pjs, qjs)
        print(
            f"合计（K∑p={args.coef_p}，K∑q={args.coef_q}）：Pjs={pjs:.1f}kW，Qjs={qjs:.1f}kvar，Sjs={sjs:.1f}kVA"
        )
        print("注：同时系数取值见手册区间；组数少、同时运行概率高时取上限。")
    elif args.power is not None and args.kx is not None:
        if args.cosphi <= 0 or args.cosphi > 1:
            ap.error("--cosphi 需在 (0, 1] 之间")
        pjs, qjs, sjs = demand(args.power, args.kx, args.cosphi)
        print(f"Pjs = Pe × Kx = {args.power} × {args.kx} = {pjs:.1f} kW")
        print(f"Qjs = Pjs × tanφ = {qjs:.1f} kvar")
        print(f"Sjs = Pjs / cosφ = {sjs:.1f} kVA")
    else:
        ap.error("需要 --power + --kx（单组），或 --group（多组），或 --selftest")

    if args.load_rate <= 0 or args.load_rate > 1:
        ap.error("--load-rate 需在 (0, 1] 之间")
    try:
        kva = transformer_size(sjs, args.load_rate)
        required = sjs / args.load_rate
        print(
            f"变压器：Sjs / {args.load_rate} = {required:.1f} kVA → 向上取标准容量 {kva} kVA（序列 100~2500 kVA）"
        )
        if kva == 2500 and required > 2500:
            print("提示：需求超过单台 2500kVA，需多台并列或提高电压等级。")
        print("注：容量结果未含扩容余量（经验 10%~40%）与大电机启动压降校验（GB 50055-2011 2.2.2），按场景 2 另行修正。")
    except ValueError as exc:
        print(f"变压器：{exc}")

    if args.comp_to is not None:
        if not (0 < args.comp_to <= 1):
            ap.error("--comp-to 需在 (0, 1] 之间")
        qc = compensation(pjs, args.cosphi, args.comp_to)
        print(f"无功补偿：Qc = P × (tanφ1 − tanφ2) = {pjs:.1f} × ({math.tan(math.acos(args.cosphi)):.3f} − {math.tan(math.acos(args.comp_to)):.3f}) = {qc:.1f} kvar")
        print("注：cosφ 0.8→0.95 约 0.42 kvar/kW（手册补偿容量表）；补偿分组与投切方式按设计确定。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
