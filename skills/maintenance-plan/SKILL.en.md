---
name: maintenance-plan
description: Electrical equipment maintenance and inspection regimes: master maintenance-interval table, daily/weekly inspection log templates, fault ledger, spare-parts list and stocking quotas, and repair-management procedures. Use when the user needs to build an equipment maintenance plan, inspection checklists, a fault ledger, spare-parts inventory quotas, or a workshop repair-management system. Not for real-time troubleshooting of a specific fault (see the troubleshooting skills) or electrical calculation/sizing.
---

# Electrical Equipment Maintenance and Inspection Regimes

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide an implementable electrical-equipment maintenance plan: a master interval table (ready to print and post), inspection log templates, fault-ledger template, spare-parts list, and procedural recommendations. Determine the risk level first and read the safety red lines (`references/safety.md`). On-site execution is subject to current codes and the equipment manufacturer's manual.

## Core principles

1. **Inspection has forms, maintenance has a schedule, faults have a ledger** — these three records are the foundation of electrical management.
2. **Manage current and temperature trends**: month-on-month rising current or temperature on the same circuit is a warning sign — early action is ten times cheaper than emergency repair.
3. **Mandatory shift-handover checks**: protection settings, E-stop status, and whether temporary wiring has been removed.
4. **Post the prohibited actions**: no bypassing protection, no live work, no copper wire instead of a fuse, no high-voltage switching without a permit.
5. **Archive all modifications**: any rewiring, parameter change, or model replacement must be updated on drawings and logged.
6. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Real-time equipment fault diagnosis — see the troubleshooting skills
- Electrical calculations and sizing — see power-calculation, cable-sizing
- In-depth repair workmanship for a single machine — see factory-equipment

## When information is unavailable

Reference material covers common models and frequent entries only. When a model, code, parameter, or criterion is not listed, **do not guess**:

1. **Check local files first**: Search `SKILL.md` and `references/` by brand, series, or code; answer only from a hit and name the source file.
2. **Then consult official sources online**: Search manufacturer manuals, official FAQs, and standard texts. Official channels: manufacturer websites; the National Public Service Platform for Standards Information `openstd.samr.gov.cn` (does not include construction, environmental protection, or food-safety GB standards — for construction standards use the Ministry of Housing and Urban-Rural Development website); IEC standards at `webstore.iec.ch`.
3. **Rank sources**: Official manuals, official FAQs, and standard texts may be used directly; distributor pages, forum posts, and blogs are leads only, not conclusions.
4. **Cite the source**: Give the document name and section or link; never cite a link you have not opened. Where a conflict exists with the accompanying manual, the accompanying manual prevails.
5. **Stop if unverified**: Without network access or official material, state "unverified", give only diagnostic direction, and ask the user for the nameplate model, manual page, or photo.

Safety red lines are unaffected: the LOTO, discharge, and voltage-verification rules in `references/safety.md` always take priority.

## Workflow

### Scenario 1: Master maintenance interval table (core quick reference)

| Equipment / part | Maintenance content | Interval |
|---|---|---|
| Distribution cabinet | Infrared thermography, sound/odour, current/voltage log | Every shift / daily |
| Distribution cabinet | Internal dust cleaning, terminal tightening | Quarterly |
| Distribution cabinet | Insulation test, protection-setting verification, earth resistance | Annually |
| Transformer | Oil temperature/level/breather, cleaning | Daily check, quarterly cleaning |
| Transformer | Insulation test, oil analysis, bushings | Annually (per code) |
| Capacitor compensation cabinet | Bulging/leaking capacitors, switching, fuses | Monthly |
| VFD | Dust cleaning (body/fan/air path) | At least once a year; shorten by dust buildup (ABB ACS880 / Danfoss FC 280 / Siemens G120 manuals) |
| VFD | Terminal tightening, grounding, fan | Quarterly |
| VFD | Capacitance, full-unit inspection | Annually |
| VFD | Cooling-fan replacement, electrolytic-capacitor replacement | Fan 2~5 years (per manufacturer); electrolytic capacitor about 10 years in normal environment, measure capacitance annually and replace below 80% of rated (Mitsubishi catalog; FR-A800 Pr.258 ageing display outputs Y90 warning at ≤85%) |
| PLC cabinet | Dust cleaning, filter, fan | Quarterly |
| PLC | Program/parameter backup, battery check | Annually |
| Contactor / relay | Contact inspection, voltage-drop measurement, coil voltage | Quarterly |
| Contactor / relay | Preventive replacement in frequent start/stop duty | No uniform standard, empirical 3~5 years; verify against catalog electrical life by operation count |
| Motor | Current, temperature, sound, vibration, anchor bolts | Weekly |
| Motor | Insulation test, bearing lubrication | Annually / per manufacturer |
| Motor | Dust cleaning, air path, terminal-box seal | Quarterly |
| Cable and tray | Appearance, sheath damage, heating, labels, grounding | Quarterly |
| Earthing system | Earth resistance, equipotential bonding | Annually |
| RCD | Test-button operation | Monthly |
| Handheld power tools | Insulation, cable, RCD, guard | Before every use |
| Welding equipment | Dust cleaning, fan, electrode lead, grounding | Quarterly |
| Robot | Reducer oil, encoder battery, harness, TCP | Per manufacturer interval |
| Safety light curtain / relay / E-stop | Functional test | Monthly (safety relay every six months) |
| Lightning protection / SPD | Indicator window, degradation check | Quarterly (before and after lightning season) |

### Scenario 2: Inspection log template (ready to use)

```
Date: ______  Shift: ______  Inspector: ______

I. Distribution room
1. Three-phase voltage R___V  S___V  T___V   (353~407V acceptable, GB/T 12325 ±7%)
2. Circuit currents ___A  ___A  ___A       (do not exceed nameplate)
3. Transformer temperature ___℃                 (oil-immersed generally should not often exceed 85℃, limit 95℃ at 40℃ ambient, DL/T 572-2021 5.1.3/Table 1; dry-type per nameplate)
4. Abnormal odour/noise/leak: □No  □Yes (details: ______)
5. Capacitor bank switching normal: □Yes □No

II. Workshop equipment
1. Operating sound, vibration: □Normal □Abnormal (equipment No.: ______)
2. Motor enclosure temperature (touch/thermometer): ___℃ (70~80℃ common normal, empirical reference; assessment per nameplate insulation class GB 755)
3. Cable/terminal heating or discolouration: □No □Yes
4. Grounding conductor and tray intact: □Yes □No

III. Safety
1. E-stop button function: □Normal □Abnormal
2. RCD test: □Normal □Abnormal
3. Fire equipment and emergency lighting: □OK □Needs replacement

Abnormalities and actions: ______________________________
Signature: __________  Supervisor: __________
```

### Scenario 3: Fault-ledger template (key to improving efficiency)

| Date | Equipment / location | Symptom | Alarm code | Cause | Action | Downtime | Technician | Preventive measure |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

**Usage**: analyse every six months, grouping by "symptom/cause". Pareto principle (management experience): a few fault categories usually account for most downtime (empirically often 70%~80%); these are the priority rectification targets (preventive replacement, stocked spares, cooling upgrades, added protection).

### Scenario 4: Spare-parts list recommendations

| Category | Commonly stocked items |
|---|---|
| Low-voltage apparatus | AC contactors (2~3 common capacities, empirical stocking, adjust by plant equipment statistics), intermediate relays, time relays, thermal relays, pushbuttons, indicator lamps |
| Protective parts | Fuse links/cartridges, circuit breakers (common ratings), RCDs |
| Control parts | PLC I/O modules, DC24V switched-mode power supplies, safety relays |
| Sensors | Proximity switches, photoelectric switches, limit switches, reed switches |
| Drive parts | VFD (keep 1 unit of critical model, empirical recommendation, evaluate by downtime loss), servo drive (critical axes) |
| Wire and cable | Common cable cross-sections 20~50m each (empirical stock), control cable, crimp terminals, wire markers |
| Consumables | Thermal grease, insulating tape, cable ties, isopropyl alcohol, fine abrasive paper, lubricant, electrode lead, electrode caps |

## Key criteria

- Transformer: oil-immersed top oil temperature ≤85℃ (DL/T 572-2021 5.1.3/Table 1); dry-type per nameplate and thermostat setting (Class F commonly 130℃ alarm, 150℃ trip).
- Motor enclosure temperature 70~80℃ is a common normal range (empirical reference; assessment per nameplate insulation class temperature rise GB 755); voltage 380V three-phase 353~407V; protective earthing ≤4Ω.
- Contactor contact voltage drop >50mV class (industry experience value, varies with capacity; subject to the manufacturer's manual) → clean or replace; RCD test monthly.
- VFD fan replacement 2~5 years (per manufacturer); electrolytic capacitance measured annually, replace below 80% of rated (Mitsubishi catalog; about 10 years in normal environment, shorter in heat/dust; FR-A800 Pr.258 ageing display outputs Y90 warning at ≤85%).
- Handheld power tools: inspect appearance/cable/RCD/guard before every use, insulation test at least annually (500V megohmmeter; GB/T 3787-2017: Class I ≥2MΩ, Class II ≥7MΩ, Class III ≥1MΩ).

## Output format

- **Object and interval** (equipment/part → maintenance content → interval)
- **Implementable templates** (inspection sheet / fault ledger)
- **Key criterion values**
- **Safety reminder** (de-energize, lockout/tagout, discharge, verify no voltage)

## References

- `references/safety.md` — safety red lines and LOTO (mandatory reading)
- `references/maintenance-plan.md` — full interval table, templates, spares, detailed management procedures
