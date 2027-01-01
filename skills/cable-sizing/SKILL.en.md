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

## When information is unavailable

Reference material covers common models and frequent entries only. When a model, code, parameter, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, or code; answer only from a hit and name the source file.
2. **Then consult official sources online**: Search manufacturer manuals, official FAQs, and standard texts. Official channels: manufacturer websites; the National Public Service Platform for Standards Information `openstd.samr.gov.cn` (does not include construction, environmental protection, or food-safety GB standards — for construction standards use the Ministry of Housing and Urban-Rural Development website); IEC standards at `webstore.iec.ch`.
3. **Rank sources**: Official manuals, official FAQs, and standard texts may be used directly; distributor pages, forum posts, and blogs are leads only, not conclusions.
4. **Cite the source**: Give the document name and section or link; never cite a link you have not opened. Where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or official material, state "unverified", give only diagnostic direction, and ask the user for the nameplate model, manual page, or photo.

Safety red lines are unaffected: the LOTO, discharge, and voltage-verification rules in `references/safety.md` always take priority.

## Workflow

### Scenario 1: Select cable and breaker by motor power (380V quick reference)

> Rated currents are taken from Y2-series 4-pole 380V motor catalogs; cables and breakers are verified against the ampacity tables in `references/cable-sizing.md` and GB 50054-2011 6.3.3 (IB ≤ In ≤ Iz). This table is an excerpt of 13 steps; the full table and sources are in that file.

| Motor power | Rated current | Copper cable | Breaker (Type D) |
|---|---|---|---|
| 1.5kW | 3.7A | 1.5mm² | 6A |
| 7.5kW | 15.6A | 4mm² | 25A |
| 11kW | 22.5A | 6mm² | 32A |
| 15kW | 30.0A | 10mm² | 40A |
| 22kW | 42.9A | 16mm² | 63A |
| 30kW | 58A | 25mm² | 80A |
| 37kW | 70.4A | 35mm² | 100A |
| 45kW | 85A | 50mm² | 125A |
| 55kW | 103A | 70mm² | 160A |
| 75kW | 140A | 95mm² | 200A |

(Full 13-step table in `references/cable-sizing.md`, consistent with the Y2-series 4-pole catalog values; rough rule of thumb: 380V motor 1kW≈2A is only a coarse estimate)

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

| Environment | Method | Material |
|---|---|---|
| General workshop | Tray / raceway | Galvanized steel cable tray |
| Damp, oily | Armoured in conduit | YJV22-0.6/1kV |
| High temperature (smelting / boiler room) | Heat-resistant | YGC silicone rubber (YJV derated at high temperature or replaced) |
| Explosive atmosphere | Explosion-proof tray / conduit | Per GB50058, explosion-proof flexible conduit |
| Mobile equipment | Drag chain / busbar | Drag-chain cable, safety busbar |
| Fire circuits | Fire-resistant | NH-YJV |

### Scenario 5: Installation and budget essentials

- Tray support spacing: horizontal 1.5m~3m (where the design does not specify, GB 50303-2015), vertical ≤2m; separation between power and weak-current runs ≥300mm; total conductor cross-section in conduit ≤40% of conduit area; tag both cable ends; bending radius by cable type (single-core unarmoured ≥20D, multi-core unarmoured ≥15D, D = outer diameter).
- Conductor colours: L1 yellow, L2 green, L3 red, N light blue, PE green/yellow (never use PE as a phase conductor).
- Insulation test ≥0.5MΩ (GB 50303-2015, circuits below 1kV); "three checks" before energizing (people, tools, grounding conductor); acceptance per GB50303-2015.
- Budget template (ready to apply): transformer → HV/LV switchgear → capacitor compensation → feeder cabinet → cable (with 5%-10% allowance) → tray/conduit → motor circuits → lighting/sockets → grounding → labour and commissioning → design and utility application → basic contingency 5%~8% (feasibility study, subject to local rules).
- Cable quantity = route length × 1.1 + 1-2m allowance at each end; applied capacity = 1.15-1.25 × calculated value (both are empirical estimates at proposal stage, not code or quota requirements).

## Key criteria at a glance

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
