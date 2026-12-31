---
name: electrical-skills
description: Electrical engineering skill pack for AI coding assistants — contactor wiring, motor control, PLC/VFD troubleshooting, cable sizing, load calculation, production lines, factory equipment, maintenance plans, VFD brand fault-code lookup, servo alarm/motion troubleshooting, lightning protection/grounding/SPD checks, and lighting & emergency lighting (illuminance levels, LPD limits, lighting circuit limits, emergency escape lighting and exit signs). Use when the user asks about industrial electrical work: wiring, troubleshooting, fault codes, motor circuits, cable selection, breaker sizing, grounding/earthing, lightning protection, SPD, lighting lux levels, lighting circuits, emergency lighting, or maintenance.
---

# electrical-skills

A bundle of domain skills that turn AI coding assistants into electrical engineers. Each skill follows the same pattern: teacher-style troubleshooting order + concrete measurement criteria + safety red lines.

## Skill routing

When an electrical question arrives, route it to the matching skill under `skills/`:

| Question about… | Skill |
|---|---|
| Contactor / relay wiring, self-locking, interlocking | `skills/contactor-wiring` |
| Motor control circuits (star-delta, reversing, braking) | `skills/motor-control` |
| PLC / VFD troubleshooting, comms faults, interference | `skills/plc-vfd-troubleshooting` |
| Load calculation, transformer sizing, power factor | `skills/power-calculation` |
| Cable sizing, breaker/contactor pairing | `skills/cable-sizing` |
| Production line fault finding (welding, logistics, robot lines) | `skills/production-lines` |
| Factory equipment repair (welder, grinder, saw, machine tools) | `skills/factory-equipment` |
| Maintenance plans, inspection checklists, spare parts | `skills/maintenance-plan` |
| VFD brand fault codes (15 brands: Inovance, Siemens, ABB, Schneider, Mitsubishi, Delta, INVT, TECO, Sanlan, Rockwell, Danfoss, Fuji, Hitachi, Omron, Sanken) | `skills/vfd-fault-codes` |
| Servo alarms & motion control (MR-J4 / Sigma-7 / ASDA / MINAS A6) | `skills/servo-motion-troubleshooting` |
| Lightning protection, grounding resistance, equipotential bonding, SPD checks | `skills/lightning-grounding` |
| Lighting & emergency lighting: lux levels, LPD, lighting circuit limits, escape lighting, exit signs | `skills/lighting-emergency` |

## How to answer

1. Read the matching skill's `SKILL.md` and its `references/safety.md` first.
2. Follow the skill's check order: power off → lockout/tagout (LOTO) → verify de-energized before any hands-on work.
3. Give concrete criteria (voltage drops, insulation resistance, trip settings) and terminal numbers, not vague advice.
4. If a fault code or parameter is brand-specific and not in the references, never invent values: follow the skill's「查不到时怎么办」section — search official manufacturer manuals (or the standard itself for acceptance criteria), cite the document and section, and state only what the source supports. If no official source is available, say it is unverified and ask for the brand/model and manual page.
5. Content is general public knowledge; on-site work must follow current standards, nameplates and manufacturer manuals (see DISCLAIMER.md).