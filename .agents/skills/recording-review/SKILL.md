---
name: recording-review
runs_on: host
verifies: "A saved recording was looked at for late steps, long tasks and lost data, and the report says what the recording can not show."
description: "Use when the user gives a saved recording or profile file (.ctf) of the flight program, or asks why a flight or a bench run went wrong."
---
# Review a recording
<!-- @impl [SPEC-FLIGHT-27] docs/SPECIFICATION.md: AI help explains, a script measures. -->

Paths are from the workspace root.

## 1. Make a recording, if there is none
```bash
INAV_TRACE=<file>.ctf <flight program> ...                                     # the real program
INAV_TRACE=<file>.ctf sh inav-real/test/run_scenario.sh inav-real/build/inav/bin/SITL.elf hover 7780 > <file>.txt   # a simulated flight
```
`<file>.ctf.names` holds the task names: keep it with the recording.

## 2. Get the numbers from the scripts
```bash
python3 inav-real/tools/read_trace.py <file>.ctf AbstractX
python3 inav-real/tools/find_problems.py <file>.ctf
python3 inav-real/tools/link_report.py <file>.ctf
python3 inav-real/tools/get_blackbox.py <file>.ctf /tmp
```
All numbers come from the scripts or from the flight's own output. Do not estimate from the raw file.

## 3. Ask before you judge
Where was it recorded (PC simulator, A7Z with simulated sensors, A7Z with real ones), with which commit, for how long, under what load? A time from a PC says nothing about the A7Z.

## 4. Look, in this order
| Question | Where | Wrong when |
| :--- | :--- | :--- |
| Can the recording be trusted? | last lines: `spans lost`, `unreadable packets` | not 0: say so first, every other number may be too good |
| IMU packet to motor command | first line, and `runs per time` | worst near the control period (500 us at INAV's default). Name the typical, the 99 % and the worst time, never only the typical |
| Which task holds up the flight thread? | `worst us` | a task other than PID and GYRO over about 100 us: the next IMU packet waits for it (they come every 250 us) |
| Which task costs most? | `total ms` | a slow task run rarely is no problem; a short one run often can be |
| Do the runs fit the time? | `runs` divided by the length of the recording | GYRO 4,000 and PID 2,000 a second at 4 kHz; clearly fewer means missing data or held-up steps |

The numbers in the last column are for orientation. Agreed limits will be in `docs/FLIGHT_READY.md`, row L6.

## 5. What a recording can not show today
Say this in every report:
* any packet loss or link fault not covered by the link counters (`link_report.py` / `find_problems.py`, `[SPEC-IR-39]`, `[SPEC-FLIGHT-25]`);
* anything on the E902 or the FPGA beyond what E902/FPGA link counters report, and the time from the sensor to Linux;
* verify whether blackbox extraction succeeded (`get_blackbox.py`, `[SPEC-FLIGHT-26]`) before judging attitude/sticks/motors.

## 6. Report
1. One sentence: a problem, or none found **in what this recording shows**.
2. Each problem with task, time, how often, and the row or requirement it breaks.
3. For each cause: known from the data, or a guess, and which test would tell.
4. What was not visible (part 5).

Do not mark a row in `docs/FLIGHT_READY.md` as proven, and do not change settings or code because of one recording. Do not send a recording anywhere: a real one will hold GPS positions.
