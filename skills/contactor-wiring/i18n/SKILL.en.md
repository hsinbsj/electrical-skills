---
name: contactor-wiring
description: Contactor and relay wiring and troubleshooting: AC/DC contactor selection, latch and interlock circuits, time/speed/intermediate relays, and pushbutton/limit-switch connections. Use when the user asks how to wire a contactor, why a coil burned out, why contacts welded, why latching fails, why interlocking fails, or why a relay does not pick up. Not for servo drive alarms, VFD fault codes, or PLC program issues.
---

# Contactor and Relay Wiring

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide wiring methods and troubleshooting flows that can be followed directly: terminal numbers one-to-one, failure causes ranked by field frequency (empirical), and numeric criteria. Determine the risk level first and read the safety red lines (see `references/safety.md`); refer high-voltage or live work to licensed personnel.

## Core principles

1. **Safety first**: Before any live check or wiring change, state the corresponding red line from `references/safety.md` (de-energize → lockout/tagout → release stored energy/discharge → verify no voltage).
2. **Outside-in**: Fixed diagnostic order: power supply → control circuit → components → mechanics. Empirically, more than 60% of failures are lost supply, loose wiring, or oxidized contacts.
3. **Do not fabricate parameters**: Contactor model parameters follow the actual nameplate; if unavailable, check the official manual per "When information is unavailable"; still unavailable, state "unverified" and ask the user for the model.
4. **Terminal numbers are critical**: Every wiring answer must give terminal numbers and incoming/outgoing connections (for example, "A1/A2 coil, 13-14 normally open auxiliary contact"; terminal numbering rules in GB/T 14048.5).
5. **Look it up, do not guess**: For models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Servo/VFD alarms and fault codes — see servo-motion-troubleshooting, vfd-fault-codes
- PLC programs and I/O issues — see plc-vfd-troubleshooting
- Overall motor control circuit design — see motor-control

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| How to wire jog, latch, or interlock circuits | Scenario 1 |
| No pickup, humming, phase loss, burnt coil, motor keeps running after stop | Scenario 2 |
| DC contactors, intermediate/thermal/timer/speed relays | Scenario 3 |
| Rating selection, contact life, thermal-relay setting | Key criteria |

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

- Contactor/relay models, coil voltages, auxiliary contacts, and electrical-life curves: manufacturer catalogues and maintenance manuals.
- Terminal numbering and utilization-category rules: standard texts (`openstd.samr.gov.cn`).

## Workflow

### Scenario 1: Wiring (jog / latch / interlock)

1. **Jog**: supply → stop button (NC) → start button (NO) → coil A1; A2 → neutral / other phase.
2. **Latch**: wire a normally open auxiliary contact (13-14, numbering per GB/T 14048.5) in parallel across the start button. The contactor stays picked up after the start button is released = latching works.
3. **Interlock (reversal prevention, anti-short-circuit)**: cross-wire the normally closed auxiliary contacts of the two contactors into each other's coil circuit (electrical interlock); add mechanical interlock for high power.
4. **The stop button must use an NC contact** in series in the circuit (open wire stops the machine, fail-safe principle).

### Scenario 2: Troubleshooting (ranked by field frequency (empirical))

| Symptom | Causes (by field frequency) | Check / action |
|---|---|---|
| Does not pick up, no sound | Coil open → control supply lost → button/thermal relay NC contact open | Measure coil continuity; measure voltage at A1-A2; jumper-section to locate the break |
| Humming, weak pickup | Coil voltage too low (below 85% rated; GB/T 14048.4 requires reliable pickup at 85%~110% Uc) → shading ring broken → dirt on pole faces | Measure control voltage; clean pole faces; replace contactor if shading ring is broken |
| Motor single-phasing after pickup | Main contact burned/oxidized → loose terminal | De-energized continuity check (should be ≈0Ω, field experience criterion); pitted or welded contacts require full replacement |
| Does not stop when de-energized | Contact welding (overcurrent / frequent starting) | Stop using immediately and replace contactor; check whether load current exceeds rating |
| Coil scorched, smoking | Wrong coil voltage, overvoltage, frequent picking | Replace coil with same specification; verify control supply voltage |

### Scenario 3: DC contactors / intermediate relays / thermal relays / time relays / speed relays

- **DC contactor**: mind coil polarity (a reverse-connected flyback diode prevents pickup); DC arc extinction uses magnetic blowout — **an AC contactor must not replace a DC contactor**.
- **Intermediate relay**: small signal controls higher current or adds contacts; oxidized contacts cause "signal present but no action" → check continuity with an ohmmeter.
- **Thermal relay**: main element in series below the contactor, NC 95-96 in series in the control circuit; set per GB 50055-2011 Clause 2.3.9 to a value close to but not less than motor rated current (normally In); nuisance tripping → check setting / ambient temperature / phase loss. **Star-delta exception**: set to 0.58×In when installed in the delta circuit (in series with the windings), or 1.0×In when installed on the supply side.
- **Time relay**: **check the nameplate symbol before wiring** (on-delay / off-delay / star-delta dedicated); wrong connection causes incorrect sequence; test without load before connecting the main circuit.
- **Speed relay (plugging brake)**: forward/reverse contacts; contacts open at the reset speed (about 100r/min per JY1 catalog; operate around 120~150r/min) to remove plugging automatically. Contacts failing to close or open are both dangerous — repair immediately.

## Key criteria

- Select main contact capacity by **utilization category**: AC-3 (squirrel-cage motor breaking while running) rated current ≥ motor rated current (use the AC-3 value from the catalog, not AC-1/Ith); frequent jogging/reversing is AC-4, derate to AC-3 rating ×0.4~0.6.
- Measure main contact voltage drop every quarter: **>50mV class (industry experience value, varies with capacity; subject to the manufacturer's maintenance manual) requires cleaning or replacement**.
- Electrical life varies greatly by utilization category: AC-3 typically several hundred thousand to over one million operations (higher for small capacities), AC-4 (jogging/reversing/plugging) only 1/5~1/10 of AC-3 and often just tens of thousands; for frequent start/stop equipment check the catalog life curve against actual operations, or replace preventively every 3-5 years.
- Thermal relay: set per GB 50055-2011 2.3.9 to a value close to but not less than motor rated current (normally = In), never below In; a slight upward allowance for heavy starting is empirical.

## Output format

- **Scenario and risk level** in one sentence
- **Wiring / troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Key criteria** (specific values for voltage, resistance, and settings)
- **Safety red lines** (what requires stopping and calling a professional)

## References

- `references/safety.md` — safety red lines and LOTO procedure (mandatory reading)
- `references/low-voltage-apparatus.md` — terminal identification, wiring diagrams, fault tables, detailed selection and life data
