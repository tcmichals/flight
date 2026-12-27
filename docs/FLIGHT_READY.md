# Flight-ready checklist
<!-- @impl [SPEC-FLIGHT-23] docs/SPECIFICATION.md: what must be true before a flight, and the proof. -->

What works, what does not, and what is missing before the aircraft may fly. This file does not say "done": **`tools/check_status.py` does**, from the proof in each row.

```bash
python3 flight/tools/check_status.py .          # state of every row, from the last test run
python3 flight/tools/check_status.py . --run    # runs the tests first
```

| Proof | Counts when |
| :--- | :--- |
| `test <repo>:<name>` | the test exists and passed in its last run |
| `board <date> <repo>@<commit> <files>` | it was measured on the board, and the code in those files is the same today (comments may differ). Otherwise the row is **old**: measure again |
| `doc <repo>:<file>` | the document exists. Whether it is right is for the second look |
| `person <date> <name>` | a person did it by hand |
| `open` | nothing shows it yet |

**Second look**: who checked the row without having written the code, given no conclusions from us, and when. `-` means nobody. The entry is `holds`, `limits` or `rejected`, the date, who, and what is missing. **Only `holds` counts.** After a change that answers a finding, the row needs a new look. An AI session that did not write the code may do gates 0 to 2; gates 3 and 4 need a person at the aircraft.

**A gate is passed when every row is proven and has a second look. No step to the next gate before that. Flight-ready means gates 0 to 4.**

## Gate 0: design documents

| ID | Must exist and be right | Proof | Second look |
| :--- | :--- | :--- | :--- |
| D1 | Architecture: which processor does what, who waits for whom | `doc inav-real:docs/ARCHITECTURE.md` | limits 2026-12-27 AI: parts are a plan, not marked as such (Configurator on other cores; "no locks", but INAV's network thread has one) |
| D2 | Requirements of the flight program | `doc inav-real:docs/SPECIFICATION.md` | limits 2026-12-27 AI: "Not implemented yet" list is out of date |
| D3 | Direction, units, signs and packet layouts | `doc flight:docs/SPECIFICATION.md` | rejected 2026-12-27 AI: no motor packet; IMU and compass mounting not exact |
| D4 | Gyro filters: what was chosen and why | `doc inav-real:docs/GYRO_FILTERS.md` | holds 2026-12-27 AI: chosen on made-up signals, as the document says |
| D5 | Motor path: INAV, E902, FPGA, ESC; every way the motors stop, and how they may start again | `open` | - |
| D6 | RC path from the receiver to INAV, and what each loss does | `open` | - |
| D7 | Failsafe: settings, and what happens for each single and double loss | `open` | - |
| D8 | Start-up and restart: order of E902, FPGA and Linux; what happens after a crash of each | `open` | - |
| D9 | Logging without holding up the flight thread | `open` | - |
| D10 | Wiring, power and mounting of the real aircraft, axes of IMU and compass included | `open` | - |

## Gate 1: the flight program on a PC

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| P1 | INAV and Betaflight are the pinned originals | `test inav-real:inav_unchanged` `test inav-real:betaflight_unchanged` | holds 2026-12-27 AI: commit and changed files are compared |
| P2 | INAV uses our sensor and motor connection, not its fake sensors | `test inav-real:inav_uses_our_drivers` | limits 2026-12-27 AI: does not show that no call goes to the original; INAV's `stopMotors()` sends no motor packet |
| P3 | Sticks move the aircraft the right way on every axis | `test inav-real:fly_axes` `test inav-real:fly_sticks` | limits 2026-12-27 AI: sticks only tried in position hold, never in angle mode |
| P4 | Holds position, with wind too | `test inav-real:fly_hover` `test inav-real:fly_wind` | limits 2026-12-27 AI: no gusts, no GPS drift, no vibration |
| P5 | Returns home, by switch and after lost RC; a short gap in RC does nothing | `test inav-real:fly_rth` `test inav-real:fly_rc_loss` `test inav-real:fly_rc_loss_short` `test inav-real:fly_rc_repeated` | limits 2026-12-27 AI: only with the simulator's settings (P14); a receiver that repeats old values was not tried then. It is now: INAV can not notice it, see M7 |
| P6 | Lost GPS, lost compass, and GPS with RC lost | `test inav-real:fly_gps_loss` `test inav-real:fly_mag_loss` `test inav-real:fly_gps_and_rc_loss` | limits 2026-12-27 AI: does not say what must happen; GPS and RC lost ends at 3.35 m/s, still armed, and `failsafe_throttle` changes nothing in the test |
| P7 | A lost, frozen or stuck IMU stops the motors | `test inav-real:fly_imu_loss` `test inav-real:fly_imu_frozen` `test inav-real:fly_imu_stuck` | limits 2026-12-27 AI: the simulated FPGA stops the motors, not the program; one dead axis is not noticed |
| P8 | A Linux pause, bad packets and bad numbers do no harm | `test inav-real:fly_stall` `test inav-real:fly_bad_packets` `test inav-real:fly_bad_values` `test inav-real:fly_stall_long` `test inav-real:fly_damaged_packets` | rejected 2026-12-27 AI: pauses only up to 15 ms; damaged content of known packets never tried; IMU and GPS values have no range check. Longer pauses and damaged packets tried since, look again |
| P9 | Refuses to arm: no GPS, throttle up, no compass, compass or accelerometer never calibrated, tilted, no RC link | `test inav-real:fly_no_arm` | rejected 2026-12-27 AI: three reasons tried; an uncalibrated compass does not stop arming on Linux; tilt and missing RC not tried. All four done since, look again |
| P10 | C++ filters equal the originals, in unit tests, in flight and on a recording | `test inav-real:unit_tests` `test inav-real:filters_check` `test inav-real:filters_check_all` `test inav-real:replay_flight` | limits 2026-12-27 AI: the exact sine that flies is only compared within 15 deg/s; the recording is simulated |
| P11 | Settings survive a restart; settings that can not fly are put right | `test inav-real:ground_settings` `test inav-real:filters_bad_settings` | limits 2026-12-27 AI: failsafe and compass direction are not put right |
| P12 | A ground station can neither end nor hold up the program, nor take the motors away in flight | `test inav-real:ground_disconnect` `test inav-real:ground_silent_client` `test inav-real:ground_simulator_message` `test inav-real:fly_bad_messages` | rejected 2026-12-27 AI: one simulator message ended a flight; refused since, look again |
| P23 | INAV's blackbox is in the recording, byte for byte, and the flight thread writes no file for it | `test inav-real:blackbox_same` `test inav-real:storage_stops` | - |
| P24 | A terminal that stops reading or goes away neither stops nor ends the flight program | `test inav-real:output_never_waits` | - |
| P25 | Battery voltage and current reach INAV; it warns when low; a broken battery wire changes nothing in flight | `test inav-real:fly_battery` `test inav-real:fly_battery_comp` | - |
| P26 | Without a battery converter, as on the first flight, it arms, hovers and returns home | `test inav-real:fly_no_battery` | - |
| P27 | After a calm flight INAV may leave the motors on; the arm switch stops them | `test inav-real:fly_calm_landing` | - |
| P13 | Every task's time and the path from IMU to motor command are recorded | `test inav-real:trace_is_complete` `test inav-real:trace_has_counters` | limits 2026-12-27 AI: does not check that every task appears; time in the queue is not in it |
| P18 | A lost IMU packet is counted, and does no harm | `test inav-real:fly_imu_dropped` | limits 2026-12-27 AI: only single losses with perfectly regular time stamps |
| P14 | Refuses to arm with INAV's default `failsafe_throttle` (1000: motors stop in the air) | `test inav-real:fly_no_arm` | - |
| P15 | The settings file survives a power cut while it is written (on a PC: order of the writes, slow and failing storage, killed while saving) | `test inav-real:settings_safe` | - |
| P16 | Everything INAV's Linux build leaves out is known: every `SITL_BUILD` read, each restored or accepted by the owner (2026-12-27). The list is `inav-real/docs/LINUX_DIFFERENCES.md` | `test inav-real:linux_differences` | - |
| P17 | The aircraft's program contains no simulator | `test inav-real:aircraft_program` | - |
| P19 | Switched off in flight, in angle mode, position hold and return home: all motors get the stop command within 0.4 s and stay off | `test inav-real:fly_switched_off` | - |
| P20 | Believable but wrong sensor data (GPS jump, one damaged IMU sample, one dead gyro axis): what happens is known and tested; GPS jumps are taken out ([SPEC-IR-29] in `inav-real`); a roll or pitch gyro that dies in flight ends in a crash, the owner keeps INAV's behaviour there (2026-12-27, [SPEC-IR-24]) | `test inav-real:fly_damaged_packets` `test inav-real:fly_gps_jump` `test inav-real:fly_gps_jump_rth` `test inav-real:fly_dead_axis` | - |
| P21 | Take-off, sticks on every axis both ways and landing in angle mode without GPS; back to angle mode when position hold goes wrong | `test inav-real:fly_angle_mode` | - |
| P22 | Flies with vibration, and with an airframe that differs from the simulated one | `test inav-real:fly_frame_heavy` `test inav-real:fly_frame_light` `test inav-real:fly_frame_slow_motors` `test inav-real:fly_frame_more_inertia` `test inav-real:fly_frame_less_inertia` `test inav-real:fly_vibration` `test inav-real:fly_gusts` | - |

## Gate 2: on the Cubie A7Z, no motors

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| B1 | E902 reads the IMU at 4 kHz, none lost with the CPUs busy | `board 2026-12-23 inav@0a71586 src/target/cubie_e902,src/drivers/imu/icm42688p.hpp,src/drivers/imu/icm42688p_regs.hpp` `board 2026-12-23 AbstractX@fa389ae targets/allwinner_e902/src/spi.cpp,targets/allwinner_e906/src/gpio_irq.cpp` | - |
| B2 | Compass at 10 Hz without errors | `board 2026-12-23 inav@0a71586 src/target/cubie_e902,src/drivers/mag/hmc5883l.hpp` | - |
| B3 | GPS at 8 Hz, none lost | `board 2026-12-23 inav@0a71586 src/target/cubie_e902,src/drivers/gps/ublox_gps.hpp,src/drivers/gps/ubx_parser.hpp` | - |
| B4 | Sensor packets reach the new flight program through shared memory | `open` | - |
| B5 | The unit tests and simulated flights pass on the A7Z's processor | `open` | - |
| B6 | IMU to motor command under full load: typical and worst time recorded, limit agreed | `open` | - |
| B7 | A one-second stop of the storage does not delay the flight thread | `open` | - |
| B8 | Flight thread has its priority, locked memory and its own core | `open` | - |
| B9 | Turned by hand, the board shows the right roll, pitch and heading in INAV Configurator | `open` | - |
| B10 | Compass and accelerometer calibrated; INAV refuses to arm without | `open` | - |
| B11 | Starts by itself after power-on; behaves as D8 says when E902, FPGA or Linux stops | `open` | - |
| B12 | 30 minutes with video running: nothing lost, temperature within limits | `open` | - |
| B13 | The Configurator port can not be reached over the aircraft's Wi-Fi, or is protected | `open` | - |

### Links and timing, all measured at the same time for 10 minutes with every CPU core busy
| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| L1 | IMU chip to E902: no sample missed at 4 kHz | `open` | - |
| L2 | E902 to INAV: no packet lost, for IMU, compass, GPS and RC; counted at both ends and compared | `open` | - |
| L3 | INAV to E902: no motor packet lost; counted at both ends and compared | `open` | - |
| L4 | E902 to FPGA: no packet lost, no checksum error, no overflow; counted at both ends and compared | `open` | - |
| L5 | FPGA to E902 (RC, motor speed): the same | `open` | - |
| L6 | Each leg's time, typical and worst: IMU to E902, E902 to INAV, INAV, INAV to E902, E902 to FPGA. Limits written down before the measurement | `open` | - |
| L7 | A packet damaged or dropped on purpose on each link shows up in the count | `open` | - |

## Gate 3: motors, props off

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| M1 | Motor commands go from INAV through E902 and FPGA to a real ESC | `open` | - |
| M2 | Each motor is the right one and turns the right way (1 and 4 clockwise seen from above) | `open` | - |
| M3 | Motors stop within 20 ms, measured, when Linux stops, the E902 stops, or a cable is pulled | `open` | - |
| M4 | The E902 never repeats a motor command by itself | `open` | - |
| M5 | Motors start again after a stop only as D5 says | `open` | - |
| M6 | Disarmed motors stand still with every setting that can be made | `open` | - |
| M7 | A real receiver: ranges, switches; with the transmitter off it stops sending and does not repeat the last sticks ([SPEC-IR-32] in `inav-real`) | `open` | - |
| M8 | The stop switch works at full throttle | `open` | - |
| M10 | Tilted by hand with low throttle, the motors push against the tilt on every axis | `open` | - |
| M11 | Compass error caused by the motor current is measured, and small enough for position hold | `open` | - |

## Gate 4: first hover

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| F1 | Gates 0 to 3 passed with the same commits that are on the aircraft | `open` | - |
| F2 | The owner decided: Betaflight's vibration notches on or off | `open` | - |
| F3 | The recording holds gyro, sticks and motors; the blackbox file taken out of it opens in Blackbox Explorer | `open` | - |
| F4 | Frame, screws, props and battery checked; balance point in the middle. Nothing measures the battery on the first flight (owner, 2026-12-27): every cell is checked before with the owner's cell monitor on the balance connector. If it beeps, it stays plugged in, tied down, set to about 3.5 V per cell; if it only shows, the flight time is limited beforehand | `open` | - |
| F5 | Place, distance to people and local rules are fine; someone stands by with the stop switch. After landing the pilot switches off by hand: INAV may leave the motors on after a calm flight ([SPEC-IR-33] in `inav-real`) | `open` | - |

## After the first hover
Battery voltage and current through a converter on I2C, and a warning when low (was M9; owner, 2026-12-27).
Not needed for the first hover, but before relying on it: `failsafe_throttle` and `nav_mc_hover_thr` from the logged hover, notches checked with the logged gyro, return home tried on purpose, then lost RC on purpose.
