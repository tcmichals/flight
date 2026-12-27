# How we got here, and what not to repeat
<!-- @impl [SPEC-FLIGHT-07] docs/SPECIFICATION.md: lessons that cross repos. -->

Sources: the engineering logs of `inav`, `flight` and `inav-real`, and their commit history. What works today is not here but in [FLIGHT_READY.md](FLIGHT_READY.md).

## The way

| When | What was done | What came of it |
| :--- | :--- | :--- |
| Aug 2026 | INAV and Betaflight rewritten in C++ from reading them, 39 commits in the first three days, tools and 3D displays included | Documents said "100 % bit-exact". No INAV source was ever compiled |
| Oct 2026 | Real sensors on the Cubie A5E; many targets at once (Pico, Zynq, Tang, A5E) | The sensor path worked. The motor output was thrown away on every board |
| Nov 2026 | Split into repositories, tied by the `flight` manifest | Copies and wrong versions found: INAV used its own packet format and four build folders had three AbstractX versions |
| 22 Dec | First deep code review | Coroutine memory overwritten after about 310 steps; control output 1000 times wrong; more |
| 23 Dec | Cubie A7Z: E902 reads the sensors, shared memory to Linux | Good and still in use: 4 kHz, none lost, at most 0.25 ms late |
| 26 Dec | Another review: 7 sign faults that all 15 tests passed, then about 55 findings | Rewrite stopped. Real INAV flies, AbstractX runs it |
| 27 Dec | Real INAV under AbstractX, first C++ part, two independent reviews | 36 tests, 18 of them flights; six faults found in INAV; four serious ones in ours, fixed |

## Mistakes, and what stops them now

| Mistake | What it cost | What stops it now |
| :--- | :--- | :--- |
| Rewrote everything at once, by reading | every review found new differences | one part at a time, from working code ([SPEC-FLIGHT-18]) |
| "Same as INAV" tested against formulas typed by hand; four tests held the same wrong sign as the code | false trust for four months | tests compile INAV's own files at the pin ([SPEC-FLIGHT-15]) |
| "100 % complete" typed into documents | nobody saw what was missing, the first-flight checklist included | only a script decides, from proof ([SPEC-FLIGHT-23]) |
| The gap was written down (22 Dec: "no test against INAV's source") and work went on | four more days of fixing the wrong code | an open row keeps its gate closed. **Rule: a gap in the proof comes before the next feature** |
| Tests checked what we thought of. None stopped time, repeated a packet or used the network | a 2 ms pause tipped the simulated aircraft over, with all tests passing | faults are injected on purpose, and someone who did not write the code reviews it |
| Tests that could not fail: a hover test passed with the motors off; a trace test passed when its flight failed | faults hidden | a new test must be seen failing once |
| Signs and units at the border between sensors and flight code were written nowhere | most sign faults sat there | one table with directions, units and time-outs ([SPEC-FLIGHT-17]) |
| INAV's Linux build silently leaves out filters | flew without vibration notches | build check for the filters. **Still open: the rest of `SITL_BUILD`** (row P16) |
| The simulator sent packets with numbers, the real E902 sends none; missing packets were counted nowhere | "no packets lost" could not be shown | the simulator sends what the E902 sends; rows L1 to L7 |
| Many boards at the same time | none finished | one target, the A7Z; the others are parked |
| Copies of the same file in several repositories | different packet formats | one owner per block, fixed versions in `default.xml` |
| "Better" assumed: Betaflight's notches with their default settings were worse in some signals, the Kalman filter did not help | would have flown the worse one | measured before chosen ([SPEC-FLIGHT-22]) |
| Password and network name in public repositories | must be changed on the board | `tools/check_status.py` looks ([SPEC-FLIGHT-24]) |

## Triage of the old code
The old code is on branch `flight-abstractx-path` of the `inav` repository. Lines are rounded.

| Part | Lines | Decision | Why |
| :--- | ---: | :--- | :--- |
| E902 program (`src/target/cubie_e902`) with the ICM-42688-P, HMC5883L and u-blox drivers: 9 files | - | **keep**, move to `main` with stage 2 | ran on the A7Z; the only old files the new program needs |
| Shared-memory receiver in `src/target/linux_sbc`, thread set-up in `src/target/linux_common` | - | **take the method**, not the file | measured on the A7Z, but built around the old flight code |
| `src/flight`, `src/sensors`, `src/config`, `src/scheduler`, `src/logging`, `src/msp` | 8,800 | **retire** | INAV's own code does this now. Stays for comparison until real INAV has run on the A7Z |
| `src/abstractx_engine` | 600 | **retire** | old coroutine engine; AbstractX's is used |
| Other chip drivers (BMP280, DPS310, MS5611, QMC5883L, IST8310, BMI088, MPU6000, MS4525DO, RC and ESC) | - | **retire** | not fitted, on the old engine, never run on a board as far as the logs show |
| Pico target | - | **parked** | after the A7Z; `PICO_ISSUES.md` |
| Tests | 5,600 | keep those of the kept drivers, **retire** the rest | `submodule_differential_test` and `full_stack_parity_test` prove nothing about INAV |
| Python tools, 3D displays | 3,900 | not reviewed; decide when one is needed | the Studio plugin is used by AbstractX's Studio |
| Documents | - | the stopped ones carry a notice | |

Retire means: no work and no motors. Files are deleted only when the owner says so.

## What worked and stays
* Sensor reading on the E902 and shared memory to Linux: measured under full load.
* INAV's real code, unchanged, with our parts put in by the linker.
* Comparing each C++ part with the original, sample by sample.
* Independent review without our conclusions.
* Engineering logs that say what was not checked. They made this page possible.
