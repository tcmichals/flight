# The way to the first hover
<!-- @impl [SPEC-FLIGHT-23] docs/SPECIFICATION.md: plan, goals with numbers, risks; the checklist itself is FLIGHT_READY.md -->

What [FLIGHT_READY.md](FLIGHT_READY.md) does not say: what the first flight is, what we want to measure, in which order the work on the board
goes, and what can go wrong. From the project review of 2026-12-27. **Lines marked "owner" are proposals until the owner has decided.**

## The first hover (owner)
| | Proposal | Why |
| :--- | :--- | :--- |
| Mode | angle mode only; no position hold, no return home | compass and GPS have never flown |
| Height and time | below 2 m, 2 minutes, 3 flights | a fall from 2 m breaks props, not the aircraft |
| RC lost | `failsafe_procedure` LAND for these flights, not the program's default return home | return home climbs and flies on a compass nobody has seen work; without a barometer height comes from GPS only |
| Props and tune | **decided, owner 2026-12-27**: 5030 or 5045 props (5 inch). INAV's default PID and filter values, unchanged | INAV's defaults are made for a quad of this size. 5030 first: less thrust for the same throttle, so a gentler first hover; 5045 after |
| Notches | owner decides (F2); INAV's own filters stay on either way | ours have seen no real gyro data |
| Before it | the airframe hovers with a standard INAV flight controller | proves frame, ESCs, props and receiver, and gives the log to compare with |
| Passed when | 0 IMU packets lost, 0 motor stops by the FPGA, the log opens in Blackbox Explorer | |

## Goals with numbers (owner)
"Better than INAV, Betaflight and ArduPilot" ([SPEC-FLIGHT-22]) has no number yet. Proposed, in this order:

| # | Goal | Number | Measured by |
| :--- | :--- | :--- | :--- |
| 1 | First hover | the table above | recording of the flight |
| 2 | IMU sample to motor pin, every core busy and video running, 30 minutes | typical 0.5 ms or less, worst 1.5 ms or less | scope and the profiler (L6). Today the FPGA sends DShot 1,000 times a second: that alone is up to 1 ms |
| 3 | Motors stopped by the FPGA | 20 ms or less for every row of `inav-real/docs/MOTOR_AND_RC_PATH.md` | scope (M3) |
| 4 | Links | 0 packets lost in 30 minutes on all five (L1 to L5) | counters at both ends |
| 5 | Gyro filter delay | from 3.3 ms to 1.5 ms or less, with no more noise at the motors | flight logs of the same airframe, ours against plain INAV |

Goal 5 is the one a pilot would feel ([ASSESSMENT.md](ASSESSMENT.md)). It needs motor speed from the ESCs and comes after the first hover.

## First day with the Cubie A7Z, no motors
Most uncertain first. Before the board is back: build both programs for it, and write down the limits for L6.

| # | What | Decides |
| :--- | :--- | :--- |
| 1 | Load the new E902 program (`inav-real/board/cubie_e902`); stack used; B1 again for 10 minutes | whether it runs at all: it never has. About 9.5 KB of its memory are free |
| 2 | **B14**: restart the E902 20 times, time to the first IMU packet | over 0.2 s: a restart in flight is a crash. Then a watchdog that stops the motors is the answer, not a restart |
| 3 | B4, B9: INAV with real sensors, the board turned by hand, Configurator connected | the first real check of every sign and axis |
| 4 | Real receiver at the FPGA (M7 needs no motors): transmitter off | six PWM wires, or a serial receiver that says when the transmitter is lost |
| 5 | Scope on a motor pin: level before the FPGA is loaded; stop time when INAV is frozen, the E902 stopped, the cable pulled; IMU to pin | goals 2 and 3; whether an ESC can see a pulse at power-up |
| 6 | L1 to L7, every core busy, with `INAV_REALTIME` | goal 4 |
| 7 | Power-on to ready, and the order E902, FPGA, Linux (D8) | |
| 8 | B12: 30 minutes with video, unattended | last |

## Risks
| # | Risk | State |
| :--- | :--- | :--- |
| 1 | **No stop that is independent of Linux and the E902.** The arm switch goes receiver, FPGA, E902, Linux, INAV and back; in a failsafe INAV ignores it until a stick is moved | open. Idea: the FPGA reads the arm channel already and could stop DShot itself (owner) |
| 2 | The new E902 program has never run; the board results B1 to B3 are from the old one. No watchdog | first day, 1 and 2 |
| 3 | The 5 V supply dips when the motors pull: Linux restarts in flight | open: supply with hold-up, measured with a scope (M13) |
| 4 | Jumper wires for SPI at 10 MHz between E902 and FPGA. **Any broken wire there stops the motors after 20 ms** | open: soldered carrier before props (D10) |
| 5 | Signs, axes and motor order were only ever seen by our own simulator | B9, M2, M10 |
| 6 | One IMU, one compass, one GPS, no barometer. GPS and RC lost: it comes down hard (13 m/s from 80 m in the simulator) | accepted for low first flights; barometer before relying on return home |
| 7 | Shaking at 15 to 33 Hz makes it climb ([SPEC-IR-25] in `inav-real`); a dead accelerometer z axis too | the first recording is checked before the second flight |
| 8 | The E902 restarts in flight and needs longer than 0.2 s | first day, 2 |
| 9 | A receiver that repeats the last sticks when the transmitter is off | M7 |
| 10 | Everything was written, tested and reviewed by AI in a few days; the owner has not read the code | owner reads `motor_rc_bridge.hpp` (140 lines) and the FPGA's timeout; a person for gates 3 and 4 |

## How a version gets to the aircraft (owner)
Each commit makes the test results of the checklist old, and each review adds rows: so gate 1 never closes. Proposed:
1. **Freeze**: one set of commits is the flight candidate. Its tests run once, the second look is done once, on that set.
2. After the freeze only fixes for findings go in, each with its test; no new features until the board has run.
3. A `limits` verdict can be accepted by the owner for the first hover's envelope above, written next to it.
4. What flies gets a tag, with the manifest, the settings as a file, and the recording of the flight.

## Not needed for the first hover
Kept, but no more work on them before the hover: GPS jump rejection, battery input, the Kalman filter, the Studio checkout plugin, moving more of INAV
to C++, ESC settings from Studio, telemetry.
