#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""伺服调参计算：电子齿轮比、惯量比与再生电阻估算（纯算术脚本，不引入新判据数值）。

数值来源（见 SKILL.md「调参计算」）：
- 电子齿轮比：CMX / CDV = 编码器每转反馈脉冲数 ÷ 电机每转所需指令脉冲数
  每转所需指令脉冲数 = (丝杠导程 mm × 1000 ÷ 减速比 i) ÷ 指令单位 µm
  例：导程 10mm、指令单位 1µm、直连 → 10000 脉冲/转；17bit(131072) → 8192/625；24bit(16777216) → 1048576/625
- 惯量比：负载惯量 / 电机转子惯量；高动态应用 ≤10 倍，一般应用 ≤30 倍（经验判据，以电机规格书为准）
- 再生：E ≈ 0.5 × J_total × ω²；P ≈ E × 每秒减速次数 × 0.85（工程估算，0.85 为再生效率经验折减）
  电阻额定功率 ≥ P ÷ 电阻利用系数（系数查电阻厂家样本/驱动器手册，本脚本不内置）；频繁启停留 50% 余量

用法示例：
  python3 scripts/servo_calc.py --mode gear --encoder-ppr 131072 --lead 10 --unit-um 1
  python3 scripts/servo_calc.py --mode inertia --j-load 20e-4 --j-motor 1e-4
  python3 scripts/servo_calc.py --mode regen --j-total 10e-4 --rpm 3000 --per-second 2
  python3 scripts/servo_calc.py --selftest
"""
import argparse
import math
import sys
from fractions import Fraction

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HIGH_DYNAMIC_RATIO = 10.0  # 高动态应用 ≤10 倍（经验判据）
GENERAL_RATIO = 30.0  # 一般应用 ≤30 倍（经验判据）
REGEN_EFFICIENCY = 0.85  # 再生效率系数估算


def gear_ratio(encoder_ppr: int, lead_mm: float, unit_um: float, reduction: float = 1.0):
    """返回约分后的 (CMX, CDV)。"""
    if encoder_ppr <= 0 or lead_mm <= 0 or unit_um <= 0 or reduction <= 0:
        raise ValueError("编码器每转脉冲数、导程、指令单位、减速比均需 > 0")
    pulses_per_rev = (lead_mm * 1000.0 / reduction) / unit_um
    frac = Fraction(encoder_ppr, 1) / Fraction(pulses_per_rev).limit_denominator(10 ** 9)
    return frac.numerator, frac.denominator


def inertia_verdict(ratio: float):
    if ratio <= HIGH_DYNAMIC_RATIO:
        return "满足高动态应用（≤10 倍）"
    if ratio <= GENERAL_RATIO:
        return "仅满足一般应用（≤30 倍），高动态场合偏大"
    return "超过 30 倍经验上限：增益难上调、易震荡/过载，需加减速机或加大电机（以规格书允许值为准）"


def regen_energy(j_total: float, rpm: float) -> float:
    """单次减速再生能量 E ≈ 0.5 × J × ω²（J）。"""
    omega = rpm * 2.0 * math.pi / 60.0
    return 0.5 * j_total * omega * omega


def regen_power(energy_j: float, per_second: float, eff: float = REGEN_EFFICIENCY) -> float:
    """平均再生功率 P ≈ E × 每秒减速次数 × 0.85（W）。"""
    return energy_j * per_second * eff


def selftest() -> int:
    # 电子齿轮比：导程 10mm、指令单位 1µm、直连 → 10000 脉冲/转
    assert gear_ratio(131072, 10, 1) == (8192, 625)
    assert gear_ratio(16777216, 10, 1) == (1048576, 625)
    # 减速比 i=5、导程 10mm → 每转指令 2000 脉冲；17bit → 131072/2000 = 8192/125
    assert gear_ratio(131072, 10, 1, 5) == (8192, 125)
    # 惯量比：20 倍 → 一般应用；5 倍 → 高动态；40 倍 → 超限
    assert "一般应用" in inertia_verdict(20.0)
    assert "高动态" in inertia_verdict(5.0)
    assert "超过 30 倍" in inertia_verdict(40.0)
    # 再生：J=0.001 kg·m²、3000r/min → ω=314.16 rad/s → E≈49.3 J；每秒 2 次 → P≈83.9 W
    e = regen_energy(10e-4, 3000)
    assert abs(e - 49.35) < 0.1, e
    p = regen_power(e, 2)
    assert abs(p - 83.9) < 0.2, p
    print(
        f"selftest ok: gear(17bit,lead10,1µm)=8192/625 ; gear(24bit)=1048576/625 ; "
        f"E(J=0.001,3000rpm)={e:.1f}J ; P(2/s)={p:.1f}W"
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="伺服调参计算：电子齿轮比 / 惯量比 / 再生电阻估算")
    ap.add_argument("--selftest", action="store_true", help="运行内置自检")
    ap.add_argument("--mode", choices=["gear", "inertia", "regen"], help="gear=电子齿轮比，inertia=惯量比，regen=再生能量与功率")
    # gear
    ap.add_argument("--encoder-ppr", type=int, help="编码器每转反馈脉冲数（查手册：17bit=131072、22bit=4194304、24bit=16777216）")
    ap.add_argument("--lead", type=float, help="丝杠导程 mm（或每转直线位移 mm）")
    ap.add_argument("--unit-um", type=float, help="指令单位 µm（如 1µm 填 1，0.1µm 填 0.1）")
    ap.add_argument("--reduction", type=float, default=1.0, help="减速比 i（电机转 i 圈机构转 1 圈，默认 1 直连）")
    # inertia
    ap.add_argument("--j-load", type=float, help="折算到电机轴的负载惯量 kg·m²")
    ap.add_argument("--j-motor", type=float, help="电机转子惯量 kg·m²")
    # regen
    ap.add_argument("--j-total", type=float, help="总惯量（电机 + 折算负载）kg·m²")
    ap.add_argument("--rpm", type=float, help="减速前转速 r/min")
    ap.add_argument("--per-second", type=float, help="每秒减速次数")
    ap.add_argument("--utilization", type=float, help="电阻利用系数（查厂家样本/手册，不填则只给平均再生功率 P）")
    ap.add_argument("--frequent", action="store_true", help="频繁启停场合：结果再留 50%% 余量")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if not args.mode:
        ap.error("需要 --mode（gear / inertia / regen），或使用 --selftest")

    if args.mode == "gear":
        if args.encoder_ppr is None or args.lead is None or args.unit_um is None:
            ap.error("gear 模式需要 --encoder-ppr --lead --unit-um（可选 --reduction）")
        pulses = (args.lead * 1000.0 / args.reduction) / args.unit_um
        cmx, cdv = gear_ratio(args.encoder_ppr, args.lead, args.unit_um, args.reduction)
        print(f"电机每转指令脉冲数 = ({args.lead}mm × 1000 ÷ {args.reduction}) ÷ {args.unit_um}µm = {pulses:.4g} 脉冲/转")
        print(f"CMX/CDV = {args.encoder_ppr} ÷ {pulses:.4g} = {cmx}/{cdv}")
        print("注：编码器每转脉冲数以本机型手册为准；CMX/CDV 的可设置范围与约分规则以驱动器手册为准。")
    elif args.mode == "inertia":
        if args.j_load is None or args.j_motor is None:
            ap.error("inertia 模式需要 --j-load --j-motor")
        if args.j_motor <= 0:
            ap.error("--j-motor 需 > 0")
        ratio = args.j_load / args.j_motor
        print(f"惯量比 = J_load / J_motor = {args.j_load:g} / {args.j_motor:g} = {ratio:.1f}")
        print(f"判定：{inertia_verdict(ratio)}")
        print("注：判据为经验值，各厂商规格书给出的允许负载惯量比不同，以电机规格书为准。")
    else:
        if args.j_total is None or args.rpm is None or args.per_second is None:
            ap.error("regen 模式需要 --j-total --rpm --per-second")
        e = regen_energy(args.j_total, args.rpm)
        p = regen_power(e, args.per_second)
        print(f"ω = {args.rpm} × 2π / 60 = {args.rpm * 2 * math.pi / 60:.1f} rad/s")
        print(f"单次减速再生能量 E ≈ 0.5 × J × ω² = {e:.1f} J")
        print(f"平均再生功率 P ≈ E × 每秒减速次数 × 0.85 = {p:.1f} W")
        target = p
        if args.frequent:
            target = p * 1.5
            print(f"频繁启停留 50% 余量：{target:.1f} W")
        if args.utilization is not None:
            if args.utilization <= 0:
                ap.error("--utilization 需 > 0")
            print(f"电阻额定功率 ≥ {target:.1f} ÷ {args.utilization} = {target / args.utilization:.1f} W")
        else:
            print("电阻额定功率 ≥ P ÷ 电阻利用系数（系数查电阻厂家样本/驱动器手册，用 --utilization 传入后本脚本直接算）")
        print("阻值 ≥ 驱动器手册规定的最小允许值，只可大不可小；接线前查该机型手册端子图。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
