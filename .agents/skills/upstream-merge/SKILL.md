---
name: upstream-merge
runs_on: host
verifies: "Every function taken from INAV or Betaflight is marked with where it came from, why and for which requirement, and a new upstream version is carried over function by function."
description: "Check skill. Marks code taken from INAV or Betaflight with its origin, reason and requirement, and lists what a new upstream version changes in it. Run when code or a chip driver is taken from INAV or Betaflight, when an INAV file is replaced, when the INAV pin moves, or when a new INAV or Betaflight release comes out."
---

# Skill: upstream-merge

**What it verifies**: Every function taken from INAV or Betaflight is marked with where it came from, why and for which requirement ([SPEC-FLIGHT-19]).

## The mark

One comment line above our code. The path starts at the project's `src/main`:

```
// @from inav drivers/compass/compass_hmc5883l.c: hmc5883lInit, hmc5883lRead | same [SPEC-DRV-03]: the compass on the A7Z; waits do not block
```

| State | Use it when |
| :--- | :--- |
| `same` | both versions were read line by line or run side by side, and do the same |
| `different` | ours differs on purpose; the text says how |
| `dropped` | not needed here; the text says why |
| `unchecked` | taken over, not compared yet. Never write `same` without comparing |

## How to run

From the workspace root:

```bash
python3 inav-real/tools/upstream.py check --also inav/src/drivers          # marks are right; replaced INAV files are fully marked
python3 inav-real/tools/upstream.py table --also inav/src/drivers > flight/docs/UPSTREAM_ORIGINS.md
python3 inav-real/tools/upstream.py changes 9.2.0 --also inav/src/drivers  # what INAV 9.2.0 changes in functions we took
python3 inav-real/tools/upstream.py changes TAG --project betaflight       # the same for Betaflight
```

## Moving to a new INAV version

1. Run `changes`. Decide for each function: carry it over, or write down why not.
2. Move the pin in `upstream.py`, `check_inav_unchanged.sh` and [SPEC-FLIGHT-15]. Apply the patches again.
3. Fly all scenarios. Compare each C++ part with the new original ([SPEC-FLIGHT-18]).
4. Run `check` and `table`. Put the list of carried and refused changes in the commit message.

## Pass criteria

`check` exits 0. After a pin move, every change that `changes` listed has a decision.

## Evidence

The output of `check`, and the decisions, in the commit message.

## Limits

It sees functions only. Changed constants, tables, structs and default settings in INAV are not listed: read the release notes and the diff of
`fc/settings.yaml`. Code without a mark is not found.
