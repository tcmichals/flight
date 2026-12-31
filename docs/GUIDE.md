# Guide: from nothing to a simulated flight
<!-- @impl [SPEC-FLIGHT-07] docs/SPECIFICATION.md: how the parts are put together; details stay with their projects -->

The aircraft is a quadcopter with a Cubie A7Z ([SPEC-FLIGHT-13]). Real INAV flies it, run by AbstractX ([SPEC-FLIGHT-15]). Today it flies in the
simulator on a PC only. The plan from here: [FIRST_HOVER.md](FIRST_HOVER.md). What is proven: [FLIGHT_READY.md](FLIGHT_READY.md).
The guide for the stopped rewrite on a Pico is in git history (before 2026-12-27).

## 1. Get the workspace
```bash
mkdir flight-workspace && cd flight-workspace
repo init -u git@github.com:tcmichals/flight.git -b main
repo sync -c
```

## 2. Build and test the flight program
Needs CMake, GCC, Python 3 and Ruby. About 10 minutes the first time, with 2 GB of free memory.
```bash
cd inav-real
ABSTRACTX_PATH=../AbstractX ./build.sh
ctest --test-dir build -j3 --output-on-failure      # 102 tests, about 8 minutes
```

## 3. Fly one simulated flight
The simulator is inside the program. A flight takes a few seconds, because simulated time runs as fast as the PC can.
```bash
sh test/run_scenario.sh build/inav/bin/SITL.elf hover 5800          # prints each step and "hover: passed"
sh test/run_scenario.sh build/inav/bin/SITL.elf rc_loss 5800        # RC lost: comes home
INAV_SIM_BOARD=1 sh test/run_scenario.sh build/inav/bin/SITL.elf hover 5800   # through the E902's code and the shared memory
INAV_TRACE=/tmp/flight.ctf sh test/run_scenario.sh build/inav/bin/SITL.elf hover 5800
python3 tools/read_trace.py /tmp/flight.ctf                         # how long each INAV task took
python3 tools/get_blackbox.py /tmp/flight.ctf /tmp                  # the blackbox log, for INAV Blackbox Explorer
```
The flights are in `sim/flights_*.cpp`, in four groups (nothing wrong, the pilot's side, sensors, the link to the E902); the list at the end of each file has the names.

## 4. See the state
```bash
cd ..                                              # the workspace
python3 flight/tools/check_status.py .             # reads the checklist; add --run to run every test (about 8 minutes)
```

## 5. On the board
First disarmed bench run with E902 + INAV + FPGA ran on the A7Z on 2026-12-30 (see `inav-real/engineering_log.md`; propped flight is still gated by [FLIGHT_READY.md](FLIGHT_READY.md)). The order of the first day is in [FIRST_HOVER.md](FIRST_HOVER.md).
The E902's program is built as `inav-real/board/cubie_e902/CMakeLists.txt` says; the Linux image comes from `cubie-a5e` (group `linux`).
