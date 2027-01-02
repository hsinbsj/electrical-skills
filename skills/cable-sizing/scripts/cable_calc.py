#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""电缆电流、电压降与断路器配合校核（纯算术脚本，不引入新判据数值）。

数值来源（见 SKILL.md）：
- 电压降简化估算式：ΔU% = P × L / (S × C)（cosφ = 1，场景 3）
- 系数 C：三相 380V 铜 77 / 铝 46.2；单相 220V 铜 12.8 / 铝 7.7
- 断路器与电缆配合：GB 50054-2011 第 6.3.3 条 IB ≤ In ≤ Iz
- 电压降常用控制值：≤5%（照明/长距离按设计规范收紧，用 --limit 覆盖）

用法示例：
  python3 scripts/cable_calc.py --power 7.5 --phase 3p --cosphi 0.85
  python3 scripts/cable_calc.py --power 30 --length 150 --section 25 --breaker 80 --ampacity 95
  python3 scripts/cable_calc.py --selftest
"""
import argparse
import math
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

C_FACTOR = {
    ("3p", "cu"): 77.0,
    ("3p", "al"): 46.2,
    ("1p", "cu"): 12.8,
    ("1p", "al"): 7.7,
}


def rated_current(power_kw: float, phase: str, cosphi: float) -> float:
    """计算电流 IB（A）：三相 380V 或单相 220V。"""
    if phase == "3p":
        return power_kw * 1000.0 / (math.sqrt(3.0) * 380.0 * cosphi)
    return power_kw * 1000.0 / (220.0 * cosphi)


def voltage_drop_pct(power_kw: float, length_m: float, section_mm2: float, phase: str, conductor: str) -> float:
    """电压降百分比（cosφ=1 简化估算式）。"""
    return power_kw * length_m / (section_mm2 * C_FACTOR[(phase, conductor)])


def breaker_check(ib: float, breaker: float, ampacity: float) -> bool:
    """GB 50054-2011 6.3.3：IB ≤ In ≤ Iz。"""
    return ib <= breaker <= ampacity


def selftest() -> int:
    # SKILL.md 场景 3 算例：30kW、150m、25mm² 铜芯 → 2.3% 合格；10mm² → 5.8% 不合格
    d25 = voltage_drop_pct(30, 150, 25, "3p", "cu")
    d10 = voltage_drop_pct(30, 150, 10, "3p", "cu")
    assert round(d25, 1) == 2.3, d25
    assert round(d10, 1) == 5.8, d10
    assert d25 <= 5.0 < d10
    # 三相 380V、15kW、cosφ=0.85 的电流应为 26.8A 左右
    ib = rated_current(15, "3p", 0.85)
    assert 26.0 < ib < 27.5, ib
    # 单相 220V、3kW、cosφ=1 → 13.6A
    assert round(rated_current(3, "1p", 1.0), 1) == 13.6
    # 断路器配合：IB=26.8、In=32、Iz=35 → 通过；In=25 或 Iz=30 → 不通过
    assert breaker_check(ib, 32, 35)
    assert not breaker_check(ib, 25, 35)
    assert not breaker_check(ib, 32, 30)
    print(f"selftest ok: voltage-drop(30kW,150m,25mm²)={d25:.1f}% ; 10mm²={d10:.1f}% ; IB(15kW,3p,0.85)={ib:.1f}A")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="电缆电流 / 电压降 / 断路器配合校核")
    ap.add_argument("--selftest", action="store_true", help="运行内置自检")
    ap.add_argument("--power", type=float, help="有功功率 kW")
    ap.add_argument("--length", type=float, help="线路长度 m（给定时计算电压降）")
    ap.add_argument("--section", type=float, help="导体截面 mm²（给定时计算电压降）")
    ap.add_argument("--phase", choices=["3p", "1p"], default="3p", help="3p=三相 380V（默认），1p=单相 220V")
    ap.add_argument("--conductor", choices=["cu", "al"], default="cu", help="cu=铜（默认），al=铝")
    ap.add_argument("--cosphi", type=float, default=0.85, help="功率因数（默认 0.85，算电流用）")
    ap.add_argument("--limit", type=float, default=5.0, help="电压降控制值 %%（默认 5）")
    ap.add_argument("--breaker", type=float, help="断路器额定/整定电流 A（给定时校核 IB ≤ In ≤ Iz）")
    ap.add_argument("--ampacity", type=float, help="导体修正后载流量 Iz A（配合 --breaker 校核）")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if args.power is None:
        ap.error("需要 --power，或使用 --selftest")

    print(f"计算条件：P={args.power} kW，{args.phase}，{args.conductor}，cosφ={args.cosphi}")
    ib = rated_current(args.power, args.phase, args.cosphi)
    print(f"计算电流 IB = {ib:.1f} A（三相 380V 或单相 220V 按 --phase）")

    if args.length is not None and args.section is not None:
        du = voltage_drop_pct(args.power, args.length, args.section, args.phase, args.conductor)
        verdict = "合格" if du <= args.limit else "不合格（需加大截面或缩短线路）"
        print(f"电压降 ΔU% = P×L/(S×C) = {args.power}×{args.length}/({args.section}×{C_FACTOR[(args.phase, args.conductor)]}) = {du:.2f}%")
        print(f"判据：≤{args.limit}% → {verdict}")
        print("注：简化估算式按 cosφ=1；cosφ<1 时结果偏小，精算用 ΔU=√3·I·L·(R·cosφ+X·sinφ)。")
    else:
        print("未提供 --length 与 --section，跳过电压降校验。")

    if args.breaker is not None and args.ampacity is not None:
        ok = breaker_check(ib, args.breaker, args.ampacity)
        print(f"断路器配合（GB 50054-2011 6.3.3）：IB={ib:.1f}A ≤ In={args.breaker}A ≤ Iz={args.ampacity}A → {'通过' if ok else '不通过'}")
    else:
        print("未同时提供 --breaker 与 --ampacity，跳过断路器配合校核。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
