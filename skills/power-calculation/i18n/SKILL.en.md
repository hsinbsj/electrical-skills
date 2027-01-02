---
name: power-calculation
description: Electrical load calculation and transformer selection: demand-factor method, apparent/active/reactive power, transformer capacity selection and standard capacity series, and power-factor compensation sizing. Use when the user asks how to calculate load, what transformer capacity to choose, how much kvar of reactive compensation to install, or how to plan distribution-room capacity. Not for cable cross-section selection, protection-setting calculations, or equipment fault diagnosis.
---

# Electrical Load Calculation and Transformer Selection

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a directly applicable calculation and selection workflow: formulas, coefficient values, worked examples, standard capacity series, and numeric criteria. Results are for proposal estimation; **formal design and energization are carried out by licensed organizations per GB codes**.

## Core principles

1. **Safety and compliance boundary**: for distribution-system modifications, protection settings, acceptance/energization, or HV schemes, provide options and calculation logic while stating that design, construction, and acceptance must follow GB codes by licensed organizations; HV switching requires two people with an operating ticket.
2. **Give formula + worked example + reference range**: same for capacity, conductor size, and cost; never invent a precise figure out of thin air.
3. **Economy reminder**: an oversized transformer ("a large horse pulling a small cart") incurs long-term no-load losses; check load factor and compensation.
4. **Do not fabricate standards**: codes such as GB50054 give clause direction only; specific data follow the current standard text; if a clause is unavailable locally, look up the standard text per "When information is unavailable".
5. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Cable cross-section selection and breaker coordination — see cable-sizing
- Protection-setting calculations — licensed scope, give direction only
- Equipment fault diagnosis — see the corresponding troubleshooting skills

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| How to calculate load for several groups and pick demand factors | Scenario 1 |
| Transformer capacity and number of units | Scenario 2 |
| How much reactive compensation to install | Scenario 3 |
| Distribution-room inspection criteria and switching rules | Scenario 4 |
| Grounding, lightning protection, and budget references | Scenario 5 |
| Run the formulas with your own numbers | `scripts/load_calc.py` |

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

- Demand factors, simultaneity factors, and per-area indices: equivalent design handbooks and local utility guidance; transformer efficiency and capacity series: manufacturer catalogues and energy-efficiency standard texts (`openstd.samr.gov.cn`).

## Workflow

### Scenario 1: Load calculation (demand-factor method)

```
Single equipment group: Pjs = Kx × Pe        (active, kW)
                        Qjs = Pjs × tanφ      (reactive, kvar)
                        Sjs = Pjs / cosφ      (apparent, kVA) = √(Pjs² + Qjs²)
Multiple groups: calculate by category, sum, then apply simultaneity factor
                 (workshop mains 0.85~0.95, see 《工业与民用配电设计手册》)
```

**Coefficient values**:
- Demand factor Kx (mechanical-industry table in 《工业与民用配电设计手册》): cold-working machine tools 0.14~0.27 (small-batch 0.14~0.16, large-batch 0.18~0.2); hot-working machine tools 0.2~0.27; ventilators 0.7~0.75; pumps/compressors 0.65~0.7; lighting 0.8~1.0. Weight by group for whole-plant composite; do not take a single value directly.
- cosφ: natural industrial power factor about 0.8~0.85, up to 0.95 after compensation (empirical value).

**Worked example** (empirical coefficients): machining workshop total installed power 500kW, composite Kx=0.3, cosφ=0.8 → Pjs=150kW → Sjs=187.5kVA → capacity = 187.5/0.75 (upper limit of optimal economic operating zone, GB/T 13462-2008) = 250kVA → **select standard capacity 250kVA**.

**Power-per-area estimate (proposal stage, empirical indicators)**: small metalworking machine shop 100~290 W/㎡, medium 300~500 W/㎡, assembly 150~350 W/㎡, tool shop 100~120 W/㎡ (appendix of local industrial-park power-supply guidance); calculate lighting room by room from LPD limits in GB 55015-2021 Table 3.3.7 (current values).

### Scenario 2: Transformer capacity selection

1. **Select capacity by economic operating zone**: GB/T 13462-2008 economic operating zone βJZ²~1, optimal economic operating zone 1.33βJZ²~0.75; selection often takes calculated load factor 60%~75% (empirical, upper limit of optimal zone 0.75); long-term average <20% suggests retrofit (JGJ 176-2009 Clause 4.4.2).
2. **Reserve margin (empirical)**: 10%~20% if no expansion within 3 years; 30%~40% when new production lines/high-power equipment are planned.
3. **Large-motor correction**: squirrel-cage DOL starting 5~7 × rated (motor catalog); bus voltage verified per GB 50055-2011 Clause 2.2.2 (frequent sensitive loads 90% / infrequent 85%, no sensitive loads 80%). Single motor ≤30% of transformer capacity is empirical, not a code clause.
4. **Number of units (empirical + load class)**: about ≤800kVA with mostly Class III loads may use one unit; Class I loads require dual supply per GB 50052-2009 Clause 3.0.2, Class II preferably dual circuits per 3.0.7 — commonly two units as mutual standby.
5. **Standard capacity series (kVA)**: 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500.
6. **Type**: oil-immersed (outdoor, large capacity ≥500kVA, low cost); dry-type (indoor fire safety, generally ≤1250kVA); prefer energy efficiency Grade 1 (GB 20052-2024《电力变压器能效限定值及能效等级》; Grade 1 no-load loss significantly lower than Grade 3; see that standard's tables for specific limits).

### Scenario 3: Reactive compensation

- **Compensation capacity**: `Qc = P × (tanφ1 - tanφ2)`; raising cosφ 0.8→0.95 requires about **0.42 kvar per kW** (converted from tanφ 0.75→0.33, compensation-capacity table in the handbook).
- Example: raising 500kW from 0.8 to 0.95 → 500×0.42 = 210 kvar (worked example, handbook coefficient substituted).
- Methods: centralized (capacitor bank, most common) / group / local (beside large motors); benefits: reduced line loss, released capacity, avoidance of power-factor penalties.

### Scenario 4: Distribution-room inspection criteria (per shift / daily)

| Item | Criterion |
|---|---|
| Transformer temperature | Oil-immersed: limit 95℃ (40℃ ambient), generally should not often exceed 85℃ (DL/T 572-2021 5.1.3 and Table 1); dry-type: per GB/T 1094.11 temperature-rise limits (Class F 100K) and nameplate/thermostat setting; manufacturers often set 130℃ alarm, 150℃ trip (non-standard setpoints) |
| Sound | Even "hum" normal; cracking/discharge noise requires immediate action |
| Three-phase current | Not above rated; when unbalanced, monitor maximum phase current per DL/T 572-2021 5.1.5; permissible neutral current for YNyn0 connection per manufacturer and relevant rules (current code gives no uniform percentage limit) |
| Voltage | 380V three-phase 353~407V (±7%, GB/T 12325-2008); 220V single-phase 198~235V |
| Joint temperature | Infrared thermography per DL/T 664-2025 relative-temperature-difference method (Table I.1 metal joints): δ≥35% general, ≥80% serious, ≥95% (and hotspot >100℃) dangerous; hotspot >140℃ directly dangerous |
| Capacitor bank | Frequent switching, bulging capacitors, blown fuses |

**Switching**: HV operation by two people (one operating, one supervising) with operating ticket; energize by closing isolator then breaker, de-energize in reverse; never open/close an isolator under load or schedule switching by time only.

### Scenario 5: Grounding, lightning protection and budget

- Earth resistance: protective earthing ≤4Ω; dedicated antistatic earth electrode ≤100Ω (GB 12158-2024, ≤1000Ω in mountainous areas); shared earth grid by minimum requirement; earth electrode ∠50×50×5 angle steel (2.5m long), grounding conductor 40×4 hot-dip galvanized flat steel (common practice in atlas 14D504, subject to design drawings); PE conductor cross-section per GB 50054: S≤16mm² → PE=S, 16<S≤35mm² → PE=16mm², S>35mm² → PE=S/2.
- Budget reference: LV cabinet ¥3000-15000 per unit; dry-type transformer about ¥300-600 per kVA; oil-immersed ¥200-400 per kVA; galvanized tray installed ¥80-200 per metre; labour ¥100-300 per point; compensation cabinet ¥60-120 per kvar (large regional/brand variation; subject to actual quotations).
- Estimation flow: list equipment → Pjs/Sjs → select transformer → divide circuits → calculate current and select cable/breaker → sum cable/tray/cabinets/compensation → add basic contingency (generally 5%~8% at feasibility stage, subject to local investment-estimation rules) and design/utility application fees.

## Key criteria

- Economic operating zone per GB/T 13462-2008 (βJZ²~1, optimal 1.33βJZ²~0.75); long-term <20% suggests retrofit (JGJ 176-2009 4.4.2).
- Single motor ≤30% of transformer capacity is empirical; bus voltage verified per GB 50055-2011 2.2.2.
- cosφ 0.8→0.95: 0.42 kvar/kW (tanφ conversion, compensation table in handbook).
- Oil temperature: oil-immersed ≤85℃ preferred, limit 95℃ (DL/T 572-2021 5.1.3/Table 1); three-phase current not above rated, permissible YNyn0 neutral current per manufacturer and relevant rules (DL/T 572-2021 5.1.5); voltage 380V three-phase 353~407V (±7%, GB/T 12325-2008); joints graded by DL/T 664-2025 relative temperature difference.
- Grounding ≤4Ω (protective earthing) / ≤100Ω (dedicated antistatic earth electrode, GB 12158-2024).

## Output format

- **Scenario and risk level** in one sentence
- **Calculation steps** (formula + substitution + worked example)
- **Selection result** (standard capacity / conductor size / compensation)
- **Compliance boundary** (what requires licensed organizations for design, construction, and acceptance)
- **Safety reminder**

## References

- `references/safety.md` — safety red lines and switching procedures (mandatory reading)
- `references/power-distribution.md` — coefficient tables, examples, unit-count selection, inspection items, detailed budget
- `scripts/load_calc.py` — demand-factor load, transformer capacity, and reactive-compensation calculator (`--selftest` self-check)
