# flight

The one place where the flight controller is put together. It holds no product code: each repo keeps
its one job, and [`default.xml`](default.xml), a [`repo`](https://gerrit.googlesource.com/git-repo/)
manifest, records which commits work together. The projects sit side by side as plain git checkouts.

| Project | Job | Group |
| :--- | :--- | :--- |
| `flight` | This repo: manifest, build glue, cross-repo tests, the guide | default |
| `inav` | Chip drivers, the E902 program, and the rewritten flight code that real INAV replaces ([SPEC-FLIGHT-15]) | default |
| `inav-real` | Real INAV run by AbstractX, moving to C++ part by part; the program that will fly. `main` of the `inav` repository; `inav` above is its branch `flight-abstractx-path` | default |
| `iNavFlight/inav`, `betaflight/betaflight` | The originals at fixed commits, never edited; inside `inav-real/external` | default |
| `AbstractX` | API, TLP bus, runtime, HAL, targets, examples, SpecTrace | default |
| `abstractx-fpga` | FPGA IP | default |
| `pio2` | PIO | default |
| `buildroot` | Upstream Buildroot | linux |
| `linux-cubie` | The kernel | linux |
| `cubie-a5e` | Buildroot out-of-tree and Linux development | linux |

**What works and may it fly?** [docs/FLIGHT_READY.md](docs/FLIGHT_READY.md), judged by `tools/check_status.py`. How we got here and what not to repeat, with the triage of the old code: [docs/LESSONS.md](docs/LESSONS.md).

New here? Read [docs/SPECIFICATION.md](docs/SPECIFICATION.md) from [SPEC-FLIGHT-15] on, then `TODO.md`. Where each piece of INAV and Betaflight code came from and why: [docs/UPSTREAM_ORIGINS.md](docs/UPSTREAM_ORIGINS.md). Known faults of the Pico boards: [docs/PICO_ISSUES.md](docs/PICO_ISSUES.md).

The rules are in [docs/SPECIFICATION.md](docs/SPECIFICATION.md). Project management and enforcement use AbstractX's SpecTrace, run from the `AbstractX/` checkout, not copied here.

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

Updated 2026-12-27. The current target is the Cubie A7Z; ESP32, Pico and the QMTECH Zynq come later.

| Part | State |
| :--- | :--- |
| SITL | `cmake --workflow --preset sitl` passes with the pinned commits |
| IMU on the A7Z's E902 | 4 kHz (4,036 samples a second), none lost in 6 runs of 39 s with 7 cores busy. Measured before the SPI driver changed on 2026-12-25: to be repeated |
| E902 to INAV on Linux | shared memory: at most 0.25 ms late with 7 cores busy; RPMsg, still INAV's default: 3.1 ms |
| Compass | 10 Hz, no errors |
| GPS | u-blox 8 at 8 Hz, no samples lost |
| E902 memory | 125,584 of 131,072 bytes used, 8 KB stack included: 5,488 free (built 2026-12-26, not run) |
| Arming, failsafe, RC | in INAV and tested on the A7Z with RC packets made on the board; no real receiver yet |
| FPGA (`abstractx-fpga`) | Tang Nano 20K on the A7Z (2026-12-25): link, registers and LED strip work on the board; motors and RC in simulation only, no ESC or receiver yet. Tang Primer 25K: never loaded on a board |
| E902 to FPGA link | dual SPI at 10 MHz, 230 us round trip (AbstractX `fpga_link_app`); not used by INAV's E902 program yet |
| Flight code | real INAV 9.1.1 runs under AbstractX's scheduler and passes 18 simulated flights on a PC; its gyro filters are C++ now, equal to the original bit for bit when given its FFT ([SPEC-FLIGHT-15], [SPEC-FLIGHT-18]). In `inav-real`. Never run on the A7Z |
| Vibration notches | INAV's Linux build has none; ours use Betaflight's method and were better than INAV's in 9 of 9 test signals. No real flight data yet |
| Flying | not yet: sensor packets do not reach the new program, no motor output on the A7Z, and no RC from the FPGA |

The E902 and INAV have to be started by hand after each boot (`inav/README.md` has the commands). Open work is in [TODO.md](TODO.md).
