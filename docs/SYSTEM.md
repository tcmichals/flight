# flight System Overview

`flight` is the **Layer 2** integration repository that pins compatible commits across the workspace using **Google `repo`** ([`../default.xml`](../default.xml)), wires cross-repo builds without copying code or docs, launches the unified **AbstractX Studio** workbench, and enforces flight readiness ([`FLIGHT_READY.md`](FLIGHT_READY.md)).

It contains **no product code**. For normative requirements, [`SPECIFICATION.md`](SPECIFICATION.md) wins over this overview.

---

## 1. Three-Layer Google `repo` Architecture (One-Way Dependency Flow)

```mermaid
flowchart TD
    subgraph L2["Layer 2 — Workspace Integration (flight)"]
        F_MAN["default.xml (pinned SHAs)"]
        F_CM["CMakeLists.txt (passes ABSTRACTX_PATH, ABSTRACTX_FPGA_DIR, PIO2_DIR)"]
        F_ST["tools/studio.py (Studio launcher)"]
        F_GATE["tools/check_status.py + check_isolation.py"]
    end

    subgraph L1["Layer 1 — Domain & IP Repos (no copied AbstractX files)"]
        D_INAV["inav-real (INAV 9.1.1 + AbstractX + Live/Checkout plugins)"]
        D_FPGA["abstractx-fpga (Wishbone/Dual-SPI RTL + Studio plugin)"]
        D_PIO["pio2 (RP2040/RP2350 PIO tile + debugger + CTF)"]
        D_PICO["abstractx-pico2-offload (Pico 2 offload firmware)"]
    end

    subgraph L0["Layer 0 — Foundation"]
        A_CORE["AbstractX (C++20 runtime, TLP64 header, SpecTrace, Studio SDK)"]
    end

    F_MAN -.->|"pins"| L1
    F_MAN -.->|"pins"| L0
    F_CM --> D_INAV
    F_CM --> D_FPGA
    F_CM --> D_PIO
    F_CM --> A_CORE
    F_ST --> A_CORE
    F_ST --> D_INAV
    F_ST --> D_FPGA
    D_INAV -->|"ABSTRACTX_PATH"| A_CORE
    D_FPGA -->|"ABSTRACTX_PATH"| A_CORE
    D_PIO -->|"ABSTRACTX_PATH"| A_CORE
    D_PICO -->|"ABSTRACTX_PATH"| A_CORE
```

No project embeds another project via copy-paste; skills in `flight/.agents/skills/` are symlinks into `AbstractX/.agents/skills/`.

---

## 2. End-to-End Cubie A7Z Flight Dataflow

1. **Sensors -> E902 (`inav-real/board/cubie_e902`)**: AbstractX runs on the XuanTie E902 (RV32EC, no FPU), reading ICM-42688-P IMU (4 kHz DRDY), HMC5883L compass (10 Hz), and u-blox GPS (8 Hz).
2. **E902 <-> Linux (`inav-real`)**: 64-byte little-endian TLPs cross shared memory (`AsyncShmLink`) to real INAV 9.1.1 driven by AbstractX coroutines on Linux (`src/abx_scheduler.cpp`).
3. **E902 <-> Tang Nano 20K (`abstractx-fpga`)**: Motor DShot commands and RC PWM inputs travel over 5-wire Dual-SPI + `INT_REQ` with CRC32. If motor commands stop for 20 ms, the FPGA emits DShot 0 (`[SPEC-FAB-11]`).

---

## 3. Unified Studio Workbench (`tools/studio.py`)

`flight/tools/studio.py` launches `AbstractX/tools/visualizer/abstractx_studio.py --no-builtin-flight` and mounts only the plugins relevant to the selected mode:

| Mode | Command | Loaded Plugins |
| :--- | :--- | :--- |
| Simulated flight | `python3 flight/tools/studio.py` | `inav-real` Checkout + Live |
| Live A7Z board | `python3 flight/tools/studio.py --board root@<ip>` | `inav-real` Checkout + Live (read-only) |
| Flight + FPGA view | `python3 flight/tools/studio.py --fpga-sim` (or `--fpga-board root@<ip>`) | `inav-real` + `abstractx-fpga/src/axfpga/studio_plugin.py` |
| ESC desk / board | `python3 flight/tools/studio.py --esc <dir> --esc-sim` (or `--esc-board root@<ip>`) | ESC plugin only (never requires or starts `SITL.elf`) |

---

## 4. SpecTrace & Flight-Readiness Gates

```bash
# SpecTrace across flight, abstractx-fpga, pio2, and inav-real (from build/sitl)
cmake --build build/sitl --target flight-spectrace-all

# Flight readiness checklist + secret scan across repos
python3 flight/tools/check_status.py .

# Sibling-path isolation report
python3 flight/tools/check_isolation.py .

# FPGA simulation tests (sets UV_PYTHON and ABSTRACTX_PATH)
ctest --preset fpga
```

---

## 5. System Overviews Across All Repos

* Foundation (`AbstractX`): `AbstractX/docs/SYSTEM.md`
* FPGA IP (`abstractx-fpga`): `abstractx-fpga/docs/SYSTEM.md`
* PIO tile (`pio2`): `pio2/docs/SYSTEM.md`
* Flight integration (`flight`): [`README.md`](README.md), [`GUIDE.md`](GUIDE.md), [`FIRST_HOVER.md`](FIRST_HOVER.md), [`FLIGHT_READY.md`](FLIGHT_READY.md), [`SPECIFICATION.md`](SPECIFICATION.md)
