# flight specification

### `[SPEC-FLIGHT-01]` Only This Repo Knows the Others
* **Requirement**: a project must not name a sibling by path or expect one at a location. This repo
  passes each dependency in: `ABSTRACTX_PATH` to INAV, `BR2_EXTERNAL` and `LINUX_OVERRIDE_SRCDIR` to Buildroot.
* **Why**: the repos reached into each other through `../` paths, home-directory paths and copied
  files, so a build depended on where it was checked out (2026-11-07: four INAV build folders held three different AbstractX paths).
* **Verified by**: `flight-isolation`
* **Implementation Target**: `CMakeLists.txt`, `tools/check_isolation.py`
* **Not implemented yet**: `tools/check_isolation.py` only reports. It fails the build once the existing references are removed. `BR2_EXTERNAL` and `LINUX_OVERRIDE_SRCDIR` have no build target yet.

### `[SPEC-FLIGHT-02]` The Manifest Pins Are the Tested Set
* **Requirement**: `default.xml` pins every project to a commit, never a branch, and the commit must be on
  its remote. The one exception is this repo, which holds the pins and follows `main`. Move a pin only after the builds and
  tests for that change pass, and record the command and its result in the commit message.
  AbstractX is pinned to a commit on its `main` (it is generic code; nothing for flight lives on a side branch of it).
* **Why**: no single repo can show that its version works with the others.
* **Verified by**: `flight-isolation`
* **Implementation Target**: `default.xml`

### `[SPEC-FLIGHT-03]` No Product Code Here
* **Requirement**: this repo holds the manifest, build glue, cross-repo tests and the guide. The Buildroot
  out-of-tree stays in `cubie-a5e/project-cubie-a5e`. `CMakeLists.txt` adds the projects as subdirectories, one CMake preset per target; the workspace root links to it.
  When two projects clash at build time, the glue sets the other project's generic switch (for INAV, which keeps
  its own `abstractx::Task` engine: `ABSTRACTX_NO_TASK_ALIASES`, AbstractX `[SPEC-ARCH-17]`); no project tests another's names.
* **Why**: otherwise this becomes one more place where the same thing lives.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `CMakeLists.txt`

### `[SPEC-FLIGHT-04]` Manifest, Not Submodules, Between Projects
* **Requirement**: projects are tied together only by `default.xml`. A project keeps submodules only for
  third-party code of its own, and must not hold another project in this manifest as a submodule.
* **Why**: decided 2026-11-07. Side-by-side checkouts avoid nested copies, and a Linux group keeps the large kernel out of a flight-only checkout.
* **Verified by**: `flight-isolation`
* **Implementation Target**: `default.xml`
* **Implemented** (2026-11-08): `inav/external/AbstractX` is removed (inav `57cd0b0`); INAV takes AbstractX from this workspace through `ABSTRACTX_PATH`.
* **Not implemented yet**: `AbstractX/rtl/pio` still breaks this (`TODO.md`).

### `[SPEC-FLIGHT-05]` One Owner per Block, No Copies
* **Requirement**: each block has one owner, and every other project uses it from there:

  | Block | Owner |
  | :--- | :--- |
  | Flight code: attitude, position, PID, mixer, navigation, failsafe, arming, settings, MSP, blackbox | upstream INAV, unmodified, plus the patch list ([SPEC-FLIGHT-15]) |
  | INAV's build, patch list, adapter and simulator | the new project of [SPEC-FLIGHT-15] |
  | Chip drivers (IMU, barometer, compass, ...; one per chip, inav `[SPEC-DRV-01]`) and the E902 program | `inav` |
  | API, TLP bus, runtime, `hal/`, low-level drivers (SPI, I2C, UART, GPIO, DMA, timers), `IIoProcessor`, targets, transports | `AbstractX` |
  | Examples and prototype chip drivers (`applib/`) for bring-up; flight code never uses them | `AbstractX` |
  | FPGA RTL and IP, and their register maps ([SPEC-FLIGHT-08]) | `abstractx-fpga` |
  | PIO | `pio2` |
  | CPU and SoC hardware facts: registers, IRQs, pins per chip | `AbstractX/targets/*/include/hal/ports.hpp` |
  | Aircraft wiring: which pin goes where on this airframe | `inav` |
  | Which versions work together | `flight` |
  | Kernel | `linux-cubie` |
  | Buildroot out-of-tree, Linux development | `cubie-a5e` |

* **Why**: `inav` holds its own TLP headers (with a different layout) and coroutine engine, and does not link `abstractx_core`. Its `docs/ARCHITECTURE.md` already describes the right design; nothing enforced it.
* **Verified by**: `flight-isolation`
* **Implementation Target**: `tools/check_isolation.py`
* **Not implemented yet**: the check does not yet look for copied files.

### `[SPEC-FLIGHT-06]` AbstractX's SpecTrace, Not a Copy
* **Requirement**: this repo uses AbstractX's rules, skills and tools from the `AbstractX/` checkout in the workspace:
  requirements in `*SPECIFICATION.md`, `@impl` and `@verifies` tags, `Verified by` lines. Tools run with `--root flight` and are never copied here.
  Skills are links to AbstractX's; only skills about this repo itself live here.
* **Why**: the owner's decision, 2026-11-07. A copy of the tools is one more thing to drift.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `CMakeLists.txt`

### `[SPEC-FLIGHT-07]` Docs Here Are About Putting It Together
* **Requirement**: `docs/` holds the index, the guide and cross-repo evidence. Documents that belong to a project stay in that project and are linked, never copied.
  `engineering_log.md` holds lessons that cross repos, in AbstractX's format and categories; a lesson about one project goes in that project's log.
  A guide step counts as shown only with a record in `docs/verification/evidence/ledger.jsonl`.
* **Why**: decided 2026-11-07. Copied docs drift as copied code does.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `docs/README.md`, `docs/GUIDE.md`

### `[SPEC-FLIGHT-08]` abstractx-fpga Is the FPGA Path; Small Boards Carry No PIO Tile
* **Requirement**: `abstractx-fpga` is the single source of truth for FPGA RTL, IP blocks and their register maps.
  * Transports differ by target: Tang Nano 9K/20K uses 5-wire Dual-SPI (`asp_spi_frontend`); QMTECH Zynq-7020 uses AXI4-Lite (`asp_axi_lite_bridge`).
  * The Cubie A7Z ([SPEC-FLIGHT-13]) uses a Tang Primer 25K with `asp_spi_frontend` for motors and RC. Any other SBC may use a Pico 2 on the same link ([SPEC-FLIGHT-11]).
  * Both transports unpack into standard 64-byte TLPs over internal AXI-Stream into `asp_router`, driving `asp_wishbone_master` to access custom IP sockets (sys_regs, IMU DMA, DShot, PWM, UART, NeoPixel).
  * Small boards carry no PIO tile. On the RP2350, DShot and RC use `pio2` programs on the chip's own PIO. `inav` issues the same TLPs either way.
* **Why**: owner's decision, 2026-11-07, confirmed 2026-11-08. Measured in `abstractx-fpga` [SPEC-FAB-02]: the whole custom design is 3,202 logic cells on the 9K; a PIO tile alone is 11,436 at 8 pins (does not fit the 9K) and 13,071 at 16 pins on the 20K.
* **Verified by**: `flight-isolation`
* **Implementation Target**: `default.xml`
* **Not implemented yet**: `AbstractX/rtl` and `AbstractX/hw` still hold an all-PIO design, and AbstractX's rules and specs ([SPEC-ZYNQ-07], `AGENTS.md` section 11) still describe it (`TODO.md`). The PIO tile on Zynq is undecided.

### `[SPEC-FLIGHT-09]` Radxa Cubie A5E Heterogeneous Compute Architecture
* **Requirement**: The Radxa Cubie A5E (Allwinner A527/T527 octa-core Cortex-A55 + XuanTie E906 RISC-V co-processor) was the first SBC flight platform.
  * **Replaced (owner, 2026-12-21 and 2026-12-23)** by the Cubie A7Z, [SPEC-FLIGHT-13]: the A5E's T527 runs too hot. The text below describes the A5E and stays for its bench work.
  * **Under evaluation (2026-11-13)**: a Raspberry Pi Zero 2 W as the SBC. It has no co-processor: Linux on the Pi reads the IMU (SPI), I2C and serial and runs the flight code, and also encodes video to the SD card. The Pico 2 companion ([SPEC-FLIGHT-11]) does DShot, LEDs and RC decode. Precedent (owner): ArduPilot ran on a Pi Zero with the PXFmini.
  * **Compute Partitioning**:
    1. **PREEMPT_RT Linux Host (Cortex-A55)**:
       - Runs `inav_linux_sbc` on isolated CPU core 3 (`isolcpus=3 nohz_full=3 rcu_nocbs=3`, `SCHED_FIFO 99` + `mlockall`).
       - Executes high-level EKF3 sensor fusion, Mahony AHRS, cascading PID loops, and autonomous navigation.
       - Runs MSP Server (TCP port 5760) and Blackbox logging on non-realtime cores 0..2.
    2. **XuanTie E906 RISC-V Co-processor**:
       - Runs freestanding C++20 bare-metal I/O firmware (`inav_e906_app.elf`, RV32IMAFC, 0 B dynamic heap).
       - Direct hardware bus mastering: SPI1 (ICM-42688-P IMU at 1 kHz burst / 8 kHz rate), TWI1 (compass at 100 Hz), UART3 (u-blox NEO-M8N GPS at 115200 baud).
       - Inter-core communication: VirtIO RPMsg `/dev/rpmsg0` exchanging fixed 64-byte `Tlp64` datagrams with sub-microsecond latency.
    3. **Companion Pico 2 (RP2350)** ([SPEC-FLIGHT-11]; replaced the Gowin FPGA companion on 2026-11-13):
       - Connected to the Cubie A5E 40-pin header; the link is set by [SPEC-FLIGHT-11].
       - DShot, ESC serial passthrough, NeoPixel and 6-channel RC PWM decode on the RP2350's own PIO, using `pio2` programs.
  * **Build & Distribution Plan**:
    - Kernel: Linux 6.6-LTS PREEMPT_RT (`linux-cubie`, branch `cubie-linux-7.1`).
    - Userspace: Minimal Buildroot rootfs (`cubie-a5e/project-cubie-a5e`), compiling `inav_linux_sbc` via CMake out-of-tree (`BR2_EXTERNAL`).
    - E906 Firmware: Compiled with `riscv64-unknown-elf-gcc -march=rv32imafc -mabi=ilp32f`.
* **Why**: Eliminates Linux OS scheduling jitter from critical kHz I/O loops; achieves deterministic microsecond motor/sensor timing while providing Linux networking, Wi-Fi 6, USB telemetry, and high-compute navigation.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `inav/docs/ARCHITECTURE.md`, `AbstractX/docs/tier3_targets/bsp/E906_COPROCESSOR_ARCHITECTURE.md`

### `[SPEC-FLIGHT-10]` Interactive SITL Stick Flight Simulation
* **Changed (2026-12-26)**: this describes the rewritten flight code's simulator. The simulator of [SPEC-FLIGHT-15] replaces it for proving flight behaviour.
* **Requirement**: The SITL simulation platform (`inav_abstractx_sitl`) must close the loop with AbstractX Studio (`inav_plugin.py`), providing complete interactive flight control without physical hardware:
  * **Interactive Gimbals**: Dual stick transmitter gimbals in Studio with click-and-drag mouse control, spring-return to center for Roll, Pitch, and Yaw, and friction position hold for Throttle.
  * **RC Stick Streaming**: Transmits 16-channel RC pulse widths (1000..2000 µs) at 30–50 Hz via `MSP_SET_RAW_RC` (command 200) over TCP :5760 to the flight controller.
  * **Arming & Mode Control**: Dedicated ARM/DISARM switch (AUX1 / Channel 5) and Flight Mode switch (AUX2 / Channel 6: Angle, Acro, RTH).
  * **6-DOF Closed-Loop Response**: SITL physics and EKF3 respond in real time to throttle and stick demands, driving 3D vector model animation, EFIS Primary Flight Display (PFD) speed/altitude tapes, and simulated motor outputs.
* **Why**: Allows proving the entire flight stack end-to-end (sensor parsing, EKF3, PID control, QuadX mixer, physics simulation, telemetry, and ground control UI) without cutting silicon, wiring boards, or risking physical airframes.
* **Verified by**: `host-tests` (`SitlLinkPluginTest` in `inav`)
* **Implementation Target**: `inav/src/target/sitl/sitl_main.cpp`, `inav/tools/studio_plugin/inav_plugin.py`

### `[SPEC-FLIGHT-11]` A Pico 2 Is the I/O Companion Where There Is No FPGA
* **Changed (owner, 2026-12-23)**: the Cubie A7Z uses `abstractx-fpga` instead ([SPEC-FLIGHT-13]).
* **Requirement**: on the Radxa Cubie A5E ([SPEC-FLIGHT-09]), Cubie A7A and Raspberry Pi Zero 2 W, the motor and RC I/O companion is a Pico 2 or Pico 2 W (RP2350). Wi-Fi is not used.
  * It does four jobs, on the RP2350's own PIO from `pio2` programs, as on the Pico flight target ([SPEC-FLIGHT-08]):
    1. DShot motor outputs.
    2. ESC serial passthrough on the same motor pins, for ESC configuration and firmware update; only while disarmed.
    3. NeoPixel status LEDs.
    4. Six channels of RC receiver PWM decode.
  * The link is the 5-wire Dual-SPI link with the `INT_REQ` doorbell (SCLK, CS_N, IO0, IO1, INT_REQ), with the RP2350 as SPI target on PIO. From a Pi Zero 2 W it is plain SPI (MOSI, MISO, one bit per clock) with the same wires, exchange and `INT_REQ` (owner, 2026-11-13).
  * The SBC sends the same 64-byte TLPs it would send an FPGA, so `inav` code above the transport does not change.
  * The companion firmware is its own project, `abstractx-pico2-offload`, built on AbstractX's RP2350 target (`AbstractX/targets/pico2w_rp2350`) and `pio2` programs. Working Pico code in `rt-fc-offloader` (ESC passthrough, 4-way, MSP) moves there; it is not copied ([SPEC-FLIGHT-05]).
  * Link behaviour agreed 2026-11-13, to move to the link's owner once one is named:
    1. A combined exchange: command byte, 64-byte request TLP (host drives), 2 dummy bytes clocked one bit at a time with IO0 and IO1 released, then a 64-byte reply TLP (companion drives).
    2. The reply is staged by DMA before CS falls: the answer to an earlier request, or the latest snapshot (RC PWM values, status). No CPU work happens inside a transaction.
    3. During the command byte the companion drives a status byte on IO1: replies queued and flags (serial data, reply ready, fault).
    4. `INT_REQ` is a level, high while anything is queued. It is not raised for each PWM edge; the flight loop reads PWM from every reply.
    5. TLP channels separate registers, serial and events; tags match replies to requests.
    6. ESC serial is buffered both ways; the status reports bytes waiting and free space.
    7. The companion stops the motors (DShot 0) and refuses passthrough when no exchange with a good CRC arrives within a timeout.
  * A Tang board running `abstractx-fpga` is the other companion behind the same link and TLPs.
* **Why**: owner's decision, 2026-11-13: faster to start and cheaper. The RP2350 runs `pio2` programs natively, so there is no synthesis step, and the board is already on the bench (a Pico 2 W, the same one used for IMU testing).
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml` (once `abstractx-pico2-offload` exists)
* **Not implemented yet**: `abstractx-pico2-offload` has its specification but no link code. The link has no owner (AbstractX's `TLP_BUS_SPECIFICATION.md` is the likely one). `abstractx-fpga`'s `asp_spi_frontend` has no exchange command, no dummy bytes and no IO1 status. The link watchdog timeout is not chosen. `inav/docs/ARCHITECTURE.md` still describes a Gowin companion. Nothing has run on hardware.

### `[SPEC-FLIGHT-12]` Every Project Follows AbstractX's SpecTrace
* **Requirement**: these projects follow AbstractX's SpecTrace, run from the `AbstractX/` checkout with `--root <project>`:
  `flight`, `AbstractX`, `pio2`, `abstractx-fpga` and `abstractx-pico2-offload`, and any new project unless the owner exempts it.
  That means requirements in `*SPECIFICATION.md` with `Verified by` lines naming real skills, `@impl` and `@verifies` tags, and an `engineering_log.md` with AbstractX's categories.
  A new project starts this way on its first commit.
  Exempt: `inav` and `cubie-a5e` (owner's decisions, 2026-11-13) and the upstream checkouts `buildroot` and `linux-cubie`.
* **Why**: owner's decision, 2026-11-13. One process across the repos, so evidence and lessons are found in the same place in each.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `CMakeLists.txt`
* **Not implemented yet**: no workspace target runs the SpecTrace checks with `--root` for each project. Measured 2026-11-13 at the pinned commits with AbstractX `12e7800`:
  * `pio2`: drift in 23 requirements, 2 unbacked `@verifies`, 0 BROKEN.
  * `abstractx-fpga`: drift in 1 requirement, 3 unbacked `@verifies`, 2 BROKEN (`[SPEC-TN20K-01]`, `[SPEC-TN20K-02]` name `fpga-build`, which it has no skill for).

### `[SPEC-FLIGHT-13]` The Cubie A7Z Is the Current Flight Target, with abstractx-fpga
* **Requirement**: work goes to the Radxa Cubie A7Z v2 (Allwinner A733) first:
  | Part | Job |
  | :--- | :--- |
  | Linux, Cortex-A76 and A55 | Flight code: real INAV ([SPEC-FLIGHT-15]) |
  | XuanTie E902 | IMU, GPS, compass and the FPGA link: AbstractX's `allwinner_e902` target with inav's chip drivers. No flight math: it has no floating point unit |
  | Tang Primer 25K with `abstractx-fpga` | DShot motor outputs and RC input, over SPI2 (5-wire Dual-SPI with `INT_REQ`) |
* **Requirement (motors stop by themselves)**: the FPGA sends DShot 0 when no valid motor command arrives within a timeout, whatever Linux or the E902 does. No ESC is connected before a test shows this.
* **Requirement (later targets)**: ESP32, Pico (RP2350) and QMTECH Zynq-7020 stay targets. Flight code sees TLPs only, so moving to one of them changes the target and the transport, not `inav`'s flight code.
* **Why**: owner's decisions, 2026-12-21 (A7Z replaces the A5E, which runs too hot) and 2026-12-23 (`abstractx-fpga` is its motor and RC path; ESP32, Pico and QMTECH are the goal after it).
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **State (2026-12-26)**: `abstractx-fpga` builds a Primer 25K bitstream (`hw/primer25k`) and has the motor timeout, 20 ms (`[SPEC-FAB-11]` there, owner to confirm). The Primer 25K has not been loaded. A Tang Nano 20K is connected to the A7Z instead: the E902 link runs at 10 MHz with `INT_REQ` on header pin 37, and system registers and the LED strip work. The motor timeout and RC are tested in simulation only; no ESC or receiver is connected.
* **Not implemented yet**: use of the FPGA in inav's E902 program (RC, motors), so inav's Linux program has no motor output. inav runs on the A7Z's Linux and E902 with real sensors, arming and failsafe, on the bench only.

### `[SPEC-FLIGHT-14]` The FPGA Simulation Is Part of the Tested Set
* **Requirement**: `ctest --preset fpga` runs `abstractx-fpga`'s own tests from this workspace: the whole design under Verilator over SPI and AXI, and every registered cocotb block test, one ctest entry each. It must pass before the `abstractx-fpga` pin moves, and before a pin of a project that changes the FPGA link moves.
  Without OSS CAD Suite or `uv` the tests are listed as disabled, never as passed.
* **Why**: `abstractx-fpga` was pinned but no command here ran its tests, so a pin said nothing about it (2026-12-23).
* **Verified by**: `cocotb-regression`
* **Implementation Target**: `CMakeLists.txt`, `CMakePresets.json`
* **Not implemented yet**: AbstractX's test of its E902 link code against this RTL (`sim_test_e902_fpga_cosim`) runs in AbstractX's own build, not from this workspace's presets.

### `[SPEC-FLIGHT-15]` INAV's Core Code Flies; AbstractX Runs It
* **Requirement**: the flight code starts as upstream INAV's own C source, built from one pinned commit. Parts of it move to modern C++ only under [SPEC-FLIGHT-18].
  1. **Pinned**: INAV `940b9281bbefb06b85d442ac5b456c81ae8672c9` (9.1.1). Moving the pin is a change of its own and reruns every flight test.
  2. **Unmodified, or patched in the open**: every difference from the pin is a file in one patch list. A patch does one thing and states its reason, its test and how to turn it off. The build fails when the INAV files differ from the pin plus that list.
  3. **AbstractX replaces the looping**: INAV's scheduler, its polling and its waits. Each INAV task becomes a coroutine that waits for its data or its time and then calls INAV's own task function.
     * On the Cubie A7Z all of this, INAV and the coroutines that run it, is one Linux program. The E902 is an I/O processor only: it reads sensors and RC, passes motor commands to the FPGA, and makes no flight decision.
     * The seam is `scheduler/scheduler.h`: INAV's `scheduler.c` is left out of the build, and AbstractX code provides the same functions. `cfTasks[]` in `fc/fc_tasks.c` stays INAV's.
     * An IMU packet starts the gyro task and then the control task, always in that order. The other sensor tasks run when their packet arrives **or** when their time is up, because INAV finds a lost sensor by running its task without new data:
       | INAV task | Runs on a packet | Runs without one |
       | :--- | :--- | :--- |
       | Compass | yes | after 200 ms, so the failed read reaches INAV |
       | GPS | yes | every 20 ms |
       | RC | yes | every 10 ms (INAV's own limit for no signal is 200 ms) |
       | All other tasks | - | at the period in `cfTasks[]` |
     * Sensors and RC come in and motor commands go out as 64-byte TLPs.
     * No filter, estimator, PID, mixer, navigation, failsafe or arming decision is made outside INAV or a part accepted under [SPEC-FLIGHT-18]. The two exceptions are safety stops, and [SPEC-FLIGHT-17] lists them.
     * Waits INAV makes inside its functions stay (`delay()` at start-up, in the CLI and in `stopMotors()`). Each one that can run while armed is listed and removed by a patch.
     * Every INAV file left out of the build is named in the patch list, with what provides its functions.
  4. **"Same as INAV" needs INAV**: a document or test may claim that only with a test that compiles or runs the pinned INAV source. Formulas typed by hand are not evidence.
  5. **INAV's linker section stays**: INAV finds its settings and their defaults through the section `.pg_registry`. Every link includes it, from INAV's `target/link/sitl.ld` on Linux; a bare-metal target needs the same block in its own linker script. A test checks that the table is not empty and that a changed setting survives a restart.
  6. **One set of settings**: INAV's own, stored by INAV and changed with INAV Configurator or its CLI. The aircraft's defaults go through INAV's `targetConfiguration()`.
* **Requirement (the Linux build is a simulator build)**: INAV's only Linux target is SITL, which turns off things an aircraft needs. Each one below is restored by a patch, or accepted in writing by the owner, before motors are connected on the A7Z:
  * the dynamic notch filters are compiled out (`target/common_post.h`);
  * the compass always counts as calibrated, so INAV does not refuse to arm without a calibration (`sensors/compass.c`);
  * `writeMotors()` sends nothing (`flight/mixer.c`); the adapter reads `motor[]` instead;
  * the main loop sleeps with `usleep()` (`scheduler/scheduler.c`); the AbstractX scheduler replaces it, and its timing on the A7Z has to be measured.

  The list is complete only when every `SITL_BUILD` in the pinned source has been read.
* **Requirement (the rewritten flight code)**: `inav/src/flight` stays as it is, for comparison. It gets no new features and no motors. Its code may be the starting point for a part under [SPEC-FLIGHT-18], where it has to pass the same comparison. It is removed when the owner says so, after real INAV has run on the A7Z.
* **Why**: owner's decision, 2026-12-26. `inav` was a C++ rewrite that compiled no INAV source. Its documents said "100 % bit-exact", but its tests compared it with formulas typed by hand, so each review found new differences: 7 sign faults that all 15 tests passed, then about 55 further findings. The original INAV builds and runs unmodified on Linux, x86-64 and AArch64 (AArch64 built, not run).
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **Done (2026-12-27)**: `inav-real` builds INAV at the pin, runs it with AbstractX's scheduler and fails its tests when INAV's files change; no patch was needed. Dynamic notches run on Linux in C++. A saved setting survives a restart (tested).
* **Not implemented yet**: the compass calibration check on Linux, timing on the A7Z, and the reading of every `SITL_BUILD`. The INAV functions named above (`delay`, `stopMotors`, `targetConfiguration`, `usleep`, `writeMotors`) are in INAV's source, not in this repo. The three times in the task table are proposals.

### `[SPEC-FLIGHT-16]` Betaflight Features Come In One at a Time
* **Requirement**: INAV is the base. A Betaflight feature is added as a patch under [SPEC-FLIGHT-15], in this order:
  1. Check the pinned INAV first. If it already has the feature, set it up; do not port it.
  2. Take the code from one pinned Betaflight commit and name its files in the patch.
  3. Give it a setting whose default is off. With it off, the simulator's motor output is identical to INAV without the patch.
  4. Show the gain: the same simulated flight before and after. The simulator cannot show vibration or propwash, so filter features also need a logged flight.
  5. One feature per patch. No feature goes on the aircraft before it has flown on plain INAV.
* **Where INAV 9.1.1 stands**: compared with the code of Betaflight 2026.12.2 (`f2dcc029b93038e3bb7db1f6add578cea8463cbb`) on 2026-12-26. Details and numbers: `inav-real/docs/BETAFLIGHT_VS_INAV.md`.

  | Betaflight feature | In INAV 9.1.1 |
  | :--- | :--- |
  | Dynamic notch | Yes, on by default, but compiled out of the Linux build ([SPEC-FLIGHT-15]) |
  | RPM filter | Yes, off by default; it takes motor speed from ESC telemetry on a serial port |
  | Bidirectional DShot (motor speed on the motor wire) | No setting found. Our FPGA already receives it, tested in simulation only |
  | Feedforward | Yes, as "control derivative" (`mc_cd_*`); a simpler form |
  | Anti-gravity | Yes (`antigravity_gain`), off by default |
  | D-min / D-max | Yes, as D-boost (`d_boost_*`) |
  | I-term relax, throttle PID attenuation, turtle mode, RC smoothing | Yes |
  | Tuning sliders | Similar: EZ-Tune (`ez_*`) |
  | Battery sag compensation | Similar: feature `THR_VBAT_COMP`, on the throttle |
  | Thrust linearization, dynamic idle, throttle boost, launch control, crash recovery | No setting found: candidates |
* **Why**: owner's decision, 2026-12-26: keep merging Betaflight's better features. Mixing them into a rewrite made it impossible to tell a feature from a fault.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **Done, and different from item 3 to 5**: Betaflight's vibration notches are on by default, because INAV's Linux build has none at all and they beat INAV's in all 9 test signals. They have no setting and no logged flight yet. `INAV_NOTCH=off` flies without. **Owner to accept, or to have them off for the first flight.**
* **Not implemented yet**: the other features. Proposed order, not yet approved: motor speed into the RPM filter, then the lighter gyro low-pass it allows, thrust linearization, feedforward. The owner wants Betaflight's better IMU handling and control calculations first (2026-12-26). That means gyro filtering with motor speed (RPM filter), feedforward and thrust linearization, each compared with INAV's own version before it is taken.

### `[SPEC-FLIGHT-17]` What Crosses Between AbstractX and INAV
* **Requirement**: the adapter between AbstractX and INAV does exactly what this table says. Body axes are INAV's: x forward, y left, z up. Positive roll is right side down, positive pitch is nose down, positive gyro z turns left, and heading counts clockwise from north.

  | Data | Units and direction handed over | Rate | When it stops |
  | :--- | :--- | :--- | :--- |
  | IMU | deg/s and g in the body axes; level at rest reads +1 g on z | 4 kHz on the A7Z | After 20 ms no motor command is sent; after 200 ms INAV is told to disarm. INAV has no such check on Linux |
  | Compass | field in the body axes; facing north, x is positive | 10 Hz | The driver reports a failed read, so INAV marks the compass unhealthy |
  | GPS | 1e-7 deg, cm, cm/s north/east/down, with the receiver's own accuracy, HDOP and fix type | 8 Hz | No new solution, so INAV's own 1 s timeout applies |
  | RC | us per channel, passed on unchanged; INAV's `rx_min_usec` and `rx_max_usec` judge them. A frame the FPGA marks as bad is not passed on | 50 Hz | No new frame, so INAV's own failsafe decides |
  | Battery | the two analog signals of the Matek FCHUB-12S V2 (owner, 2026-12-27); INAV's own scales turn them into V and A | 20 Hz (proposal) | After 0.5 s INAV gets 0 and says "no battery"; the flight goes on |
  | Motors | INAV's `motor[]` as DShot throttle: 0 for stop, 48 to 2047 for running. Motor 1 rear right, 2 front right, 3 rear left, 4 front left; 1 and 4 turn clockwise seen from above | each control step | The FPGA stops the motors by itself after 20 ms ([SPEC-FLIGHT-13]) |

* **Requirement (packet layouts)**: 64-byte TLPs of type `0x10` (stream), told apart by their tag. Offsets are bytes in the payload.

  | Tag | Data | Layout |
  | :--- | :--- | :--- |
  | 1 | IMU, as the ICM-42688-P sends it | big-endian int16: 0 temperature (132.48 per deg C, 0 = 25 deg C), 2/4/6 accelerometer x/y/z (2048 per g), 8/10/12 gyro x/y/z (16.4 per deg/s) |
  | 2 | GPS | little-endian: 4 latitude and 8 longitude (int32, 1e-7 deg), 12 height (int32, mm), 0 the mark `GPS2`, 16 speed north and 20 speed east (int32, mm/s), 24 satellites, 25 fix (2 = 2D, 3 = 3D), 26 HDOP (uint16, 0.01), 28 speed down (int32, mm/s), 32 horizontal and 34 vertical accuracy (uint16, cm, 0 = not reported) |
  | 3 | Compass (HMC5883L) | big-endian int16: 0/2/4 field x/y/z in sensor counts |
  | 6 | RC | little-endian uint16: 0 to 11, six channels in us |
  | 8 (proposal) | Battery, as the converter measures it | little-endian uint16, mV at the converter's inputs: 0 voltage signal (1/21 of the battery), 2 current signal (7.5 mV per ampere) |
  | 7 | Motors, Linux to E902 | little-endian uint16: 0 to 7, DShot throttle of motors 1 to 4. 8: bit 0 set while INAV is armed. 12: INAV's number of the command (uint32, from 1, one more for each; 0: not numbered), so that the E902 counts a missing one. Tag 9, from the E902, no payload: it holds the motors stopped; INAV disarms. The time stamp is the one of the IMU sample behind it, in the E902's clock ([SPEC-IR-34] in `inav-real`) |
  | 10 (proposal) | Counts, E902 to Linux, three pages once a second | little-endian uint32: 0 the page's name (`CNT1` packets sent to Linux by kind: IMU, GPS, compass, RC, battery, tag 9; `CNT2` motor commands: taken, last number, missing numbers, numbers begun again, other packets, refused, worst time; `CNT3` the link to the FPGA: sent, not sent, queue full, SPI errors, refused by the FPGA, received, wrong checksums, no status, rounds without all answers), then the counts since the E902's start. INAV compares them with its own count ([SPEC-IR-39] in `inav-real`) |

  * **No barometer** (owner, 2026-12-26): the aircraft has none and `baro_hardware` is `NONE`. INAV takes height from GPS and the accelerometer.
    * Without GPS there is no height: no altitude hold, position hold or return home.
    * If RC and GPS are both lost, INAV lands with the fixed `failsafe_throttle`. Its default, 1000, stops the motors in the air. It is set just below hover throttle, from a logged hover, before any flight that relies on failsafe.
  * **IMU** (owner, 2026-12-26): ICM-42688-P.
  * The sensor's mounting is corrected by INAV's own alignment settings, not in the packet or the adapter.
* **Requirement (E902 to Linux link)**: the packets go through the shared memory buffer (AbstractX `[SPEC-SHM-01]`), not RPMsg (owner, 2026-12-26). Measured on the A7Z with 7 cores busy: at most 0.25 ms late, against 3.1 ms over RPMsg. If the shared memory device is missing, the program stops with an error; it does not change to RPMsg by itself.
* **Requirement (all packets)**:
  * A packet with an unknown tag is counted and dropped, never read as another sensor.
  * A repeated or stale packet does not count as new data. INAV's simulated drivers always report success, so the adapter supplies its own.
  * The two motor stops in the IMU row are the only flight decisions outside INAV.
  * The simulator and the board use the same packets and the same adapter code; only the transport differs.
* **Why**: most of the sign, unit and stale-data faults found in review sat at this border, and no document said what the right answer was.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **Done (2026-12-27)**: the adapter, in the simulator, with flights for loss of each sensor, repeated and frozen IMU data, and impossible RC values.
* **Not implemented yet**: the packets on the A7Z. Each row needs a test for direction, scale and data loss that runs the real INAV. **Still open, so the spec is not exact there**: how the IMU and compass are mounted on the airframe. The E902's program for motors and RC exists and was tested against the FPGA design in simulation, not on a board. The RC rate is a proposal.

### `[SPEC-FLIGHT-18]` INAV Moves to Modern C++ One Part at a Time
* **Goal** (owner, 2026-12-26): bring coroutines and multiprocessor systems to INAV and Betaflight, which were built around one loop on one processor.
* **Requirement**: the direction is modern C++ flight code that is easier to read and maintain. INAV is replaced part by part, never all at once:
  1. **Whole part, same functions**: a part is one INAV file or a few that belong together. The C++ version provides the same functions, so the rest of INAV does not notice. INAV's own files are not edited; the replaced file is left out of the build and named in the patch list.
  2. **Compared with the original, by running it**: the pinned C part and the C++ part get the same recorded input, sample by sample, including limits, resets and bad values. The allowed difference is written down before the comparison. The simulated flights then run with each version.
  3. **First the same, then better**: the first C++ version does what INAV does. An improvement, such as one from Betaflight ([SPEC-FLIGHT-16]), is a separate change with its own before and after.
  4. **The C part stays selectable** by one option, until the C++ part has flown on the aircraft and the owner accepts it.
  5. **One part at a time**: the next part starts when the last one passes 2 on the PC and on the A7Z's processor.
* **Requirement (how the C++ is written)**: no `#ifdef` for a feature, a sensor or a board. CMake chooses the class for the board; `concepts` check that it has the right functions; `constexpr` settings with `if constexpr` choose options. Units and packets have their own types. `#ifdef` remains only for headers shared with C.
* **Requirement (slow functions)**: AbstractX's profiler decides what is too slow. A part that delays IMU packets on the A7Z moves up in the order and becomes a coroutine that gives way to them, with the profiler's numbers before and after.
* **Proposed order**: gyro filters, then rate control and mixer, attitude, position estimate, navigation. Failsafe and arming come last.
* **Why**: owner's decision, 2026-12-26: the earlier C++ version had the right direction. It went wrong because everything was rewritten at once and never compared with a running INAV. INAV's flight code can now run beside each new part.
* **Cost**: a replaced part no longer gets INAV's fixes by itself. When the pin moves, INAV's changes to that part are read and carried over by hand.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **Done (2026-12-27)**: the scheduler and the gyro filters. The filters are compared with the original C files of INAV and Betaflight by unit tests (Catch2), in flight, and on a recorded flight. The vibration notches use Betaflight's method because it was better in the comparison.
* **Not implemented yet**: the check on the A7Z's processor (item 5), so the next part waits for it. Units have no types of their own yet. The order is not approved.

### `[SPEC-FLIGHT-19]` Every Part Taken From INAV or Betaflight Says Where, Why and How
* **Requirement**: a function or chip driver taken from INAV or Betaflight carries a mark, `@from`: the project, the file, the function, the requirement it serves, why it was taken, and whether it was compared with the original. This covers flight code and sensors. An INAV file that is replaced has a mark for each of its functions.
* **Requirement**: before a pin moves, the changes the new version makes in the marked functions are listed, and each gets a decision.
* **Why**: owner's decision, 2026-12-26: each merge should be better than the last. The earlier C++ version named the INAV file at the top of most headers, but not the version, the function or the reason, so nobody could tell what a new INAV release changed for us.
* **Verified by**: `upstream-merge`
* **Implementation Target**: `.agents/skills/upstream-merge/SKILL.md`
* **Not implemented yet**: only the scheduler, the adapter and the three sensor drivers used on the A7Z (IMU, compass, GPS) are marked. The GPS driver is not compared with INAV's. Betaflight's vibration notches are marked too.

### `[SPEC-FLIGHT-21]` Hardware Issues Are Written Down With Their Evidence
* **Requirement**: each board we use or have refused has one list of known issues. Each line says how it is known: measured on our board, read in a named source, inferred, or open. A plan does not rest on a line that is inferred or open without saying so.
* **Why**: owner, 2026-12-26: no hand waving. Pico facts were spread over three projects, and general knowledge was mixed with measurements.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `docs/PICO_ISSUES.md`
* **Not implemented yet**: only the Pico has its list. The Cubie A7Z and ESP32-P4 facts are still spread over the projects.

### `[SPEC-FLIGHT-20]` Logging and Saving Never Hold Up the Flight Code
* **Requirement**: the flight thread never writes to a file, a flash chip or a network. It puts a finished block of the log (blackbox, trace) or the settings into a fixed queue and goes on. This takes the same short time whether the storage is fast, slow or gone.
  * **Linux**: a separate thread on another core than the flight thread takes the blocks and writes them. Only that thread opens, writes, flushes and closes files.
  * **Pico 2**: a coroutine posts the block to an external flash chip or SD card over SPI with DMA, and continues when the transfer or the erase is done. Other coroutines run meanwhile.
  * **Pico board** (owner, 2026-12-26): Pimoroni Pico Plus 2 W. It has one 16 MB flash chip, and the program runs from it. That flash is not written while armed. Which storage takes the log in flight (a second chip on its own SPI bus is recommended) is the owner's decision; the facts and choices are in `docs/PICO_ISSUES.md`.
* **Requirement (full queue)**: a new block is dropped and counted. The flight thread never waits for room. The count is in the log and in the profiler, so a gap is seen.
* **Requirement (power loss)**: blocks are flushed at least once a second and each can be read alone, so a crash loses about a second.
* **Requirement (check)**: a test makes the storage stop for one second. IMU to motor command times stay as they were, and the lost blocks are counted.
* **Why**: owner's decision, 2026-12-26. A file write on Linux can take milliseconds; the IMU packets are 0.25 ms apart.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `default.xml`
* **Not implemented yet**: all of it. AbstractX's trace file sink writes and flushes on the thread that runs the coroutines, so on Linux that is the flight thread. INAV's blackbox and settings files in the new program are not checked. The old `blackbox_logger.hpp` in `inav` has a writer thread and may be the starting point. The Pico part has not run on a board.

### `[SPEC-FLIGHT-22]` Better Than INAV, Betaflight and ArduPilot, Shown by Measuring
* **Requirement**: the goal is a flight program better than INAV, Betaflight and ArduPilot. Where we stand, without flattery: [ASSESSMENT.md](ASSESSMENT.md), updated at each gate. "Better" may be written only next to a measurement of both sides, made the same way:

  | Better at | Measured by | INAV | Betaflight | ArduPilot |
  | :--- | :--- | :--- | :--- | :--- |
  | Removing vibration without delay | error of the filtered gyro against the true turn, same signals | 9 of 9 made-up signals better | same method as ours | not compared |
  | Reaction time | IMU to motor command, typical and worst, under full load | not measured | not measured | not measured |
  | Holding position and returning home | same flights, same wind, same failures | same flights, same results: it is INAV's code | has a newer one; not compared | not compared |
  | Surviving faults | the same list of injected faults | 6 faults found and handled (`inav-real/docs/INAV_ISSUES.md`) | not run | not run |
  | Easy to change | lines and files touched to add the same feature | not measured | not measured | not measured |

* **Requirement**: a feature is compared with all three before ours is chosen, once ArduPilot's source is pinned like the other two. Only its ideas and behaviour are compared until its licence (GPL-3) and its fit are checked for a part.
* **Requirement (giving back)**: a part that is better is kept so that it can go back to INAV: a fault fix as a small change to INAV's own C, with its test, that needs nothing from AbstractX. Nothing is sent without the owner.
* **Why**: owner's goals, 2026-12-27. The old code called itself better and complete without a measurement ([LESSONS.md](LESSONS.md)).
* **Verified by**: `spec-change-review`
* **Implementation Target**: `docs/FLIGHT_READY.md`
* **Not implemented yet**: ArduPilot's source was read (Copter 4.7.3, `d9c5097c3d8333435712ffed86bca8ce00c4bb46`), but it is not in `default.xml` and was not run.

### `[SPEC-FLIGHT-23]` One Checklist Says What Works and Whether It May Fly
* **Requirement**: `docs/FLIGHT_READY.md` lists everything that must be true before the first flight, with its proof. `tools/check_status.py` decides each row; nobody types "done". A test counts only for the source it ran with (AbstractX and files not yet in git included), a board measurement only while the measured code is unchanged.
* **Requirement**: each row also needs a second look by someone who did not write it and was given no conclusions. Only the entry `holds` passes; `limits` and `rejected` keep the gate closed. No motors before gate 2 is passed, no props before gate 3.
* **Requirement**: other documents do not say "complete", "100 %" or "flight-ready". They point to the checklist.
* **Why**: owner, 2026-12-27: an independent list, and a way to see what works and what does not.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `tools/check_status.py`

### `[SPEC-FLIGHT-24]` No Login Details in the Repositories
* **Requirement**: no passwords, Wi-Fi names or Wi-Fi passwords in any repository. Tools read them from the environment. `tools/check_status.py` fails when it finds a password written out; it can not recognize a Wi-Fi name.
* **Why**: owner, 2026-12-27. The repositories are public and one held the test board's password.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `tools/check_status.py`

### `[SPEC-FLIGHT-25]` A Guided Checkout, on the Desk and on the Board
* **Requirement**: a step-by-step checkout leads through the rows of `docs/FLIGHT_READY.md`. For each step it says what to do, watches the flight program, and decides by itself: passed, or what was wrong. A person is asked only for what no sensor sees.
* **Requirement**: the same steps run against (1) the simulator on a PC, (2) the flight program on the Cubie A7Z fed with simulated sensors, (3) the A7Z with its real sensors. Each result says which of the three it was; a simulated one never counts as proof for the board.
* **Requirement**: it injects faults on purpose (lost RC, GPS, compass and IMU, held-up Linux) and checks the reaction.
* **Requirement**: it shows for each link (IMU to E902, E902 to INAV and back, E902 to FPGA and back) the packets sent, received and lost, and each leg's typical and worst time against its limit (rows L1 to L7).
* **Requirement**: with simulated sensors no motor command leaves the program. The build with the simulator never gets motors (`inav-real` [SPEC-IR-14]).
* **Requirement**: times and packet counts come from AbstractX's profiler stream, switched on in the flight program (`INAV_TRACE=udp:<ip:port>`, `inav-real` [SPEC-IR-05]), so the Python steps and the Studio plugin read the same data. There is one Python script for each system: IMU, compass, GPS, RC, each link, motors, logging. Each also runs alone.
* **Requirement**: the stream is on during the checkout and in flight alike, or its cost is measured with it on and off.
* **Requirement**: AbstractX Studio is the one program for the user: set-up, checkout, live view, recordings, ESC settings. INAV Configurator keeps working beside it, for what the plugin does not have yet.
* **Requirement**: it knows how this aircraft should be set up, compares each setting with that and says what is wrong and why.
* **Requirement**: the steps are plain Python without a screen, so they also run as tests; an AbstractX Studio plugin shows them. AbstractX itself gets no flight content.
* **Requirement**: each run is saved with date, commit and measured values, ready to be a proof in the checklist.
* **Why**: owner, 2026-12-27: this is the most important part, and better than INAV's and Betaflight's configurators, which show values and leave the judgement to the user.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `docs/FLIGHT_READY.md`
* **Done**: the first five steps, against the simulator on the PC only (`inav-real` [SPEC-IR-19]). Since 2026-12-31, also simulator only: packets counted at both ends of every link, a step for each link and for the times measured today (rows L2 to L6), and a flight that loses and damages packets on purpose on every link, with a step that compares the counts with what was put in (L7) (`inav-real` [SPEC-IR-39]). Each step also runs alone (`run_checkout.py --step`).
* **Not implemented yet**: the board with simulated and with real sensors, the faults lost RC, GPS, compass, IMU and held-up Linux as checkout steps (they are simulated flights today), the settings check, limits for the times (a proposal is shown, the owner decides), the legs nothing measures yet (IMU chip to E902, E902 to INAV, INAV to E902, E902 to FPGA), the IMU chip's own loss count in the stream (L1), packet counts in the FPGA itself (it reports errors only), a script of its own for IMU, compass, GPS, RC, motors and logging.

### `[SPEC-FLIGHT-26]` One Recording, Also as an INAV Blackbox File
* **Requirement**: a flight or checkout is saved as one recording: INAV's blackbox data and AbstractX's times and packet counts, on the same clock.
* **Requirement**: a script takes the blackbox file out of it, and INAV's Blackbox Explorer opens that file. The bytes come from INAV's own blackbox code (`blackboxWrite()`), passed on unchanged; no script builds the format itself.
* **Requirement**: what the blackbox format has no field for (times of each leg, lost packets) stays in the recording, for Studio and the Python scripts.
* **Requirement**: the flight thread only hands the bytes over; saving is [SPEC-FLIGHT-20]. Blackbox bytes that had to be dropped are counted, and the script reports them.
* **Why**: owner, 2026-12-27. INAV Configurator does not show this information, and its users know the Blackbox Explorer. The old `inav/tools/ctf_to_blackbox.py` writes text lines where the format has binary frames, so its files are not blackbox files.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `docs/FLIGHT_READY.md`
* **Done**: the blackbox bytes in the recording, and the script (`inav-real` [SPEC-IR-23]). The file taken out is byte for byte the one INAV writes itself in the same simulated flight; INAV's `blackbox_decode` 9.0.0 reads it.
* **Not implemented yet**: opened in Blackbox Explorer by a person (row F3); a recording from the aircraft.

### `[SPEC-FLIGHT-27]` Open a Recording and Find the Problem
* **Requirement**: Studio opens a saved recording ([SPEC-FLIGHT-26]) and shows it like live data, with stop, step and going back.
* **Requirement**: a Python script reads the same file and lists the problems by time: control steps that came late, tasks that ran too long, lost and old packets, trace records lost, faults INAV reported. Each entry names the limit it broke. No problem found is said too, with what was looked at.
* **Requirement (AI help, optional)**: the skill `recording-review` lets an AI session explain a saved recording. There is no AI inside Studio (owner, 2026-12-27). An AI may explain the script's findings and suggest what to look at next. It gets the list of findings and short pieces of data, names the data it relies on, and never decides a checklist row, changes a setting or takes part in flight. Everything works without it. A recording holds GPS positions, so nothing leaves the PC before the user agrees.
* **Why**: owner, 2026-12-27. Today Studio shows live data only, and `inav-real/tools/read_trace.py` prints times without judging them.
* **Verified by**: `spec-change-review`, `recording-review`
* **Implementation Target**: `docs/FLIGHT_READY.md`
* **Done**: the skill, for the times of INAV's tasks. The script (`inav-real` [SPEC-IR-20]): late control steps, long tasks, gaps, lost trace records, missing IMU packets, refused packets; tested with flights that have an injected fault.
* **Not implemented yet**: lost compass, GPS, RC and motor packets and faults INAV reported (not in the recording); Studio.

### `[SPEC-FLIGHT-28]` ESC Settings and Firmware in Studio
* **Requirement**: the ESC configurator (`python-imgui-esc-configurator`) is a Studio plugin: its worker code stays, its screens are drawn inside Studio. It stays in its own repository
  (`studio_plugin/esc_plugin.py` there); `tools/studio.py --esc <folder>` loads it.
* **Requirement**: only while disarmed and with the props off; the flight program refuses to arm while it runs. The tab has no control that makes a motor turn.
* **Requirement**: nothing is assumed about the ESCs. The first real ones are the owner's old ESCs (BLHeli bootloader, they worked with the Python client, kind not known);
  the aircraft's are the four chips of its one ESC board (`assembly/`). Before anything is written or flashed the tab shows
  what each ESC itself reports: kind of bootloader, chip signature, layout name, firmware name and version. A copy of everything read is kept on disk. A wire nobody answers on,
  and an ESC the link can not speak to (SimonK), are shown as that with the reason, never as an empty screen.
* **Requirement**: an ESC whose chip is not in the table is read and shown, and not written. A firmware image is refused, in words, when its layout or chip differs from what the
  ESC reported, when it does not say what it is for, or when it reaches the bootloader. Before a flash the pages it erases are copied to disk; after it everything is read back.
* **Requirement**: a 32-bit ESC (BLHeli_32, AM32) is shown with what it answered and the words "not supported yet"; its settings are not read and nothing is written to it.
  That is what works today, not a rule for which ESC is bought (owner, 2026-12-31: "do not restrict the esc choices based on fpga, we can always change it").
* **Requirement (desk)**: `tools/studio.py --esc <folder> --esc-sim` shows all of this with nothing connected, against the simulated FPGA and model ESCs of `abstractx-fpga` ([SPEC-FAB-20] there).
  `tools/test_esc_studio.py` drives the plugin's worker and its screen in Studio against them.
* **Why**: owner, 2026-12-27. It uses the same GUI library as Studio (imgui-bundle) and separates worker and screens already.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `tools/studio.py`, `tools/test_esc_studio.py`, `docs/FLIGHT_READY.md`
* **Status**: in simulation only, since 2026-12-31: read, change a setting, flash and the refusals pass through the real FPGA design in Verilator to model ESCs. The models'
  answers follow INAV's source; no ESC was read to make them. It runs with the E902's link program instead of the flight program, so INAV needs no passthrough and can not arm
  meanwhile. **Never tried**: a real ESC, the A7Z in between (`tools/studio.py --esc-board`), a complete Bluejay image (the test flashes 624 bytes; a whole image takes minutes in
  simulation). The plugin's branch in the ESC repository is not pushed, and that repository names no licence; both are the owner's to decide.

### `[SPEC-FLIGHT-29]` One Folder for Building the Aircraft
* **Requirement**: `assembly/` holds the parts list, the wiring from the battery to the motors, and the plan of our own board. One list of parts, no copy elsewhere.
* **Requirement**: each part says whether it is there, to buy or to decide. A value says where it comes from; a seller's value is marked and is not a measurement.
* **Requirement**: the wiring page says which wires were tried and which never. Pins stay with the project that owns them, and are linked.
* **Why**: owner, 2026-12-30: battery and motors had no wiring plan and no parts list.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `assembly/README.md`, `assembly/BOM.md`, `assembly/WIRING.md`, `assembly/CARRIER_BOARD.md`

### `[SPEC-FLIGHT-30]` One Command Starts Studio
* **Requirement**: `tools/studio.py` starts AbstractX Studio with this project's screens: the live view (`inav-real` [SPEC-IR-38]), the checkout and, if its folder is given, the ESC configurator. Without an address it shows a simulated flight, with one the board. It starts and changes nothing on the board.
* **Requirement**: one command also on a PC whose Python has no GUI library: `tools/studio.py` then starts Studio through `uv`, which fetches imgui-bundle, and says so.
  Without `uv` it names what is missing (owner, 2026-12-31).
* **Why**: owner, 2026-12-30: Studio first.
* **Verified by**: `spec-change-review`
* **Implementation Target**: `tools/studio.py`
* **Not checked**: the real board (switched off that day).
