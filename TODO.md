# TODO

The only task tracker for putting the repos together. Each repo keeps its own TODO for its own work.

## Direction (2026-12-26)

INAV's own core code flies the aircraft, AbstractX replaces its looping and carries the data, and Betaflight features come in one at a time: [SPEC-FLIGHT-15] to [SPEC-FLIGHT-17].
The stages and what ends each one are in `inav/PLAN.md`. Work on the rewritten flight code has stopped.

1. [x] (2026-12-27, PC) Stage 1: real INAV, run by AbstractX instead of its own scheduler, flies in a simulator.
2. [ ] Stage 2: the same program on the A7Z with live sensors, no motors.
3. [ ] Stage 3: RC and motors through the E902 and the FPGA, props off.
4. [ ] Stage 4: 30 minutes on the bench with flight code and video running.
5. [ ] Stage 5: first flights on plain INAV.
6. [ ] Stage 6: Betaflight features, one patch each.

What must be true before a flight is in `docs/FLIGHT_READY.md`; this list holds the work.

Owner to decide: which Betaflight features matter most.

## Found on the A7Z on 2026-12-30, in this order
Measured values: `inav-real/engineering_log.md`.
- [ ] **1 of 14 starts of INAV has late control steps the whole time.** Find the cause before motors: many short starts with `INAV_TRACE`, and the time of each wake-up.
- [x] AbstractX `gpio_irq`: a pin left on by the program before hung the next one. Fixed and shown on the board.
- [x] The Nano's design is in its flash (`abstractx-fpga` `9fdd750`). Still to do: a real power-off, then the link test.
- [ ] Owner: receiver wired to the FPGA (six PWM wires, 3.3 V only), then RC on the bench.
- [ ] INAV set up on the board: accelerometer and compass calibrated, `failsafe_throttle`, `align_mag`. Without these it does not arm, with RC or without.
- [ ] Later (owner, 2026-12-30: not connected yet): battery. The converter is an ADS1015. On the compass's I2C bus (header 3 and 5), read by the E902, supplied with 3.3 V. Missing: its driver on the E902 and the battery packet; INAV's side is done (`inav-real` [SPEC-IR-31]).
- [x] Studio plugin with live data: links, control step times, temperature, CPU load ([SPEC-FLIGHT-30]). Tried with the simulated flight only.
- [ ] The same with the real A7Z: `tools/studio.py --board root@<address>`.
- [ ] Camera (one Radxa 13M 214, forward) in the Linux image that runs INAV; then measure control step times and temperature with it streaming.
- [ ] Video started and stopped by an INAV switch: `vision-stream-board` is on the board and stays its own process, away from the flight core.
- [ ] Frame chosen (TBS Source One V6), ESC board in the stack and a separate 5 V regulator: `assembly/`. The FCHUB-12S V2 is not on the aircraft.
- [ ] Owner's order of work (2026-12-31): our PCB first (KiCad 10.0.9 is installed since that day), then frame and the rest.
- [ ] A check that an IMU board is real: identity register, self-test, noise at rest, sample rate. Not written.
- [ ] ESC firmware Bluejay (owner, 2026-12-30), flashed by Studio through A7Z and FPGA ([SPEC-FLIGHT-28]). In simulation since 2026-12-31: `tools/studio.py --esc <folder> --esc-sim` opens the configurator's tab on model ESCs; read, one setting, a small flash and the refusals are tested (`tools/test_esc_studio.py`). The first real ESCs are the owner's old ones (BLHeli bootloader, they worked with the Python client; kind not known); the aircraft's will be the four chips of the one ESC board (SpeedyBee BLS 60A, 8-bit BLHeli_S; its maker names Bluejay). The tab reads and shows any ESC that answers, writes only chips it knows, and shows a 32-bit ESC as "not supported yet". Next: new FPGA design on the Nano, one old ESC on the bench, read only (`--esc-board`, never tried); correct the models from what it says; a licence for the ESC repository and its branch `studio-plugin` pushed (owner); a real Bluejay image only after that.
- [ ] Found while writing the ESC tab, not changed (2026-12-31). Studio (`AbstractX`): a plugin is not told when Studio closes (the ESC and the live plugin both use `atexit`); a plugin that fails to load is one printed line and a missing tab. `abstractx-fpga` `tools/esc_server.py`: MSP questions it does not know get no answer, so the configurator waits out six time limits (about 8 s) when it connects; INAV answers those with an error packet. ESC configurator: `async_worker.py` still has the old 4-way forms; five tests of `unitTests/test_imgui_parity.py` fail on its main.
- [ ] E902: switch on two-way DShot and hand the motor speeds to INAV for its RPM filter. After the first motor tests.
- [ ] Carrier board with the Tang Nano 20K (owner, 2026-12-30; not the Primer 25K): net list from `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md` [SPEC-TN20K-04] and AbstractX's `CUBIE_A7Z_E902_WIRING.md`, then schematic, then layout.

## Cubie A7Z (the current target, [SPEC-FLIGHT-13])
- [x] IMU by data-ready interrupt on the E902: 1,008.9 Hz at Linux, no gap (2026-12-23, AbstractX `20fd835`).
- [x] GPS: u-blox 8 at 8 Hz, none lost (2026-12-23); UART4 receives by interrupt, [SPEC-E902-HAL-02].
- [ ] E902 memory: 5,488 of 131,072 bytes free (2026-12-26, before the FPGA link is added to `inav_e902`). Measure the real stack use; the profiler buffers (12 KB) are the first candidate, kept for now (owner, 2026-12-23).
- [x] Linux against the E902 on the same IMU (2026-12-23, AbstractX `engineering_log.md`, `apps/imu_latency_app`): the E902 missed nothing up to 8 kHz; Linux alone is about 50 us faster but misses samples at 8 kHz under load. E902 CPU use at 1 kHz since cut from 18 % to 12 %.
- [ ] Flight setup on the A7Z: keep `schedutil` and heat protection (owner, 2026-12-23: temperature must be supported), one core for the flight loop. With the IMU through shared memory the governor made no difference in 4 s runs; confirm with a longer run.
- [x] IMU at INAV's 4 kHz: `inav_e902` ran at 4 kHz with GPS and compass, 22 % of the E902 busy, 0 of 32,286 samples lost with 7 Linux cores loaded (2026-12-23).
- [x] IMU samples to the flight thread through shared memory: prototype measured on the A7Z at 4 kHz, 57 us typical and 93 us worst with 7 cores loaded, against 146 and 390 us through RPMsg. In `inav` since 2026-12-23 (`--link shm`), with a kernel driver and its own device tree node: at most 0.25 ms late with 7 cores loaded, RPMsg 3.1 ms.
- [x] INAV's tasks and IMU packet to motor command are in AbstractX's profiler (owner, 2026-12-26; `inav-real` [SPEC-IR-05]).
- [ ] Stage 2, A7Z: record the whole path with the CPUs busy: IMU chip to Linux (measured 2026-12-23: 57 us, worst 90), INAV, then back to the motor pin. AbstractX's scheduler against INAV's own (`-DINAV_OWN_SCHEDULER=ON`, which has no per-task records yet).
- [x] AbstractX: profiler clock on Linux and trace packet size (2026-12-27, `cb11971`).
- [ ] Before stage 2: logging and saving off the flight thread ([SPEC-FLIGHT-20]), with the one-second storage stop test. INAV's waits and file writes were searched 2026-12-27: settings are saved only while disarmed, the network is fixed, the blackbox file is open.
- [ ] AbstractX (needs the owner's OK to change): a trace file sink with its own writer thread.
- [x] First C++ part, the gyro filters ([SPEC-FLIGHT-18]): done 2026-12-27 on the PC.
- [ ] The same unit tests and flights on the A7Z's processor, then the next part (rate control and mixer).
- [x] INAV's Kalman gyro filter: written, tested, and left off because it did not help (`inav-real/docs/GYRO_FILTERS.md`).
- [ ] Before motors (`inav-real/docs/SPECIFICATION.md`): pull the power while settings are saved ([SPEC-IR-26] is tested on a PC only); thread priority, locked memory and own core tried on the board (written, `INAV_REALTIME`); what restarts the program after a crash; the E902 must never repeat a motor command by itself; motors starting again in the air after a stop.
- [ ] INAV's Configurator port answers anybody in the network without a password: keep it off the aircraft's Wi-Fi or protect it.
- [x] GPS jumps no longer take the aircraft along, without a barometer (`inav-real` [SPEC-IR-29]).
- [ ] Record the real GPS standing still for 30 minutes and in a walk, and run it through `gps_check.hpp`: how often is a good position called false?
- [ ] Dead roll or pitch gyro in flight: motors stay on, as in INAV (owner, 2026-12-27). Measure on the board how often a good chip repeats a value, then look again ([SPEC-IR-24]).
- [ ] INAV's decoder can not read about 2 frames in a log of 45 s, also in INAV's own file on Linux: find out why.
- [ ] After the first hover (owner, 2026-12-27, changed the same day): battery voltage. INAV's side is done ([SPEC-IR-31]). Missing: an analog-to-digital converter for the ESC board's current output (scale 400, 40 mV/A) and for a voltage divider on our PCB (proposed: ADS1115 on I2C, supplied with 3.3 V; the Tang Nano 20K has none), who reads it (E902 or Linux), and the packet.
- [ ] The battery scales and texts are still the FCHUB's: `inav-real/src/inav_glue.c` sets voltage scale 2100 and current scale 75 (current becomes 400, voltage depends on the divider); `inav-real/docs/SPECIFICATION.md` (battery hardware) and the battery row of the packet table in `docs/SPECIFICATION.md` name the FCHUB.
- [ ] Once the battery is measured: may the aircraft arm when it is low? INAV allows it. Without a converter it arms (first flight).
- [ ] After the first hover: telemetry to the transmitter.
- [x] The owner accepted the rest of `inav-real/docs/LINUX_DIFFERENCES.md` (2026-12-27).
- [ ] Waiting for the disk with `co_await` (owner, 2026-12-27): a coroutine hands over a block and goes on when it is written, the same call on Linux and on a Pico (SPI with DMA). On Linux the writer thread does the work first; compare with `io_uring` on the A7Z (is it in its kernel? worst time of handing over a block under load) before changing to it.
- [ ] A test for the same flights with INAV's own scheduler ([SPEC-IR-04]); done by hand once, before the C++ filters.
- [ ] Settings for the notches; they are fixed values today.
- [ ] Check the notch settings with a gyro recording from the real aircraft.
- [ ] Motor speed from the FPGA into an RPM filter.
- [ ] Owner: send the faults in `inav-real/docs/INAV_ISSUES.md` to INAV as pull requests?
- [x] `inav-real` is `main` of the `inav` repository and in `default.xml` (owner, 2026-12-27).
- [ ] Owner: new password on the test board; the old one is in the public history of `inav`.
- [ ] Guided checkout in AbstractX Studio ([SPEC-FLIGHT-25]), in this order:
  - [x] (2026-12-31, simulator only) Packet counts of both ends of every link in the profiler stream: the E902 passes on its own and the FPGA link's, INAV compares and numbers its motor commands (`inav-real` [SPEC-IR-39]). `tools/link_report.py` reads a recording.
  - [x] (2026-12-31, simulator only) Checkout steps for rows L2 to L7, with a flight that loses and damages packets on purpose on every link; shown by the Studio plugin, and drawn in its test.
  - [ ] Still missing for the links: the IMU chip's own loss count from the E902's driver in the stream (L1); packet counts in the FPGA itself (it reports errors only; `abstractx-fpga`, owner to decide); the legs nothing measures (IMU chip to E902, E902 to INAV, INAV to E902, E902 to FPGA).
  - [ ] Owner: limits for the leg times (L6), before the measurement on the board. Proposed: IMU sample to motor command at the E902 worst below 500 us, INAV alone worst below 250 us.
  - [ ] A step of its own for IMU, compass, GPS, RC, motors and logging; the faults lost RC, GPS, compass, IMU and held-up Linux as steps (flights today); the settings check.
  - [ ] The same on the A7Z with simulated sensors, then with real ones. The new E902 program with the counts was built (123,946 of 131,072 bytes) and never run on the board.
- [ ] One recording with INAV's blackbox bytes in it, and the script that takes the blackbox file out ([SPEC-FLIGHT-26]). Goes with moving the blackbox off the flight thread.
- [ ] Measure row B1 again: the E902's SPI driver changed on 2026-12-25.
- [ ] Second look at every row of gates 0 and 1 in `docs/FLIGHT_READY.md`.
- [ ] Fly ArduPilot's simulator through the same flights as ours ([SPEC-FLIGHT-22]); its source was read on 2026-12-27: `docs/ASSESSMENT.md`.
- [ ] After the first hover: open recordings in Studio ([SPEC-FLIGHT-27]), except the problem script, which stage 2 needs; ESC settings in Studio ([SPEC-FLIGHT-28]).
- [ ] Issue lists like `docs/PICO_ISSUES.md` for the Cubie A7Z and the ESP32-P4 ([SPEC-FLIGHT-21]).
- [ ] Compare the u-blox GPS driver with INAV's, then change its marks from `unchecked` ([SPEC-FLIGHT-19]).
- [ ] After the first flight: ST time-of-flight sensor looking down (owner, 2026-12-26). INAV 9.1.1 has drivers for VL53L0X (2.5 m) and VL53L1X (3 m), but `estimationCalculateAGL()` uses the distance only when a barometer works too, so it needs a small patch here.
- [x] Shared memory, not RPMsg, is the E902 to Linux link on the A7Z (owner, 2026-12-26, [SPEC-FLIGHT-17]). The new INAV program has to use it; `inav_linux_sbc` still starts with RPMsg unless given `--link shm`.
- [ ] Find why both links are about 0.5 ms late on an idle board.
- [ ] Carrier board for the A7Z, the Tang Nano 20K and the IMU (it was planned with the Primer 25K until 2026-12-30: `abstractx-fpga/hw/primer25k/CARRIER.md`): the A7Z's measurements, the IMU breakout, stacked or side by side.
- [ ] E902 reads RC from the FPGA; motor output through the FPGA.
- [x] Simulate AbstractX's E902 SPI driver against the `abstractx-fpga` RTL: `sim_test_e902_fpga_cosim` in AbstractX (2026-12-24). A Tang Nano 20K is connected to the A7Z.
- [ ] AbstractX: `test_fpga_link_wire` does not link in a Debug build (undefined `hal::spi2()`, `hal::Timer::get_ticks()`), so CI's "Static checks" fails since `b56f274`. Optimized builds link.
- [ ] `abstractx-fpga`: the pin is on branch `rc-decoder`; its `main` is still at `ef10493`. Owner to merge.
- [ ] Tang Nano 20K or Primer 25K on the A7Z: [SPEC-FLIGHT-13] names the Primer 25K, the bench uses the Nano 20K. Owner to decide.
- [ ] Start the E902 after boot without a manual step.

## INAV on AbstractX

> Superseded 2026-12-26 by [SPEC-FLIGHT-15]: the open items below that move or finish the rewritten flight code are stopped. Chip drivers for the fitted sensors still matter.

- [x] Delete `inav/include/asp_tlp64.hpp` and `pcie_bar_map.hpp`; use AbstractX's (completed 2026-11-08, inav pin `7a5c982`).
- [ ] Replace `inav/src/abstractx_engine/coroutine_task.hpp` with AbstractX's runtime and link `abstractx_core`:
  - [x] Link `libabstractx_core.a` into INAV SITL and host targets (`954e7a6`).
  - [x] Enforce `-fno-exceptions -fno-rtti` uniformly on SITL and test builds (`25903e4`).
  - [x] Port first sensor driver (`ICM-42688-P`) to `[SPEC-DRV-01]` on `abstractx::coro::Task` + `CoroutineIoEngine` with TLP bridge requests (`test_icm42688p.cpp`).
  - [x] Migrate callers from `icm42688p_legacy.hpp` to new `icm42688p.hpp` and delete `icm42688p_legacy.hpp`.
  - [ ] Port remaining drivers (`BMP280`, `DPS310`, `QMC5883L`, `BMI088`, `MPU6000`, `MS4525DO`) to `[SPEC-DRV-01]`.
  - [ ] Migrate `flight_engine_template.hpp` and SITL scheduler off `coroutine_task.hpp` to `asp_coro.hpp`.
  - [ ] Delete `inav/src/abstractx_engine/coroutine_task.hpp`.
- [ ] Check whether `asp_coro.hpp`'s TLP awaiters can sit under `inav`'s `TlpChannel`. Change AbstractX only if its API lacks something.
- [ ] Compare `inav/src/target/linux_common` and its Pico code with `AbstractX/targets`; remove what duplicates them, keep routing.
- [ ] `pio2` on SpecTrace: drift in 23 requirements (paths to code not yet written, e.g. `tests/uvm/`, `tools/hil/`); 2 unbacked `@verifies` (`tests/test_host_frame.py`, `tests/test_trace_ctf.py`).
- [ ] `abstractx-fpga` on SpecTrace: 2 BROKEN (`[SPEC-TN20K-01]`, `[SPEC-TN20K-02]` name `fpga-build`, no such skill); drift in `[SPEC-ZYNQ-07]` (`rtl/pio/`, `asp_pio_wrap.sv`); 3 unbacked `@verifies` (`[SPEC-FPGA-CLK-01]`).
- [ ] Fix `inav`'s docs: addresses in `ARCHITECTURE.md` differ from its code; 8 kHz vs the 1 kHz decision; "100% COMPLETE" claims.

## Builds & Platforms
- [x] `sitl` preset on the real AbstractX runtime: builds and passes 100% (9/9 tests pass).
- [ ] `pico` preset: Pimoroni Pico Plus 2 W firmware. The Pico SDK must load before the top-level `project()`.
- [ ] Radxa Cubie A5E heterogeneous tri-compute platform:
  - [ ] Linux PREEMPT_RT kernel (`linux-cubie`, branch `cubie-linux-7.1`): verify `isolcpus=3 nohz_full=3 rcu_nocbs=3` boot parameters.
  - [ ] Buildroot out-of-tree (`BR2_EXTERNAL=cubie-a5e/project-cubie-a5e`, `LINUX_OVERRIDE_SRCDIR=linux-cubie`): generate AArch64 rootfs and toolchain.
  - [ ] Real-time co-processor firmware (XuanTie E906 RISC-V @ 200–400 MHz): build `inav_e906_app.elf` / `gps_imu_app` for RemoteProc deployment (`/lib/firmware/`), handling SPI1 IMU DMA, UART3 GPS, and I2C compass over shared SRAM (`0x40000000`).
  - [ ] Host flight binary: cross-compile `inav_linux_sbc` for AArch64 to run on isolated Core 3 under `SCHED_FIFO` 99 + `mlockall`.
  - [ ] Companion Pico 2 / Pico 2 W, Wi-Fi off ([SPEC-FLIGHT-11]; Tang Nano 9K/20K stays an alternative), on native PIO with `pio2` programs:
    - [ ] 5-wire Dual-SPI target on PIO with `INT_REQ` doorbell, decoding 64-byte TLPs.
    - [ ] DShot motor outputs.
    - [ ] ESC serial passthrough on the motor pins (configuration and firmware update), disarmed only.
    - [ ] NeoPixel.
    - [ ] 6-channel RC PWM decode.
    - [ ] PIO state-machine budget for all of the above on the RP2350's 12 state machines.
- [ ] A7A kernel: it is on another branch (`a7a_remoteproc_camera_usb`). Decide how to build it.
- [ ] A7A I/O companion: Pico 2, same as A5E ([SPEC-FLIGHT-11]).
- [ ] Pi Zero 2 W as the SBC ([SPEC-FLIGHT-09], 2026-11-13):
  - [ ] Check that `spi-bcm2835` has no dual mode (plain SPI to the Pico is decided either way); IMU and Pico link on separate SPI buses.
  - [ ] Video encoding to the SD card next to a 1 kHz loop: hardware encoder, on cores other than the flight core; measure loop jitter and SD write latency with recording on and off.
  - [ ] GPS on the PL011 UART (Bluetooth off); temperatures under flight load with recording.
- [ ] Try the Cubie A7Z as the SBC target ([SPEC-FLIGHT-09], 2026-11-13): the A5E's T527 runs too hot. Record board temperatures (idle, under the flight load) for both, with and without a heat sink, in `engineering_log.md`.
- [ ] Update `inav/docs/ARCHITECTURE.md` and `AbstractX/docs/tier3_targets/bsp/E906_COPROCESSOR_ARCHITECTURE.md`: the A5E companion is a Pico 2, not a Gowin FPGA.
- [ ] ESP32-P4 and HITL: check what exists.
- [ ] ESP32-P4: measure flight loop delay while it records video, before choosing it for both jobs (test in AbstractX's ESP32-P4 Waveshare document, section 7).
- [ ] Connect AbstractX C++ TLP transport to `abstractx-fpga` Verilator simulation:
  - Architecture clarified: Two edge transports depending on deployment target (Tang FPGA is 5-wire Dual-SPI; QMTECH Zynq-7020 is AXI4-Lite). Both unpack to 64-byte TLPs over internal AXI-Stream into `asp_router`, driving `asp_wishbone_master` for peripheral IP blocks.
  - [x] Verified in `abstractx-fpga` pytest suite under Verilator (17/17 tests pass for both `spi_fabric` and `axi_fabric`).
  - [ ] Connect AbstractX C++ TLP client over socket/shm to Verilator simulation.

## Pico 2 I/O Companion (`[SPEC-FLIGHT-11]`)
- [x] Create `tcmichals/abstractx-pico2-offload` (public), first commit `722cc58`: spec `[SPEC-OFFLOAD-01..06]`, `AGENTS.md`, `engineering_log.md`, skills, GPL-3.0-or-later; SpecTrace checks clean.
- [ ] Add it to `default.xml`, the [SPEC-FLIGHT-05] owner table, `README.md` and `tools/check_isolation.py`.
- [ ] `abstractx-pico2-offload`: link AbstractX's Pico target with Wi-Fi off (`ABSTRACTX_PICO_WIFI=OFF`, presets `pico2w-nowifi` / `pico2`, AbstractX `001cef1` [SPEC-PICO-CFG-01]) instead of `abstractx_core` alone, and drop its `EXCLUDE_FROM_ALL` workaround.
- [ ] Move ESC passthrough, 4-way and MSP from `rt-fc-offloader/firmware` into it; mark `rt-fc-offloader`'s Pico path retired.
- [ ] Compare `rt-fc-offloader`'s `dshot.pio` and `esc_pio_uart.pio` (run on hardware) with `pio2`'s `dshot_bidir.pio` and `esc_serial.pio`; keep one copy, in `pio2`.
- [ ] Add NeoPixel and 6-channel PWM-decode programs to `pio2`.
- [ ] Name the link's owner and move the link behaviour in [SPEC-FLIGHT-11] there.
- [ ] `abstractx-fpga` `asp_spi_frontend`: add the exchange command, 2 dummy bytes and IO1 status, so a Tang stays interchangeable. Check whether it drives IO0 on the clock right after the command byte (possible contention).
- [ ] Check that the A527 SPI controller and `spi-sun6i` do dual mode and capture IO1 during the single-bit phase.
- [ ] Bench: Pico 2 W SPI target, CRC-error sweep over SCLK, scope the turnaround; record in the evidence ledger.
- [ ] Choose the link watchdog timeout.

## SITL Simulation & Studio Visualizer (`[SPEC-SITL-07]`, `[SPEC-FLIGHT-10]`)
- [x] Flight testing with interactive transmitter sticks in AbstractX Studio (`inav_plugin.py`):
  - [x] Interactive on-screen gimbals: upgraded `_render_gimbals()` with mouse/touch drag interaction and spring-return centering (Pitch/Roll/Yaw) / hold (Throttle).
  - [x] Cockpit controls: Arm/Disarm switch (CH5 AUX1), Flight Mode selector (CH6 AUX2: Angle, Acro, RTH), and Quick Throttle presets (Cut 0%, Idle 10%, Hover 50%, Climb 65%, Full 100%).
  - [x] Stick injection into SITL flight engine: stream channels at 30 Hz via `MSP_SET_RAW_RC` (TCP :5760).
  - [x] SITL closed-loop flight loop: 6-DOF physics, vertical climb/altitude dynamics, rate PID, and QuadX mixer responding live to stick inputs.
  - [ ] USB Gamepad / RC Radio Joystick: poll connected USB transmitter (OpenTX/EdgeTX over USB) and map axes.
  - [ ] Interactive fault injection: GUI triggers for RC signal loss, GPS glitch/loss, motor failure, and sensor noise.

## Cleaning up & Boundary Enforcement
- [x] Remove `inav/external/AbstractX` ([SPEC-FLIGHT-04]; inav `57cd0b0`, 2026-11-08).
- [ ] Scrub isolation violations (`check_isolation.py`):
  - [x] Remove hardcoded `/home/tcmichals` paths from `inav/src/flight/*.hpp` and `inav/tools/`.
  - [x] Replace absolute `file:///home/tcmichals/...` markdown links in `inav/README.md` and `inav/.agents/AGENTS.md`.
  - [x] Replace sibling relative paths (`../AbstractX`) in `inav/CLAUDE.md`, `inav/README.md`, `pio2/AGENTS.md`, and `pio2/src/pio2/trac.py`.
  - [ ] Scrub remaining doc links in `inav/docs/*.md` and `.vscode/`.
  - [ ] Enable build failure on `check_isolation.py` once violations are scrubbed.
- [ ] Remove `AbstractX/rtl/pio` ([SPEC-FLIGHT-04]).
- [ ] Retire `AbstractX/rtl` and its FPGA boards in favour of `abstractx-fpga` ([SPEC-FLIGHT-08]). A step of its own: AbstractX's specs, tests, rules and `rtl/pio` submodule refer to it. Ask the owner before deleting anything.
- [ ] Update `AbstractX/AGENTS.md` section 11 & docs: record that Wishbone is the internal FPGA peripheral interconnect driven by `asp_wishbone_master`, while external transports are Dual-SPI (Tang) and AXI (Zynq).
- [ ] One register map: align `AbstractX/include/pcie_bar_map.hpp` offsets with `abstractx-fpga/cores/*.json` (dshot `throttle0..3` at 16..28, `sys_regs`, `pwm_decoder`, `neopixel`). Done once in AbstractX `12e7800` on `flight-integration`, not on `main`, so not in the pin since 2026-11-14. Owner to decide: take it to AbstractX `main` (its `PwmBase` 0x40000300 equals `BaroBase`), and delete `flight-integration` after.
- [x] Retain `pio2` for Zynq deployment: use the micro-programmable PIO tile in the Zynq-7020 Artix-7 PL (ample LUT capacity on XC7Z020 compared to Tang 9K/20K). Small boards (RP2350) use native hardware PIO.
- [ ] Zynq boards: `AbstractX/hw/zynq7000/buildroot_external` and `QMTECH/zynq_qmtech_xc720`.
- [ ] `tools/visualizer/flight_plugin.py` (AbstractX) and `inav/tools/studio_plugin`: example or duplicate?
- [ ] Guide: how to build the flight controller, in `docs/`.
- [ ] SpecTrace verification matrix: link evidence ledger and `@verifies` annotations for `[SPEC-FLIGHT-01]` through `[SPEC-FLIGHT-12]`.
- [ ] `flight-isolation` should check that the AbstractX pin is a commit on AbstractX `main` ([SPEC-FLIGHT-02], `engineering_log.md` 2026-11-14).
- [ ] `flight-spectrace` should fail when the matrix shows a BROKEN requirement; today no `spectrace_matrix.py` flag does that without also failing on every unverified one (`engineering_log.md`, 2026-11-13).
- [ ] Add a workspace target that runs the SpecTrace checks with `--root` for each project ([SPEC-FLIGHT-12]).

## Parked (owner, 2026-12-26): Pico, after INAV on the A7Z
- [ ] Answer the open questions in `docs/PICO_ISSUES.md` on a Pimoroni Pico Plus 2 W, and choose its log storage.
