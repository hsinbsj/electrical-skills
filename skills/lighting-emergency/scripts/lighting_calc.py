#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""照明计算辅助：灯具数量（利用系数法）、LPD 与回路限额校核（纯算术，不引入新判据数值）。

数值来源（见 SKILL.md，带标准条号）：
- 灯数 N = E·S / (Φ·U·K)，取整向上（场景 1 第 3 步）
- LPD = ΣP / S（场景 1 第 4 步）
- 正常照明单相分支回路：电流 ≤16A、光源数或 LED 灯具数 ≤25 个（GB/T 50034-2024 7.2.2）
- 应急照明配电回路：灯具 ≤60 只、功率总和 ≤回路额定功率的 80%、A 型回路 ≤6A、B 型 ≤10A（GB 51309-2018 3.3.5、3.3.6）

用法示例：
  python3 scripts/lighting_calc.py --mode count --illuminance 300 --area 100 --flux 3000 --util 0.5 --maintenance 0.8
  python3 scripts/lighting_calc.py --mode lpd --area 100 --total-watts 800
  python3 scripts/lighting_calc.py --mode circuit --circuit-type normal --current 12 --lamps 20
  python3 scripts/lighting_calc.py --selftest
"""
import argparse
import math
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

NORMAL_MAX_CURRENT = 16.0
NORMAL_MAX_LAMPS = 25
EMERGENCY_MAX_LAMPS = 60
EMERGENCY_MAX_CURRENT = {"emergency-a": 6.0, "emergency-b": 10.0}
EMERGENCY_MAX_POWER_RATIO = 0.8


def lamp_count(illuminance: float, area: float, flux: float, util: float, maintenance: float) -> int:
    """N = E·S / (Φ·U·K)，向上取整。"""
    raw = illuminance * area / (flux * util * maintenance)
    return math.ceil(raw)


def lpd(total_watts: float, area: float) -> float:
    """LPD = ΣP / S（W/m²）。"""
    return total_watts / area


def circuit_check(circuit_type: str, current: float, lamps: int, total_watts=None, rated_watts=None):
    """返回 (是否通过, 结论列表)。"""
    notes = []
    ok = True
    if circuit_type == "normal":
        if current > NORMAL_MAX_CURRENT:
            ok = False
            notes.append(f"电流 {current}A > {NORMAL_MAX_CURRENT}A 限额（GB/T 50034-2024 7.2.2）")
        if lamps > NORMAL_MAX_LAMPS:
            ok = False
            notes.append(f"灯具数 {lamps} > {NORMAL_MAX_LAMPS} 个限额（GB/T 50034-2024 7.2.2）")
    else:
        max_cur = EMERGENCY_MAX_CURRENT[circuit_type]
        if current > max_cur:
            ok = False
            notes.append(f"电流 {current}A > {max_cur}A 限额（GB 51309-2018 3.3.6）")
        if lamps > EMERGENCY_MAX_LAMPS:
            ok = False
            notes.append(f"灯具数 {lamps} > {EMERGENCY_MAX_LAMPS} 只限额（GB 51309-2018 3.3.5）")
        if total_watts is not None and rated_watts is not None:
            ratio = total_watts / rated_watts
            if ratio > EMERGENCY_MAX_POWER_RATIO:
                ok = False
                notes.append(
                    f"功率总和 {total_watts}W 占回路额定 {rated_watts}W 的 {ratio:.0%} > 80%（GB 51309-2018 3.3.6）"
                )
    return ok, notes


def selftest() -> int:
    # 灯数：300lx、100m²、Φ=3000lm、U=0.5、K=0.8 → 30000/1200 = 25 盏
    assert lamp_count(300, 100, 3000, 0.5, 0.8) == 25
    # 300lx、100m²、Φ=4000lm、U=0.6、K=0.8 → 30000/1920 = 15.625 → 16 盏
    assert lamp_count(300, 100, 4000, 0.6, 0.8) == 16
    # LPD：800W / 100m² = 8.0 W/m²
    assert abs(lpd(800, 100) - 8.0) < 1e-9
    # 正常照明回路：12A / 20 盏 → 通过；17A → 不通过；26 盏 → 不通过
    assert circuit_check("normal", 12, 20)[0]
    assert not circuit_check("normal", 17, 20)[0]
    assert not circuit_check("normal", 12, 26)[0]
    # 应急 A 型回路：5A / 50 盏 → 通过；7A → 不通过；61 盏 → 不通过；功率 90/100W → 不通过
    assert circuit_check("emergency-a", 5, 50)[0]
    assert not circuit_check("emergency-a", 7, 50)[0]
    assert not circuit_check("emergency-a", 5, 61)[0]
    assert not circuit_check("emergency-a", 5, 50, 90, 100)[0]
    assert circuit_check("emergency-a", 5, 50, 80, 100)[0]
    # 应急 B 型回路：9A / 50 盏 → 通过；11A → 不通过
    assert circuit_check("emergency-b", 9, 50)[0]
    assert not circuit_check("emergency-b", 11, 50)[0]
    print("selftest ok: count(300lx,100m²,3000lm,0.5,0.8)=25 ; LPD(800W,100m²)=8.0 W/m² ; circuit limits verified")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="照明计算：灯具数量 / LPD / 回路限额")
    ap.add_argument("--selftest", action="store_true", help="运行内置自检")
    ap.add_argument("--mode", choices=["count", "lpd", "circuit"], help="count=灯数，lpd=照明功率密度，circuit=回路限额")
    ap.add_argument("--illuminance", type=float, help="照度标准值 lx")
    ap.add_argument("--area", type=float, help="面积 m²")
    ap.add_argument("--flux", type=float, help="单灯光通量 lm")
    ap.add_argument("--util", type=float, help="利用系数 U")
    ap.add_argument("--maintenance", type=float, help="维护系数 K")
    ap.add_argument("--lamp-watts", type=float, help="单灯输入功率 W")
    ap.add_argument("--lamps", type=int, help="灯具数量")
    ap.add_argument("--total-watts", type=float, help="灯具功率总和 W")
    ap.add_argument("--rated-watts", type=float, help="回路额定功率 W（应急功率占比校核用）")
    ap.add_argument("--current", type=float, help="回路计算电流 A")
    ap.add_argument("--circuit-type", choices=["normal", "emergency-a", "emergency-b"], default="normal")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if not args.mode:
        ap.error("需要 --mode（count / lpd / circuit），或使用 --selftest")

    if args.mode == "count":
        missing = [k for k in ("illuminance", "area", "flux", "util", "maintenance") if getattr(args, k) is None]
        if missing:
            ap.error("count 模式需要 --illuminance --area --flux --util --maintenance")
        n = lamp_count(args.illuminance, args.area, args.flux, args.util, args.maintenance)
        raw = args.illuminance * args.area / (args.flux * args.util * args.maintenance)
        print(f"N = E·S/(Φ·U·K) = {args.illuminance}×{args.area}/({args.flux}×{args.util}×{args.maintenance}) = {raw:.2f} → 取 {n} 盏")
        print("注：U 取厂家配光资料利用系数、K 按污染程度取，均为设计取值，脚本不判定其合理性。")
    elif args.mode == "lpd":
        total = args.total_watts
        if total is None and args.lamp_watts is not None and args.lamps is not None:
            total = args.lamp_watts * args.lamps
        if total is None or args.area is None:
            ap.error("lpd 模式需要 --area 与 --total-watts（或 --lamp-watts + --lamps）")
        val = lpd(total, args.area)
        print(f"LPD = ΣP/S = {total}W / {args.area}m² = {val:.2f} W/m²")
        print("对照 GB 55015-2021 表 3.3.7 的限值（现行值）与 GB/T 50034-2024 6.3 目标值，限值以标准原文/参考文件为准。")
    else:
        if args.current is None or args.lamps is None:
            ap.error("circuit 模式需要 --current 与 --lamps")
        ok, notes = circuit_check(args.circuit_type, args.current, args.lamps, args.total_watts, args.rated_watts)
        print(f"回路类型={args.circuit_type}，电流={args.current}A，灯具数={args.lamps}")
        if ok:
            print("结论：通过（未超过对应回路的电流、灯具数与功率占比限额）")
        else:
            print("结论：不通过")
            for n in notes:
                print("  - " + n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
