# flight Engineering Log

## 2026-11-07: The design was already written down, and was not read

* **Category**: `process-gap`
* **What was missed**: an AI session spent a long discussion proposing and withdrawing layouts (a new API spec, moving chip drivers to `applib/`, generic pulse interfaces), and asked the owner to restate a design already in `inav/docs/ARCHITECTURE.md`.
* **Which check should have caught it**: the retrieval step of the operating loop. It was not run on `inav`, because the session stayed in AbstractX and judged `inav` from its code.
* **Fix**: `AGENTS.md` names `inav/docs/ARCHITECTURE.md` as required reading. No automatic check can test this.

## 2026-11-07: A recursive sync filled the disk quota

* **Category**: `tool-bug`
* **Symptom**: `repo sync` with `sync-s="true"` on AbstractX made it 1.8 GB and failed with `Disk quota exceeded`.
* **Cause**: `sync-s` follows nested submodules recursively, including MicroPython's.
* **Fix**: no `sync-s`; `make sitl` fetches only `third_party/etl`.

## 2026-11-07: INAV builds and passes on its own copies

* **Category**: `product-bug`
* **What**: `make sitl` and all 20 INAV unit test suites pass, which looks like INAV works on AbstractX. It does not link `abstractx_core`, and it finds its own `asp_tlp64.hpp` first (44-byte payload and no CRC, against AbstractX's 40 bytes plus CRC).
* **Which check should have caught it**: none exists. `inav`'s engineering log (2026-10-25) records these headers as replaced; only `spsc_tlp_ring.hpp` was. [SPEC-FLIGHT-05] now requires it, and the check is not written yet.

## 2026-11-07: INAV chose its AbstractX by where it was checked out

* **Category**: `product-bug`
* **Symptom**: four INAV build folders held three different AbstractX paths, some pointing at a live working copy. `-DABSTRACTX_PATH=` was overwritten by `FORCE`.
* **Which check should have caught it**: none existed. A `make sitl` guard failed on the workspace at `~/projects/flight` before the fix and passed after; the CMake build now passes the path in, so the guard is gone.
* **Fix**: `inav/CMakeLists.txt` uses `ABSTRACTX_PATH` if passed, otherwise `external/AbstractX`, and stops with an error if the headers are missing.
* **Done**: committed to `inav` `master` as `ecd775a` and pinned.

## 2026-11-07: The matrix did not see tags in build files

* **Category**: `tool-bug`
* **Symptom**: `spectrace_matrix.py --matrix` showed requirements as SPEC-ONLY although `Makefile` and `default.xml` carried `@impl` tags.
* **Cause**: the scan covered only `CODE_EXTS`. AbstractX's own `CMakeLists.txt` tags were invisible too.
* **Fix**: in AbstractX ([SPEC-AUDIT-07]). The new test failed on the old tool and passes on the new one; AbstractX went from 28 to 24 SPEC-ONLY requirements. Change review still covers code files only.

## 2026-11-07: Replaced the Makefile with CMake presets

* **Category**: `process-gap`
* **Why**: a Makefile could only run separate builds side by side. As subdirectories, `inav` can link `abstractx_core` directly, and one compile database covers both.
* **Needed in AbstractX**: [SPEC-BUILD-04]: it builds as a subproject without its apps and tests, and its target files stopped using `CMAKE_SOURCE_DIR`.

## 2026-11-07: AbstractX's RTL and abstractx-fpga disagree

* **Category**: `process-gap`
* **What**: `abstractx-fpga` was split out with no PIO and with Wishbone, while `AbstractX/rtl` stayed all-PIO with no Wishbone, and AbstractX's rules were not changed. AbstractX does not mention `abstractx-fpga`, so a reader of its docs would build a design the Tang boards cannot hold.
* **Decision**: `abstractx-fpga` is the FPGA path ([SPEC-FLIGHT-08]).
* **Which check should have caught it**: none exists across repos. The copy check in `TODO.md` is meant to.

## 2026-11-13: flight-spectrace passed with two broken requirements

* **Category**: `process-gap`
* **What was missed**: [SPEC-FLIGHT-09] and [SPEC-FLIGHT-10] named `flight-spectrace` in `Verified by`. That is a CMake target, not a skill, so `spectrace_matrix.py --matrix` showed both as BROKEN. `cmake --build build/sitl --target flight-spectrace` still passed: it runs `--check-skills`, `--check-drift` and `--check-verifies`, and none of them looks at `Verified by` names.
* **Which check should have caught it**: `flight-spectrace`. No `spectrace_matrix.py` option fails on BROKEN alone; `--require-complete` also fails on every requirement not yet verified.
* **Fix**: `Verified by` now names `spec-change-review` and `host-tests`. The matrix went from 2 BROKEN to 0 on the same tool. A check that fails on BROKEN belongs in AbstractX (`TODO.md`).

## 2026-11-13: Working Pico code lives outside the manifest

* **Category**: `process-gap`
* **What was missed**: `rt-fc-offloader` holds Pico firmware that ran with one ESC and motor (DShot, ESC passthrough on the motor pin, 4-way, MSP), and its own `dshot.pio` and `esc_pio_uart.pio`. `pio2` holds `dshot_bidir.pio` and `esc_serial.pio`. Neither copy names the other, and the Pico companion ([SPEC-FLIGHT-11]) nearly started from scratch.
* **Which check should have caught it**: `flight-isolation` looks only at projects in `default.xml`, and `rt-fc-offloader` is not one. No check looks for copies yet ([SPEC-FLIGHT-05]).
* **Fix**: `TODO.md` moves the code into `abstractx-pico2-offload` and keeps one copy of each PIO program in `pio2`.

## 2026-11-13: The A5E's T527 runs too hot

* **Category**: `hardware-fact`
* **What**: the owner reports the Cubie A5E's T527 gets very hot; a heat sink is being worked out, and a Cubie A7Z is to be tried as the SBC target ([SPEC-FLIGHT-09]).
* **Not measured**: no temperature, load or ambient recorded yet (`TODO.md`).


## 2026-11-14: AbstractX was pinned on a side branch with a client name in it

* **Category**: `process-gap`
* **What was missed**: the AbstractX pin was `12e7800` on `flight-integration`, which had drifted from `main` (1 commit not on `main`, 15 on `main` not on it). That one commit made `coro.hpp` test INAV's include guard `COROUTINE_TASK_HPP`: INAV's name in generic code, and it worked only when INAV's header came first. Without it, SITL failed against `main` (`abstractx::coro::Task conflicts with a previous declaration`).
* **Which check should have caught it**: none. `flight-isolation` checks that pins are commits on the remote, not which branch they come from or whether a project names another inside its code.
* **Fix**: AbstractX `c1c63a3` adds a generic switch, `ABSTRACTX_NO_TASK_ALIASES` ([SPEC-ARCH-17]); `CMakeLists.txt` sets it for INAV ([SPEC-FLIGHT-03]); the pin moves to AbstractX `main` ([SPEC-FLIGHT-02]). The register-map half of `12e7800` (`include/pcie_bar_map.hpp`, aligned with abstractx-fpga's cores) was not taken: nothing uses it, and its `PwmBase` 0x40000300 equals `BaroBase`. It stays on `flight-integration` for the owner to decide (`TODO.md`).
* **Not checked**: no check yet that the AbstractX pin is on `main`.

## 2026-12-23: The development PC ran out of memory during a build

* **Category**: `process-gap`
* **Seen**: at 15:29 the kernel killed a browser process and then the Claude session. Work not committed survived; the session's temporary files did not.
* **Cause**: about 110 compiler processes at once, 7 GB on a 10 GB PC. The last build command found asked for 10 jobs, so the high count is not explained.
* **Rule until then**: few build jobs, inside a memory limit (`systemd-run --user --scope -p MemoryMax=6G`).

## 2026-12-26: Test runs failed for reasons outside the code

* **Category**: `process-gap`
* **`fpga-design`, fresh checkout**: `uv` made `.venv` from OSS CAD Suite's Python (`tabbypy3`), which does not start outside that suite (`libpython3.11.so.1.0` missing). Works with `UV_PYTHON=/usr/bin/python3` and the broken `.venv` removed. Not fixed in `CMakeLists.txt` yet.
* **AbstractX RTL tests**: compiling the Verilator model counts against their 60 s limit. With other suites on the same 4 cores, 11 of 11 ran out of time; the killed compiles left broken files that failed the next run. Passed after removing those build folders and running with `MAKEFLAGS=-j2`, though two took 55 and 57 s.

## 2026-12-26: The flight code was a rewrite that no test compared with INAV

* **Category**: `process-gap`
* **Seen**: every review of `inav` found new flight faults: 7 sign and frame faults that all 15 tests passed, then about 55 further findings.
* **Cause**: `inav` compiled no INAV source. Its rules asked for a port, its "parity" tests compared it with formulas typed by hand, and its documents reported that as "100 % bit-exact". Four tests held the same wrong sign as the code.
* **Which check should have caught it**: a test that builds and runs the original. `inav/TODO.md` said on 2026-12-22 that this was missing; work went on.
* **Fix**: [SPEC-FLIGHT-15] to [SPEC-FLIGHT-17]: INAV's own code flies, AbstractX replaces its scheduler and carries the data, and each border signal has a written contract.
* **Not done yet**: the build check that enforces it.

## 2026-12-27: INAV on Linux leaves out filters, and nobody could see it

* **Category**: `process-gap`
* **Seen**: INAV's Linux build has no vibration notches, no Kalman and no adaptive gyro filter. Real boards have the first two on by default. "INAV's own code flies" ([SPEC-FLIGHT-15]) was true, but not all of INAV's code.
* **Which check should have caught it**: none. The simulated aircraft does not vibrate, so every flight passed.
* **Fix**: C++ notches that run on Linux, unit tests that build the original files with those filters on, and a build error if INAV starts to build one of them on Linux. Five faults in INAV are written down with a test each.
* **Not done yet**: the adaptive filter (off by default in INAV); a list of everything else that INAV's Linux build switches off (`target/SITL/target.h`, `target/common_post.h`).

## 2026-12-27: Two reviews without our conclusions found what our tests did not

* **Category**: `process-gap`
* **Seen**: with all tests passing, two reviewers who knew nothing of the work found: old IMU data counted as new, control steps without time between them after a pause of Linux, a ground station that ends the flight program, a setting that turns disarmed motors, tests that passed when the flight failed, and documents that sent a newcomer to the stopped program.
* **Their rating before the fixes**: documentation 5, traceability 4, tests 6, design 6 of 10.
* **Fix**: each fault has a test that failed first where that was possible; documents and tags corrected.
* **Rule**: before a stage is called done, someone who did not write it reviews code and documents, and gets no conclusions from us.

## 2026-12-27: Login details in public repositories, and a checklist that judges itself

* **Category**: `process-gap`
* **Seen**: the `inav` repository, public, held the test board's address, user and password; `cubie-a5e` a Wi-Fi network name. The first-flight checklist of the stopped code still said "100% Complete".
* **Which check should have caught it**: none existed for either.
* **Fix**: removed from the branches, and from the whole history of `inav` (owner, 2026-12-27). Commit ids of `inav` changed; ids in this repository were moved to the new ones, but older versions of `default.xml` name commits that are gone. The password was public until then: the board needs a new one. `docs/FLIGHT_READY.md` lists what must be true with its proof, and `tools/check_status.py` decides ([SPEC-FLIGHT-23], [SPEC-FLIGHT-24]). Its first run found that the 4 kHz IMU measurement is older than the SPI driver in use.
* **Also**: ctest forgets its last results when somebody only lists the tests; the script keeps its own copy with the source it belongs to.

## 2026-12-31: The parts list said "have" for parts nobody had seen

* **Category**: `process-gap`
* **Seen**: `assembly/BOM.md` listed four Racerstar 2205S motors and four RS30A V2 ESCs as "Have", with cells, current and DShot600 taken from a shop's page. The owner has two motors, the motor is no longer made, and the ESCs are an older kind whose model and number nobody has read. The battery's "4 cells at most", the props' argument with "30 A" and the texts of the 3D drawing all rested on those rows.
* **Which check should have caught it**: the list's own rule, "Have: named by the owner or seen on the bench". It had no place for how many were seen, by whom and when, so a model name from a shop passed as a part on the table.
* **Fix**: the rows are corrected, new motors and ESCs are chosen with their reasons, and each "have" row says who said so and on which day.
* **Also**: a four-in-one ESC board in place of the FCHUB was proposed and worked through before the owner said that the FCHUB is bought and must be used. Which parts are fixed has to stand in the list before another part is proposed in their place; the FCHUB's row says it now.
* **Rule**: "Have" carries the number, who saw or named it, and the date. A value from a seller's page stays marked as such and never turns a part into "have".

## 2026-12-31: The ESC tab in Studio, and a configurator that had never met an ESC's memory

* **Category**: `process-gap`, `product-bug`
* **Seen (process)**: [SPEC-FLIGHT-28] said the ESC repository "has a first `studio_plugin/esc_plugin.py`". No branch of it had one; the line was written from a plan. `tools/studio.py --esc` looked for the file and would have ended with "is missing".
* **Seen (product, in the ESC configurator)**: its worker, run for the first time against something that keeps memory like an ESC (`abstractx-fpga`'s simulated FPGA with model ESCs), did not follow INAV's 4-way interface: the page of an erase went into the address with parameter 1, which INAV takes as page 1; the 4-way interface was entered with mode 0, which is INAV's serial pass-through; the signature was read high byte first; a flash went to motor 0 whichever ESC was chosen; "write all" wrote every ESC's settings to the ESC read last; a settings write erased the 512-byte page and wrote back only the bytes it had read; with INAV's 8 motors, ESC 5 to 8 were ESC 1 to 4 again. Its one recorded hardware session (`diagnostics/` there) shows no answered 4-way request, so none of this had been seen.
* **Which check should have caught it**: its unit tests used a stand-in that answered every command with "ok" and an empty identity, so a wrong erase could not show. Yesterday's end-to-end run here used the 4-way client with calls written for the test, not the worker.
* **Fix**: the worker follows INAV now; before a write or a flash it shows what the ESC reports, keeps a copy on disk, and refuses in words what does not fit (`esc_safety.py` there). `tools/test_esc_studio.py` runs the plugin's worker and its screen in Studio against the model ESCs and compares the models' memory at the end.
* **Shown to fail**: the old erase put back in the worker: the flash step and the model's memory fail ("differs from the image at 0x1A60"). The layout comparison switched off: "an image for another layout is refused" fails and the copy made before the next flash is not the ESC's own any more. The silent wire's row left empty on the screen: the screen test fails. Each fault was taken out again.
* **Seen (tool)**: `tools/studio.py` started Studio with the Python it ran in; on this PC that Python has no GUI library, so "one command" opened nothing. It starts Studio through `uv` then ([SPEC-FLIGHT-30]).
* **Rule**: a status line names a file only if the file was looked at that day. "End to end" means the program a person starts, not one of its parts with calls made up for the test.
* **Not checked**: a real ESC; the A7Z in between (`--esc-board` is written and never ran); a whole Bluejay image; the screen was drawn in a virtual display and read by the test, nobody looked at it.

## 2026-12-31: The plan for ESCs and power changed three times in one day

* **Category**: `process-gap`
* **Seen**: three plans on 2026-12-31, each written into `assembly/`. (1) `62e3f7d`: a four-in-one ESC board in the stack, proposed. (2) `5b2e84b`: four single 35 A ESCs on the arms and the Matek FCHUB-12S V2 under the frame, after the owner said the FCHUB was bought and had to be used. (3) This entry's commit: one ESC board in the stack (SpeedyBee BLS 60A 30x30) and a separate 5 V regulator (Pololu D24V50F5), after the owner asked whether another power board would help and allowed it, and said that FPGA and software must not limit the choice of ESC.
* **Why it turned**: plan 1 was proposed before anybody asked what was already bought. Plan 2 kept the bought board and paid for it in the design: the board under the frame, legs, a cover, crossed motor signals, ESCs of 35 A under a motor of 43 A.
* **Rule**: ask what is bought before a part is proposed. A constraint is written down together with what it costs in the design, so that the owner can weigh it.
* **Current**: plan 3. `5b2e84b` is a middle state; do not read it as the plan.
* **Not checked**: nothing of plan 3 is bought or measured. Its open points: `assembly/BOM.md`, "Measure first".

## 2026-12-31: Cross-repo cleanup across AbstractX, abstractx-fpga, pio2, and flight

* **Category**: `process-gap`
* `flight/.agents/skills/`: removed broken symlinks `fpga-build` and `fpga-fit` (previously missed by `spectrace_matrix.py --check-skills`), added symlinks for `e902-build-layout`, `pico-build`, `profile-report`, and `studio-gui-test`, updated `recording-review` (now covers `find_problems.py`, `link_report.py`, `get_blackbox.py`) and `upstream-merge` (`default.xml`).
* `flight/tools/studio.py`: passes `--no-builtin-flight` to AbstractX Studio, stops requiring/launching `SITL.elf` during `--esc-sim` / `--esc-board` without `--board`, fixes `--print` for ESC modes, and adds `--fpga` / `--fpga-sim` / `--fpga-board` to mount `abstractx-fpga/src/axfpga/studio_plugin.py`.
* `flight/CMakeLists.txt` & `CMakePresets.json`: sets `UV_PYTHON=/usr/bin/python3` and `ABSTRACTX_PATH` in `add_fpga_test`, adds `--check-links` to `flight-spectrace`, adds `flight-spectrace-all` and `flight-check-status`, and raises `fpga` preset timeout from 300 s to 900 s to match `esc-studio-*`.
* `flight/tools/check_isolation.py` & `check_status.py`: monitors `inav-real` and `abstractx-pico2-offload` in isolation checks, adds `abstractx-fpga` to `BUILT_FROM["inav-real"]` and `abstractx-pico2-offload` to secret scan, validates `board` proof dates, and checks working-tree diffs for measured files.
* Reconciled stale docs in `flight/README.md`, `flight/docs/GUIDE.md`, `flight/docs/SPECIFICATION.md` (Tang Nano 20K, SpeedyBee BLS 60A, `inav-real` / `abstractx-pico2-offload`, 2026-12-30 A7Z disarmed run), `flight/assembly/CARRIER_BOARD.md` (KiCad 10.0.9 installed), and `flight/docs/README.md` (0 broken/lost links).
* **Not checked**: full `inav-real` test suite re-run against updated `AbstractX`, physical A7Z/ESC hardware, bare-metal E906/E902/Pico cross-builds.
