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

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| How to set maintenance intervals and plan the schedule | Scenario 1 |
| How to build a routine inspection checklist | Scenario 2 |
| How to keep and analyse a fault ledger | Scenario 3 |
| How many spare parts to stock | Scenario 4 |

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

- Maintenance intervals and replacement criteria: equipment manufacturer manuals/maintenance tables (VFDs, motors, transformers, contactors, safety devices); standard texts via `openstd.samr.gov.cn` and the MOHURD website.

## Workflow

### Scenario 1: Master maintenance interval table (core quick reference)

The complete printable interval table is in `references/maintenance-plan.md` section 1: distribution panels, transformers, capacitor banks, VFDs, PLCs, contactors/relays, motors, cables and trays, earthing, lighting and emergency lighting, RCDs, handheld tools, welders, robots, safety devices, and SPDs. Trim it to your plant's equipment.

### Scenario 2: Inspection log template (ready to use)

The daily/weekly inspection log template (distribution room, workshop equipment, safety — with voltage and temperature criteria) is in `references/maintenance-plan.md` section 2 and can be copied directly.

### Scenario 3: Fault-ledger template (key to improving efficiency)

The fault-ledger template and how to analyse it are in `references/maintenance-plan.md` section 3: tally half-yearly by symptom/cause and use the Pareto rule to identify priority fixes.

### Scenario 4: Spare-parts list recommendations

The spare-parts list by category (low-voltage apparatus / protection / control / sensors / drives / wire / consumables) is in `references/maintenance-plan.md` section 4; adjust stock levels to your plant's equipment.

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
