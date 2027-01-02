---
name: production-lines
description: Automated production-line troubleshooting: high-frequency fault localization for automotive body welding/final assembly lines, logistics sorting lines, robot and AGV lines, downtime diagnostic roadmaps, and interlinked communication diagnosis. Use when the user asks how to investigate a line stoppage, a robot-cell alarm, a sorting-line sensor false trigger, lost PLC-to-PLC communication, or a slowing cycle time. Not for individual-machine repair or general electrical wiring questions.
---

# Automated Production-Line Troubleshooting

> **Disclaimer**: This skill only compiles publicly available standards and field experience for reference. It does not constitute a specific engineering conclusion for design, installation, acceptance, testing, or safety assessment; actual engineering work must be judged by qualified organizations and personnel against current standards, design documents, and on-site measurements.

> **English reference translation**: This file mirrors the Chinese `SKILL.md` for readability only. All criterion values, standard codes, and the installed standard-profile annotation (`region-profile` in `SKILL.md`) follow the Chinese `SKILL.md`; this file is not separately annotated or maintained as an independent source.

## Purpose

Provide a systematic troubleshooting flow for automated production lines (automotive welding/painting/final assembly, logistics sorting, robot/AGV lines): a rapid-localization roadmap, field-frequency-ranked fault tables, and concrete verification methods. Determine the risk level first and read the safety red lines (`references/safety.md`).

## Core principles

1. **Check HMI alarm numbers and alarm history first** — in most cases the first alarm is the root cause and later alarms are cascade effects.
2. **Check the safety circuit first**: E-stops, safety doors, light curtains/grids, safety relays, two-hand buttons — an open safety circuit presents as "whole line dead, no button works".
3. **Check energy sources next**: three-phase supply (phase loss), air pressure (commonly 0.5~0.7MPa, empirical value; subject to equipment manual/nameplate), hydraulic pressure, cooling water.
4. **Isolate a single station before investigating interlocks**: switch the line to single-station manual mode and test station by station; drill down only after locating the specific station.
5. **Check communications last**: Profinet/EtherCAT/DeviceNet/Modbus faults present as "one station offline, random stoppages".
6. **Always back up before changing programs or parameters**, recording version and who made the change.
7. **Safety first**: before restoring a line and energizing after clearing a fault, confirm personnel evacuation and safety-circuit reset, following LOTO.
8. **Look it up, do not guess**: for models, codes, parameters, or criteria not covered locally, check the official manual or national standard first per "When information is unavailable" and cite the source; if not found, state "unverified".

## When not to use

- Individual-machine repair — see factory-equipment
- General electrical wiring questions — see contactor-wiring, motor-control
- Maintenance regimes and ledgers — see maintenance-plan

## Query routing

Locate the right section first, then read it; for anything not in this table follow "When information is unavailable".

| User question | Start with |
|---|---|
| Whole line stopped: how to localize quickly | Scenario 1 |
| Automotive welding / final-assembly line high-frequency faults | Scenario 2 |
| Logistics sorting line high-frequency faults | Scenario 3 |
| Robot / AGV / vision line high-frequency faults | Scenario 4 |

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

- Line equipment (robots, welding controllers, code readers, VFDs, safety PLCs) parameters and maintenance intervals: manufacturer manuals and accompanying documentation.

## Workflow

### Scenario 1: Whole-line stoppage rapid-localization roadmap

The rapid-localization roadmap for a whole-line stop (first HMI alarm → safety circuit → utilities → single-station manual test → communications) is in `references/production-lines.md` section 5; follow the "general iron rules" in section 1 of the same file first.

### Scenario 2: Automotive welding / final-assembly line high-frequency faults

The automotive welding/final-assembly fault table (robot servo alarms, unstable welds, line stop without alarm, conveyor not running, fixture failure, positioning drift, random nuisance stops) is in `references/production-lines.md` section 2, with line composition and maintenance focus.

### Scenario 3: Logistics sorting line high-frequency faults

The logistics sorting-line fault table (scan failures, jams, belt misalignment, conveyor not starting, wrong chute assignment, random stops, weighing errors) is in `references/production-lines.md` section 3.

### Scenario 4: Robot / AGV line high-frequency faults

The robot / AGV / vision line fault table and key maintenance items are in `references/production-lines.md` section 4.

## Key criteria

- Air pressure commonly **0.5~0.7MPa** (empirical value; subject to equipment manual/nameplate); supply voltage deviation ±7% (GB/T 12325, three-phase up to 20kV); equipment allowable range per nameplate.
- Robot reducer oil change: per manufacturer interval (FANUC commonly 3 years or about 10000~11520 operating hours; each brand per its manual); encoder battery **1-2 years** (FANUC body about annually, controller main board about 2 years).
- Safety light curtain / light grid: clean and functionally test monthly; safety relay functional test every six months.
- Control cabinet / distribution room ambient temperature preferably ≤40℃ (explanation to GB 50053-2013: transformer-room exhaust ≤45℃, intake-to-exhaust temperature difference ≤15℃); freewheeling diode on DC inductive loads, single-ended shield grounding.

## Output format

- **Scenario and risk level** in one sentence
- **Troubleshooting steps** (numbered, marked "de-energized OK / instrument required / licensed personnel required")
- **Most likely causes** (ranked by field frequency (empirical) + verification method)
- **Key criteria** (air pressure, voltage, interval values)
- **Safety red lines** (personnel evacuation, LOTO, energization confirmation)

## References

- `references/safety.md` — safety red lines and LOTO (mandatory reading)
- `references/production-lines.md` — line composition, maintenance priorities, detailed management recommendations
