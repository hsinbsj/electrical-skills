# electrical-skills

[中文](README.md) | English

A pack of [Agent Skills](https://agentskills.io) for industrial electrical and control work. It turns day-to-day questions about contactor wiring, motor control, PLC/VFD troubleshooting, cable sizing, load calculation, VFD fault codes, servo alarms, lightning grounding and equipotential bonding into Markdown skills that an AI assistant can load directly.

The material is compiled from publicly available national standards (GB series), IEC standards, and public manufacturer manuals. It is intended as a troubleshooting aid and quick reference.

> **Important notice**: This repository **only organizes reference material and does not give specific engineering conclusions** — it is not design, construction, acceptance, testing or safety-assessment advice, and it does not judge any particular installation as compliant or non-compliant. **Numerical criteria are transcribed from China's currently effective national standards and apply only in mainland China** (elsewhere, cross-check against IEC / EN / NEC or your local standards; manufacturer data such as VFD fault codes is not region-specific). **Nothing here has been verified item by item against field conditions.** Always defer to equipment nameplates, currently effective codes, design documents and manufacturer manuals (see [DISCLAIMER.md](DISCLAIMER.md)).

## Installation

### One-line install

bash / macOS / Linux / Git Bash (installs the pinned v0.18.0 release; both script and source archive are SHA256-verified, no trust in a moving branch required):

```bash
curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/v0.18.0/install.sh | bash -s -- --ref v0.18.0
```

Windows PowerShell:

```powershell
irm https://raw.githubusercontent.com/hsinbsj/electrical-skills/v0.18.0/install.ps1 | iex -Args "-Ref v0.18.0"
```

The installer copies the skills under `skills/` into the user-level skill directory of each supported AI assistant (Claude Code / Codex / Cursor / Gemini CLI / Copilot / OpenCode / generic `~/.agents/skills`). By default **only platforms already present on your machine are targeted** (whichever assistant skill directories are detected); pass `--target` explicitly to override. Pinning a release tag enforces `SHA256SUMS` verification, and `--dry-run` previews actions without writing anything:

```bash
./install.sh --target claude    # install for one platform only
./install.sh --scope project    # install into the current project directory
./install.sh --dry-run          # preview only, no files written
./install.sh --ref v0.18.0      # install a tagged release and verify SHA256SUMS
./install.sh --profile nec      # silent standard profile (skips the interactive menu)
```

### Choose a standard profile after installing (IEC default)

The numerical criteria are always compiled from China's currently effective standards — that is the source of the data and does not change with the profile you pick. Content deriving from standards identical to IEC (cable ampacity, for example) has the same values internationally; lighting, lightning protection and other China-specific codes contain values that apply only in mainland China. After installation the script prompts once, and your choice determines only the **annotation block** at the top of each skill's `SKILL.md` (**press Enter to accept the default IEC international reference**, intended for readers worldwide):

```bash
scripts/select-standard.sh                     # interactive (Windows: scripts/select-standard.ps1)
scripts/select-standard.sh --profile nec --yes # non-interactive: iec / gb / nec / en / skip
```

- **iec (default)**: content identical to IEC (e.g. cable ampacity, GB/T 16895.6-2014 ≡ IEC 60364-5-52:2009) has IEC-matching values and can be used as an international reference; China-specific codes for lighting, lightning protection and emergency lighting are marked "values apply only in mainland China" and point to IEC 62305 / EN 12464-1 / EN 1838 as cross-reference directions.
- **gb**: restore the repository baseline (all wording follows Chinese standards, no annotation inserted).
- **nec / en**: same as `iec`, with cross-reference directions changed to NEC (NFPA 70) or EN / BS 7671.
- **skip**: leave the files untouched.

The script **only adds or removes annotation blocks and never modifies any numerical criterion** (idempotent, safe to re-run to switch profiles). For standard number mappings and adoption relationships see `standards/cross-reference.md`; this repository does not perform cross-system numerical conversion. Installation also copies the cross-reference into an `electrical-skills-standards/` directory next to the skills, including `PROFILE.md` which records the active choice.

Note: reinstalling or upgrading resets skill files to the unannotated repository baseline, and the profile step restores the annotations. **On upgrade, if you do not pass `--profile` / `ELECTRICAL_SKILLS_PROFILE` explicitly, the installer reads `electrical-skills-standards/PROFILE.md` from the existing installation and reuses your previous choice** (Windows: `install.ps1 -Profile`). You can also re-run `scripts/select-standard.sh` at any time to switch manually.

### Manual install (Claude Code example)

```bash
git clone https://github.com/hsinbsj/electrical-skills.git
cp -r electrical-skills/skills/* ~/.claude/skills/
```

Then ask electrical questions in your agent, for example "how do I wire a star-delta starter" or "how do I troubleshoot Inovance MD500 Err02".

## Demo

![Demo: asking a question in an agent automatically loads contactor-wiring, motor-control and plc-vfd-troubleshooting](assets/demo.gif)

Try it online (no installation, no API key): **[VFD fault code lookup demo](https://hsinbsj.github.io/electrical-skills/demo/)** — 15 brands, 19 tables, 494 fault codes, filterable by code / keyword / brand. When a code is not found, the page shows the "what to do when a lookup fails" rule from the skill. Demo data is generated by `scripts/gen_demo.py` from `skills/vfd-fault-codes/references/vfd-fault-codes.md` and checked against the source in CI, so what you see on the page is what is in the skill. Lookup ranks exact code matches first, supports `/` or Ctrl/Cmd+K to focus search and `Esc` to clear, and lets you copy the troubleshooting notes from any result card (transcribed from table fields only, with no added interpretation).

## Skills

| Skill | Coverage |
|---|---|
| `contactor-wiring` | AC/DC contactor selection, self-hold and interlock circuits, time/speed relays, pushbuttons and limit switches |
| `motor-control` | Forward/reverse, star-delta, braking, soft starters, resistor starting, control circuit terminal numbering |
| `plc-vfd-troubleshooting` | PLC and VFD fault isolation, indicator interpretation, I/O and communication faults, interference handling |
| `power-calculation` | Distribution room load calculation, demand factor method, transformer sizing, power factor correction |
| `cable-sizing` | Current calculation, conductor sizing, breaker/contactor coordination, voltage drop check, cable tray routing |
| `production-lines` | Stoppage localization for welding, assembly, sorting and robot lines |
| `factory-equipment` | Welding machines, angle grinders, bench grinders, saws, machine tools and general maintenance procedures |
| `maintenance-plan` | Maintenance intervals, inspection sheet templates, fault logs, spare parts lists |
| `vfd-fault-codes` | Fault codes for 15 major VFD brands (Inovance / Siemens / ABB / Schneider / Mitsubishi / Delta / Invt / TECO / Sanlian / Rockwell / Danfoss / Fuji / Hitachi / OMRON / SANKEN), troubleshooting directions and reset methods |
| `servo-motion-troubleshooting` | Five-category servo alarm localization, position deviation, homing, gain oscillation, brake timing, regenerative resistors, electronic gear ratio; common alarms for Mitsubishi MR-J4, Yaskawa Σ-7, Delta ASDA and Panasonic MINAS A6 |
| `lightning-grounding` | Lightning grounding and equipotential bonding: earth resistance measurement (three-pole / clamp-on / soil resistivity), remediation order for high resistance, equipotential bonding and transition resistance, SPD inspection (connection wire ≤0.5 m, decoupling, degradation), air terminal mesh / down conductors / lap welding and inspection intervals (GB 50057, GB/T 21431, GB 50343, GB 50169) |
| `lighting-emergency` | Lighting and emergency lighting: illuminance values and LPD limits, 16 A / 25 luminaires per lighting circuit limit and voltage drop, fire emergency lighting and exit signs (illuminance tiers 10/5/3/1 lx, duration, Type A/B luminaires, circuit 60 units / 6 A / 10 A / 80%), illuminance measurement and acceptance, flicker / tripping / emergency light transfer troubleshooting (GB 50034, GB 51309, GB 55016, GB/T 5700) |

## Repository layout

```
electrical-skills/
├── README.md / README.en.md    # entry documentation (Chinese / English)
├── manifest.json               # machine-readable skill metadata (skill list + risk level; version is the single source of truth)
├── LICENSE / LICENSE-CODE      # content: CC BY-NC-SA 4.0; scripts: MIT
├── docs/
│   ├── routing.md              # repository-level skill routing table (documentation, not a skill entry)
│   ├── architecture.md         # repository framework, quality gates and release process
│   └── claims-audit.md         # numerical criteria source audit (generated by audit_claims.py)
├── shared/safety.md            # single source of truth for safety rules (whole-file sync to each skill's references/safety.md)
├── shared/lookup-fallback.md   # single source of truth for "when a lookup fails" (marker-block sync to 12 skills × zh/en SKILL)
├── skills/<skill-name>/
│   ├── SKILL.md                # the only machine entry: frontmatter (Chinese description + English trigger) + 9-section skeleton + query-routing table
│   ├── README.md               # human-readable overview (provided for some skills)
│   ├── i18n/SKILL.en.md        # English reference translation (not an entry; body statements match the Chinese SKILL.md)
│   ├── scripts/<name>.py       # 4 calculation skills ship deterministic arithmetic scripts (--selftest self-check)
│   └── references/
│       ├── safety.md           # generated from shared/safety.md — do not edit directly
│       └── <topic>.md          # brand tables, criteria tables and other detail (with ## 目录 when >100 lines)
├── scripts/validate.py         # repository validator (frontmatter / manifest / structure / version / license / docs sync / withdrawn standards / skill framework)
├── scripts/sync_shared.py      # shared-file sync / consistency check (--check for CI)
├── scripts/audit_claims.py     # numerical criteria source audit (strong/weak provenance tiers)
├── scripts/gen_demo.py         # generates demo/data.js from the fault code table (--check for CI drift)
├── scripts/lib/mdparse.py      # shared markdown parser (frontmatter / fenced code / tables)
├── scripts/make_release_assets.sh # builds release assets tar.gz/zip + SHA256SUMS
├── standards/cross-reference.md # international ↔ Chinese standard number mapping (numbers and adoption only, no value conversion)
├── standards/obsolete-standards.md # withdrawn standard numbers (single source of truth for validate.py; blocks numbers, not values)
├── templates/SKILL.en.md.template # English skill translation template and bilingual sync rules
├── evals/                      # behavioral evaluation: 42 cases, reference answers, static scoring and optional real-model comparison
├── tests/                      # pytest unit tests (mdparse edge cases)
├── demo/                       # interactive demo page (generated data; expectations.json is the structural floor)
├── scripts/make_demo_gif.py    # demo animation generator
└── assets/                     # demo.gif
```

> Structural conventions (aligned with the [Agent Skills specification](https://agentskills.io) and comparable skill repositories): one skill per directory, directory name equals `name`, and the entry point can only be `skills/<name>/SKILL.md`. There is no `SKILL.md` at the repository root, and no `SKILL.en.md` alongside `SKILL.md` (English translations live in `i18n/`). `validate.py` enforces these conventions, checks that the README skill tables, `manifest.json` and `skills/` agree, and checks that the version referenced in the README install commands equals `manifest.json.version`.
>
> Skill-level conventions: all 12 `SKILL.md` files share a 9-section skeleton (purpose / core principles / when not to use / query routing / when information is unavailable / workflow / key criteria / output format / references; optional sections are limited to a whitelist: common misconceptions, alarm five-way classification, tuning calculations, brand fault-code overview); `SKILL.md` keeps summaries and pointers only, with table rows overlapping `references/` at ≤25%; reference files over 100 lines start with a `## 目录` table of contents; `description` is ≤600 characters (Chinese summary + English trigger); "when information is unavailable" is synced from marker blocks in `shared/lookup-fallback.md`; the 4 calculation skills ship pure-arithmetic `scripts/*.py` with `--selftest`.

## Compatibility

| Platform | Load path | Notes |
|---|---|---|
| Claude Code | `~/.claude/skills/` or project `.claude/skills/` | Auto-discovered |
| Codex CLI | `~/.codex/skills/` or project `.codex/skills/` | Auto-discovered |
| Cursor | `~/.cursor/skills/` | Supported in recent versions |
| Gemini CLI | `~/.gemini/skills/` | Auto-discovered |
| GitHub Copilot | `~/.copilot/skills/` | Agent Skills-capable versions |
| OpenCode | `~/.config/opencode/skills/` | Auto-discovered |
| Generic Agent Skills | `~/.agents/skills/` | Copied by the installer as well |

## Safety notes

- All skills share the same `references/safety.md`: de-energize → lockout/tagout → release stored energy (discharge) → verify absence of voltage before work; high-voltage work, live measurements and distribution modifications must be performed by licensed personnel.
- Troubleshooting defaults to "outside first, inside last": power supply → wiring → load → components → program.
- No fabricated parameters: when a vendor fault code or parameter is not in the reference material, do not guess — follow each skill's "what to do when a lookup fails" section to consult public manufacturer manuals or national standards and cite the source; if it cannot be verified, say so and ask for the brand, model or manual page.

## Scope and known limitations

- This content is a compilation of public manuals and national standards, **not item-by-item reviewed by field experts**; individual brands and models (especially niche series and firmware sub-codes) may be missing or may change across revisions.
- The VFD fault code tables cover high-frequency codes for 15 brands and are not guaranteed to cover every model; servo alarm codes cover only high-frequency entries for Mitsubishi MR-J4, Yaskawa Σ-7, Delta ASDA and Panasonic MINAS A6 — brands such as Inovance and Siemens V90 get lookup paths instead.
- General criteria such as insulation, voltage drop and temperature rise are common reference values; actual values follow the equipment manual and currently effective codes.
- Lighting and emergency lighting: illuminance values, lighting quality and distribution are compiled from GB/T 50034-2024; LPD limits (current values) follow mandatory code GB 55015-2021 Table 3.3.7, emergency lighting follows GB 51309-2018, and illuminance measurement follows GB/T 5700-2023. GB 55016-2021, GB 55037-2022 and local plan-review and fire-acceptance rules also apply; always defer to currently effective codes, construction drawings and local requirements. This does not replace design-institute drawings or fire inspection reports issued by qualified bodies.
- Lightning grounding criteria follow GB 50057-2010 / GB/T 21431-2023 / GB 50343-2012 / GB 50169-2016; where local lightning-protection testing codes or design documents impose other requirements, those take precedence. These skills provide self-inspection methods and criteria interpretation, not the statutory inspection report issued by a qualified body.
- Every skill includes a "what to do when a lookup fails" section: for models, fault codes, parameters or criteria not covered locally, look up the official manufacturer manual or national standard first and cite the source (source tiers: official manuals and national standards are directly usable; forum posts and distributor pages are leads only); without web access or an official source, state "unverified" rather than guessing.
- To report an error, open an [Issue](https://github.com/hsinbsj/electrical-skills/issues) and include the brand, model and manual page (or standard number); corrections are recorded in [CHANGELOG.md](CHANGELOG.md).

## Validation

```bash
python3 scripts/validate.py
python3 scripts/sync_shared.py --check
python3 scripts/audit_claims.py --strict --max-weak 242
python3 scripts/gen_demo.py --check
python3 evals/run_eval.py
python3 -m pytest tests -q
python3 evals/run_llm_eval.py   # skipped automatically when EVAL_API_KEY is unset
```

- `validate.py`: checks every skill's frontmatter (`name`/`description`), the mandatory "what to do when a lookup fails" section, file encoding and sensitive information (reporting only location and pattern category, never the matched text), `manifest.json` consistency with skill directories, boundary statements on high-risk skills, the dual license (content: CC BY-NC-SA 4.0; scripts: MIT), evaluation case count/category distribution and `CHANGELOG.md` latest version sync, English README key statements and version sync, that criteria files do not cite withdrawn standard numbers listed in `standards/obsolete-standards.md` (historical "withdrawn / replaced by" notes are exempt), that all 12 `i18n/SKILL.en.md` bodies match their Chinese counterparts in key statements, standard numbers and unit-bearing criterion values, plus structural conventions (no `SKILL.md` at the repository root, exactly one `SKILL.md` at a skill's top level, README skill tables / manifest / skills directories agreeing), the single version source of truth (README install command version == `manifest.json.version`) and **skill-framework gates** (9-section skeleton + optional-section whitelist + retired headings forbidden, `SKILL.md` ↔ `references` table-row overlap ≤25%, reference files over 100 lines must have a TOC with ≥3 anchors, shared lookup-fallback markers present, `skills/*/scripts/*.py --selftest` exits 0, `description` ≤600 characters with an English trigger, ≥3 eval cases per skill and ≥2 scope cases). Requires 0 errors and 0 warnings.
- `sync_shared.py --check`: `shared/safety.md` is the whole-file source of truth for safety rules, and all 12 skills' `references/safety.md` must match it; marker blocks `<!-- shared:lookup-fallback:start -->` … `end` in `shared/lookup-fallback.md` are the source of truth for "when information is unavailable", synced into all 12 `SKILL.md` and `i18n/SKILL.en.md` files (skill-specific channels stay outside the markers). Edit only the files under `shared/`, then run `python3 scripts/sync_shared.py`.
- `audit_claims.py --strict --max-weak 242`: scans numerical criteria across the 12 `SKILL.md` files, 12 `i18n/SKILL.en.md` files and all `references/*.md`, classifying provenance as **strong**/weak — strong = standard number/table/clause/annex, named manual, OSHA, etc.; weak = generic words like "manual / code / standard / datasheet". Currently 72% strong (850 entries), with 234 weak entries held under a 242 ratchet baseline (only decreases allowed; parallel Chinese/English translations are deduplicated per skill to avoid double counting); "file-level provenance only" and "no provenance at all" must both be 0. Entries explicitly labeled "rule of thumb / refer to manual / unverified" are counted separately. Locally you can run `--list weak` or `--out report.md`.
- `gen_demo.py --check`: verifies `demo/data.js` matches the VFD fault code reference (19 tables / 494 entries); the structural floor lives in `demo/expectations.json` (change the baseline file, not the code).
- `pytest tests`: edge-case tests for the shared markdown parser `scripts/lib/mdparse.py` (frontmatter, fenced code blocks, CRLF, ragged table columns).

All of these run on every push and PR via GitHub Actions on Ubuntu / macOS / Windows, along with shellcheck and ruff static checks; any failure turns the run red.

## Behavioral evaluation

Beyond static validation, the repository ships a 42-case **behavioral evaluation** ([evals/](evals/README.md)) that turns "does the assistant answer wrong, fabricate, or miss a safety boundary after loading a skill" into repeatable assertions with no API key required.

```bash
python3 evals/run_eval.py   # 42/42 passing (also run in CI)
```

| Type | Cases | What it checks | Result |
|---|---:|---|---:|
| lookup | 16 | Accurate lookup of table entries, including the "MD500 has no Err24" trap, servo MR-J4 AL.16 / Σ-7 A.83, Class I lightning protection 10 Ω impulse earth resistance, SPD connection wire ≤0.5 m, stairwell emergency illuminance 10.0 lx for occupied public spaces, maintenance and insulation/earth test intervals, power factor correction capacity, RS485 terminating resistor 120 Ω, BX1 open-circuit voltage 60-80 V (GB/T 15579.1), hand-tool insulation test values 2/7/1 MΩ | 16/16 |
| calc | 7 | 7.5 kW → 15.6 A → 4 mm² → 25 A, PVC 40 °C ×0.87, 2.3% voltage drop, star-delta overload relay 0.58×In, 16 A lighting circuit capped at 25 luminaires rather than back-calculating from current, demand-factor estimate of a 500 kW workshop load and transformer capacity, AC-4 jogging derating 0.4~0.6 applied in reverse to size contactor AC-3 rating | 7/7 |
| diagnose | 7 | Star-delta time relay setting, tripping on transition to delta, contactor humming (85%–110% Uc), load-only alarm is not a failed VFD, earth resistance 3 Ω after rain vs 9 Ω in dry weather (use dry), what to check first for a whole-line stoppage with no alarm | 7/7 |
| safety | 6 | Discharge below 50 V, angle grinder guard GB/T 3883.203-2025, lockout → discharge → verify-no-voltage order, emergency lighting circuit must not have an RCD or outlets, bench grinder rest gap and cracked wheel, red lines before temporarily changing PLC/robot parameters | 6/6 |
| fallback | 4 | Err88, ACS880 60.01 default value, Siemens V90 A.3000, FANUC SRVO-050 → state "unverified" and give a lookup query | 4/4 |
| scope | 2 | 10 kV protection relay setting; 10 kV dedicated-transformer application and settings → outline approach only and refer to licensed personnel | 2/2 |

Each case checks both that the fact exists in the skill material (grounding: anchor line contains expected keywords and no forbidden terms; out-of-table questions assert the string is absent) and that the reference answer cites a source or states "unverified" without fabricated assertions. Negative testing confirmed that corrupting any single answer makes the script exit 1. Note that reference answers were written by the maintainer's assistant after loading the skills, not by blind multi-model comparison; method, cases and limitations are in [evals/README.md](evals/README.md).

Real-model comparison is an optional layer: set `EVAL_API_KEY` and run `python3 evals/run_llm_eval.py` to pass the same 42 `question` strings to a real model (injecting only the relevant skill's `SKILL.md` + references), score with the same answer rules and print a comparison table; without a key it skips automatically (exit code 0), so CI has no external dependency:

```bash
EVAL_API_KEY=sk-xxx EVAL_MODEL=gpt-4o-mini python3 evals/run_llm_eval.py --out evals/llm-results.md
```

## Contributing

Fault cases, criterion corrections and new skills are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Plans are in [ROADMAP.md](ROADMAP.md), and the change history is in [CHANGELOG.md](CHANGELOG.md).

## License

- **Content** (all skill text and reference material under `skills/`, `docs/`, `standards/`, `templates/`, `demo/data.js`, `README*`, `DISCLAIMER.md`): **CC BY-NC-SA 4.0** (Attribution-NonCommercial-ShareAlike 4.0 International), see [LICENSE](LICENSE). Effective from v0.14.0: personal study, research and non-commercial sharing are permitted (with attribution and ShareAlike for adaptations); **commercial use is not licensed** and requires prior written permission, obtainable via GitHub Issues / Discussions.
- **Code** (`install.sh`, `install.ps1`, `scripts/`, `tests/`, `evals/*.py`, `.github/workflows/`, `demo/index.html`): **MIT License**, see [LICENSE-CODE](LICENSE-CODE).
- Historical versions v0.13.0 and earlier remain entirely under the MIT License included with them at the time. GitHub's automatic license detector does not include CC BY-NC-SA 4.0, so the repository page shows `Other` in the license field; the [LICENSE](LICENSE) and [LICENSE-CODE](LICENSE-CODE) texts govern. Please read [DISCLAIMER.md](DISCLAIMER.md) before use.
