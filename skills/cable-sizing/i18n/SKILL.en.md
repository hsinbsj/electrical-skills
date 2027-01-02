---
name: cable-sizing
description: Cable and circuit-breaker sizing: ampacity verification, voltage-drop calculation, breaker/contactor coordination, tray routing, and budget estimation. Use when the user asks how to size a cable, what cable to use for a given power, how to select a circuit breaker, how to correct ampacity for conduit, how to handle excessive voltage drop, or how to estimate cable cost. Not for high-voltage transmission line design, protection coordination/setting calculations, or specific equipment fault diagnosis.
---

# Cable Cross-Section Selection and Circuit-Breaker Coordination

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a directly usable cable-sizing and breaker-coordination workflow: three-principle verification, quick-reference tables, voltage-drop formula, installation methods, construction requirements, and a budget template. Construction and acceptance are carried out by licensed personnel in accordance with GB50303.

## Core principles

1. **All three principles must be satisfied simultaneously**: ampacity ≥ calculated current (with derating factors) → voltage drop ≤5% (common control value; tighter for lighting/long runs per the applicable code) → adequate mechanical strength.
2. **Breaker and cable protect each other**: per GB 50054-2011 Clause 6.3.3, take IB ≤ In ≤ Iz (breaker rating not less than calculated current and not greater than cable ampacity; never allow "oversized breaker, undersized cable"). In practice an additional 1.2~1.3 margin is often left; this is empirical practice, not a mandatory code requirement.
3. **Beyond 100m, voltage drop is often the deciding factor** (empirical; subject to actual calculation).
4. **Use Type D tripping for motor circuits** (GB/T 10963.1: instantaneous 10~20 × In; some manufacturers mark 10~14 ×), Type C for lighting/socket circuits.
5. **Safety red line**: de-energize before work; RCD protection is mandatory in damp locations and for handheld tools (≤30mA, ≤0.1s, GB/T 13955-2017 5.7 a); see clause 4.4 of that standard for RCDs in damp locations).
6. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- High-voltage transmission lines, protection coordination/setting for distribution systems — licensed scope, give direction only
- Specific equipment fault diagnosis — see the corresponding troubleshooting skill
- Cable installation workmanship — give direction only; do not supervise on-site construction

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| Cable and breaker for a given motor power | Scenario 1 |
| Derating for ambient temperature, grouping, or conduit | Scenario 2 |
| Voltage drop on a long run | Scenario 3 |
| Selection and routing for damp, hot, explosive, or fire circuits | Scenario 4 |
| Tray spacing, insulation testing, budget | Scenario 5 |
| Exact current, voltage-drop, and breaker check | `scripts/cable_calc.py` |

## When information is unavailable

<!-- shared:lookup-fallback:start -->
Reference material covers common models, frequent entries, and general clauses only. When a model, code, parameter, occupancy, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, code, occupancy, or standard number; answer only from a hit and name the source file.
2. **Then consult official sources online**: Follow the skill-specific channels below; if none are listed, use the general channels (manufacturer manuals and official FAQs, the National Public Service Platform for Standards Information `openstd.samr.gov.cn`, the Ministry of Housing and Urban-Rural Development website, IEC `webstore.iec.ch`).
3. **Rank sources**: Standard and code texts, official manufacturer manuals and test reports may be used directly; distributor pages, design-institute articles, and forum posts are leads only, not conclusions.
4. **Cite the source**: Give the standard and clause number, or the document name and section/link; never cite material you have not opened; where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or the source text, state "unverified", give only diagnostic direction and no specific numbers, and ask the user for the nameplate model, manual page, or source document.

Safety red lines are unaffected: the de-energizing, voltage-verification, and lock-out/tag-out rules in `references/safety.md` always take priority.
<!-- shared:lookup-fallback:end -->

**Skill-specific channels**:

- Standard texts: National Public Service Platform for Standards Information `openstd.samr.gov.cn` (construction standards on the Ministry of Housing and Urban-Rural Development website), IEC standards at `webstore.iec.ch`.
- Ampacity, correction factors, and cable model data: public cable-manufacturer catalogues and equivalent design handbooks.

## Workflow

### Scenario 1: Select cable and breaker by motor power (380V quick reference)

The full 13-step table of "rated current → copper cable → breaker (Type D)" (1.5kW~75kW, Y2-series 4-pole 380V catalogue) is in `references/cable-sizing.md` section 2 and is not duplicated here.

After selecting, check ampacity derating (Scenario 2) and voltage drop (Scenario 3), and verify breaker/cable coordination with GB 50054-2011 6.3.3 (IB ≤ In ≤ Iz); the rule of thumb (380V motor 1kW≈2A) is a coarse estimate only. For exact current and voltage-drop figures use `scripts/cable_calc.py`.

### Scenario 2: Derate ampacity (never use the bare table value)

> Factors are from the ambient-temperature correction tables and grouping/bundling correction factor tables of GB/T 16895.6-2014 (IDT IEC 60364-5-52:2009); for conduit, use the ampacity of installation method B directly instead of multiplying an in-air value by an arbitrary factor.

| Condition | Factor / method |
|---|---|
| Ambient temperature correction (30℃ air baseline, GB/T 16895.6-2014) | PVC: 40℃ ×0.87, 45℃ ×0.79, 50℃ ×0.71; XLPE/EPR: 40℃ ×0.91, 45℃ ×0.87, 50℃ ×0.82 |
| Multi-circuit bundling / side-by-side (same cross-section) | Single layer on surface: 2 circuits ×0.85, 3 ×0.79, 4 ×0.75; enclosed bundle: 2 ×0.80, 3 ×0.70, 4 ×0.65, 6 ×0.57 |
| Conduit installation | Installation method B — use method B ampacity directly; when roughly estimating from the in-air value, use ×0.8 and label it as an estimate |
| Multi-layer touching in cable tray | Standard tables give single-layer bundling factors only; no tabulated factor for multi-layer contact, which derates substantially — calculate per IEC 60287 or manufacturer data |
| Aluminium conductor | About 70%~80% of copper for the same cross-section (for equal ampacity, aluminium cross-section is about 1.3~1.4 × copper) |

(Full explanation in `references/cable-sizing.md`, "Derating factor reference")

### Scenario 3: Voltage-drop check (rule-of-thumb formula)

> Simplified estimate (cosφ = 1): coefficient C derives from C = γ·U²/10⁵ (three-phase), with γ_copper = 53, γ_aluminium = 32 m/(Ω·mm²) (similar simplified formula in 《工业与民用配电设计手册》; different editions use 75~77); for cosφ < 1 this formula underestimates; for exact calculation use ΔU = √3·I·L·(R·cosφ + X·sinφ).

```
ΔU% = P × L / (S × C)
P: power kW   L: length m   S: cross-section mm²
C: three-phase 380V copper 77, aluminium 46.2; single-phase 220V copper 12.8, aluminium 7.7
```
Worked example: 30kW, 150m, 25mm² copper → ΔU% = 30×150/(25×77) = 2.3% <5%, passes
With 10mm² → 5.8% >5%, fails; increase the cross-section.

### Scenario 4: Installation method and environment selection

The full environment → installation method → cable table (general workshop, damp/oily, high temperature, explosive atmosphere, mobile equipment, fire circuits) is in `references/cable-sizing.md` section 3. For explosive atmospheres follow GB50058.

### Scenario 5: Installation and budget essentials

- Tray support spacing: horizontal 1.5m~3m (where the design does not specify, GB 50303-2015), vertical ≤2m; separation between power and weak-current runs ≥300mm; total conductor cross-section in conduit ≤40% of conduit area; tag both cable ends; bending radius by cable type (single-core unarmoured ≥20D, multi-core unarmoured ≥15D, D = outer diameter).
- Conductor colours: L1 yellow, L2 green, L3 red, N light blue, PE green/yellow (never use PE as a phase conductor).
- Insulation test ≥0.5MΩ (GB 50303-2015, circuits below 1kV); "three checks" before energizing (people, tools, grounding conductor); acceptance per GB50303-2015.
- Budget template (ready to apply): transformer → HV/LV switchgear → capacitor compensation → feeder cabinet → cable (with 5%-10% allowance) → tray/conduit → motor circuits → lighting/sockets → grounding → labour and commissioning → design and utility application → basic contingency 5%~8% (feasibility study, subject to local rules).
- Cable quantity = route length × 1.1 + 1-2m allowance at each end; applied capacity = 1.15-1.25 × calculated value (both are empirical estimates at proposal stage, not code or quota requirements).

## Key criteria

- Three principles: derated ampacity ≥ calculated current; ΔU ≤5% (tighter for lighting/long runs per design code); mechanical strength.
- Breaker per GB 50054-2011 6.3.3: IB ≤ In ≤ Iz (calculated current ≤ breaker rating ≤ cable ampacity); a 1.2~1.3 margin is empirical practice.
- Type D tripping for motors / Type C for lighting (GB/T 10963.1); RCD ≤30mA, ≤0.1s (handheld/damp, GB/T 13955-2017 5.7 a)).
- Insulation ≥0.5MΩ (GB 50303-2015); grounding ≤4Ω (protective earthing) / ≤100Ω (dedicated antistatic earth electrode, GB 12158-2024).

## Output format

- **Scenario and risk level** in one sentence
- **Quick-reference table / calculation** (power → current → cross-section → breaker)
- **Verification** (ampacity derating + voltage drop)
- **Installation and safety notes**

## References

- `references/safety.md` — safety red lines (mandatory reading)
- `references/cable-sizing.md` — 13-step ampacity tables, motor pairing tables, installation code, detailed budget template
- `scripts/cable_calc.py` — current, voltage-drop, and breaker-coordination calculator (`--selftest` self-check)
