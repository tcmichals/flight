# flight

The one place where the flight controller is put together. It holds no product code: each repo keeps
its one job, and [`default.xml`](default.xml), a [`repo`](https://gerrit.googlesource.com/git-repo/)
manifest, records which commits work together. The projects sit side by side as plain git checkouts.

| Project | Job | Group |
| :--- | :--- | :--- |
| `flight` | This repo: manifest, build glue, cross-repo tests, the guide | default |
| `inav` | Chip drivers, the E902 program, and the rewritten flight code that real INAV replaces ([SPEC-FLIGHT-15]) | default |
| `inav-real` | Real INAV run by AbstractX, moving to C++ part by part; the program that will fly. `main` of the `inav` repository; `inav` above is its branch `flight-abstractx-path`, which this program no longer needs to build | default |
| `iNavFlight/inav`, `betaflight/betaflight` | The originals at fixed commits, never edited; inside `inav-real/external` | default |
| `AbstractX` | API, TLP bus, runtime, HAL, targets, examples, SpecTrace, Studio + Plugin SDK | default |
| `abstractx-fpga` | FPGA IP & Studio plugin | default |
| `abstractx-pico2-offload` | Pico 2 offload firmware | workspace |
| `pio2` | PIO | default |
| `buildroot` | Upstream Buildroot | linux |
| `linux-cubie` | The kernel | linux |
| `cubie-a5e` | Buildroot out-of-tree and Linux development | linux |

**What works and may it fly?** [docs/FLIGHT_READY.md](docs/FLIGHT_READY.md), judged by `tools/check_status.py`. How we got here and what not to repeat, with the triage of the old code: [docs/LESSONS.md](docs/LESSONS.md).

New here? Start with [docs/SYSTEM.md](docs/SYSTEM.md) (3-layer Google `repo` architecture and dataflow), then [docs/GUIDE.md](docs/GUIDE.md) for a simulated flight, [docs/FIRST_HOVER.md](docs/FIRST_HOVER.md), and [docs/SPECIFICATION.md](docs/SPECIFICATION.md) from [SPEC-FLIGHT-15] on. Where each piece of INAV and Betaflight code came from and why: [docs/UPSTREAM_ORIGINS.md](docs/UPSTREAM_ORIGINS.md). Known faults of the Pico boards: [docs/PICO_ISSUES.md](docs/PICO_ISSUES.md).

The rules are in [docs/SPECIFICATION.md](docs/SPECIFICATION.md); all documents are indexed in [docs/README.md](docs/README.md). Project management and enforcement use AbstractX's SpecTrace, run from the `AbstractX/` checkout, not copied here.

## Use
The program that will fly is built as its own README says, `inav-real/README.md`.

```bash
mkdir flight-workspace && cd flight-workspace
repo init -u git@github.com:tcmichals/flight.git -b main     # add -g default,linux for Linux builds
repo sync -c

cmake --workflow --preset sitl                     # build and test the drivers and the stopped rewrite in `inav`, not the program that will fly

ctest --preset fpga                                # abstractx-fpga in simulation; needs OSS CAD Suite and uv

cmake --build build/sitl --target flight-status    # the checked-out commits
cmake --build build/sitl --target flight-spectrace # AbstractX's SpecTrace checks on this repo
cmake --build build/sitl --target flight-matrix    # requirement -> code -> skills
cmake --build build/sitl --target flight-isolation # which repos still refer to a sibling (report only)
```

To work on a project, `repo start <topic> <project>` puts it on a branch; `repo sync` otherwise leaves
projects on the pinned commit. To record what is checked out as new pins: `repo manifest -r`, then copy the revisions into `default.xml`.

## Status

Updated 2026-12-31. The current target is the Cubie A7Z; ESP32, Pico and the QMTECH Zynq come later. See [`assembly/README.md`](assembly/README.md) for wiring/BOM and `tools/studio.py` for the Studio launcher (`--no-builtin-flight`, `--esc-*`, `--fpga-*`).

| Part | State |
| :--- | :--- |
| Flight program (`inav-real`) | real INAV 9.1.1 under AbstractX; 102 tests on a PC. First disarmed A7Z bench run completed 2026-12-30 (47 s loaded; 1/14 start anomaly still open) |
| The E902's program for sensors, motors and RC (`inav-real/board/cubie_e902`) | ran disarmed on A7Z with INAV + FPGA on 2026-12-30; ~125 of 128 KB SRAM used (only ~5 KB free) |
| Sensors on the A7Z, with the older E902 program (`inav`) | 2026-12-23: IMU 4 kHz, none lost with 7 cores busy; compass 10 Hz; u-blox 8 at 8 Hz. To be repeated with the new program |
| E902 to Linux | shared memory: at most 0.25 ms late with 7 cores busy (RPMsg: 3.1 ms) |
| FPGA (`abstractx-fpga`) | Tang Nano 20K on the A7Z (2026-12-25): link, registers and LED strip work; motors and RC in simulation only. No ESC or receiver yet |
| Flying | not yet. What is missing: [docs/FLIGHT_READY.md](docs/FLIGHT_READY.md). The plan: [docs/FIRST_HOVER.md](docs/FIRST_HOVER.md) |

The E902 and INAV have to be started by hand after each boot (`inav/README.md` has the commands). Open work is in [TODO.md](TODO.md).
