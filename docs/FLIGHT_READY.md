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
| D5 | Motor path: INAV, E902, FPGA, ESC; every way the motors stop, and how they may start again | `doc inav-real:docs/MOTOR_AND_RC_PATH.md` | rejected 2026-12-27 AI (third look): said motors start by themselves only after less than 0.2 s; with the FPGA gone longer they did too. Program and document changed since, look again |
| D6 | RC path from the receiver to INAV, and what each loss does | `doc inav-real:docs/MOTOR_AND_RC_PATH.md` | limits 2026-12-27 AI (third look): each wire broken: failsafe after 0.87 s; the numbers for short gaps and sticks were missing. Written since, look again |
| D7 | Failsafe: settings, and what happens for each single and double loss | `open` | - |
| D8 | Start-up and restart: order of E902, FPGA and Linux; what happens after a crash of each | `open` | - |
| D9 | Logging without holding up the flight thread | `open` | - |
| D10 | Wiring, power and mounting of the real aircraft, axes of IMU and compass included | `open` | - |

## Gate 1: the flight program on a PC

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| P1 | INAV and Betaflight are the pinned originals | `test inav-real:inav_unchanged` `test inav-real:betaflight_unchanged` | holds 2026-12-27 AI: commit and changed files are compared |
| P2 | INAV uses our sensor and motor connection, not its fake sensors | `test inav-real:inav_uses_our_drivers` | holds 2026-12-27 AI (third look): all 31 replaced functions, both programs |
| P3 | Sticks move the aircraft the right way on every axis | `test inav-real:fly_axes` `test inav-real:fly_sticks` | limits 2026-12-27 AI: sticks only tried in position hold, never in angle mode |
| P4 | Holds position, with wind too | `test inav-real:fly_hover` `test inav-real:fly_wind` | limits 2026-12-27 AI: no gusts, no GPS drift, no vibration |
| P5 | Returns home, by switch and after lost RC; a short gap in RC does nothing | `test inav-real:fly_rth` `test inav-real:fly_rc_loss` `test inav-real:fly_rc_loss_short` `test inav-real:fly_rc_repeated` | limits 2026-12-27 AI: after a calm flight and lost RC it lands and the motors stay on; RC gone for 1 s starts the return home, "short" needs that number |
| P6 | Lost GPS, lost compass, and GPS with RC lost | `test inav-real:fly_gps_loss` `test inav-real:fly_mag_loss` `test inav-real:fly_gps_and_rc_loss` | limits 2026-12-27 AI: does not say what must happen; GPS and RC lost ends at 3.35 m/s, still armed, and `failsafe_throttle` changes nothing in the test |
| P7 | A lost, frozen or stuck IMU stops the motors | `test inav-real:fly_imu_loss` `test inav-real:fly_imu_frozen` `test inav-real:fly_imu_stuck` | limits 2026-12-27 AI: the simulated FPGA stops the motors, not the program; one dead axis is not noticed |
| P8 | A Linux pause, bad packets and bad numbers do no harm | `test inav-real:fly_stall` `test inav-real:fly_bad_packets` `test inav-real:fly_bad_values` `test inav-real:fly_stall_long` `test inav-real:fly_damaged_packets` | limits 2026-12-27 AI: pauses up to 190 ms are survived, 400 ms ends in a fall: "no harm" is only true below 0.2 s |
| P9 | Refuses to arm: no GPS, throttle up, no compass, compass or accelerometer never calibrated, tilted, no RC link | `test inav-real:fly_no_arm` `test inav-real:fly_no_fix` | limits 2026-12-27 AI (third look): ten quick toggles of the arm switch (INAV's emergency arming) arm it without GPS or compass, with a dead gyro axis, at 60 deg tilt |
| P10 | C++ filters equal the originals, in unit tests, in flight and on a recording | `test inav-real:unit_tests` `test inav-real:filters_check` `test inav-real:filters_check_all` `test inav-real:replay_flight` | limits 2026-12-27 AI: the exact sine that flies is only compared within 15 deg/s; the recording is simulated |
| P11 | Settings survive a restart; settings that can not fly are put right | `test inav-real:ground_settings` `test inav-real:filters_bad_settings` | limits 2026-12-27 AI: only two settings are put right; a wrong motor mixer or P of 0 arms and turns over, as in INAV |
| P12 | A ground station can neither end nor hold up the program, nor take the motors away in flight | `test inav-real:ground_disconnect` `test inav-real:ground_silent_client` `test inav-real:ground_simulator_message` `test inav-real:fly_bad_messages` `test inav-real:ground_flood` `test inav-real:ground_endings` `test inav-real:ground_twice` | rejected 2026-12-27 AI (third look): INAV's console opens in flight if asked for just before arming. Closed since, look again; 52,000 random messages did nothing |
| P23 | INAV's blackbox is in the recording, byte for byte, and the flight thread writes no file for it | `test inav-real:blackbox_same` `test inav-real:storage_stops` | holds 2026-12-27 AI (third look): four flights, and killed in flight; full storage not tried again |
| P24 | A terminal that stops reading or goes away neither stops nor ends the flight program | `test inav-real:output_never_waits` | holds 2026-12-27 AI: on the aircraft's build with real terminals |
| P25 | Battery voltage and current reach INAV; it warns when low; a broken battery wire changes nothing in flight | `test inav-real:fly_battery` `test inav-real:fly_battery_comp` | holds 2026-12-27 AI: also with throttle compensation; the cell count is wrong for a battery that is nearly empty when plugged in |
| P26 | Without a battery converter, as on the first flight, it arms, hovers and returns home | `test inav-real:fly_no_battery` | holds 2026-12-27 AI: with the simulator's settings |
| P27 | After a calm flight INAV may leave the motors on; the arm switch stops them, after a failsafe once a stick was moved | `test inav-real:fly_calm_landing` `test inav-real:fly_switch_in_failsafe` | holds 2026-12-27 AI (third look): motors still on after 120 s, the switch stops them in 0.28 s |
| P13 | Every task's time and the path from IMU to motor command are recorded | `test inav-real:trace_is_complete` `test inav-real:trace_has_counters` | limits 2026-12-27 AI: all tasks were in the recording, but the test does not check that; waiting time in the queue is not in it |
| P18 | A lost IMU packet is counted, and does no harm | `test inav-real:fly_imu_dropped` | limits 2026-12-27 AI: only single losses with perfectly regular time stamps |
| P14 | Refuses to arm with INAV's default `failsafe_throttle` (1000: motors stop in the air) | `test inav-real:fly_no_arm` | holds 2026-12-27 AI: for 1000 only; 1100 is accepted and nearly as deadly |
| P15 | The settings file survives a power cut while it is written (on a PC: order of the writes, slow and failing storage, killed while saving) | `test inav-real:settings_safe` | holds 2026-12-27 AI: also on the aircraft's build with a full storage; no real power cut |
| P16 | Everything INAV's Linux build leaves out is known: every `SITL_BUILD` read, each restored or accepted by the owner (2026-12-27). The list is `inav-real/docs/LINUX_DIFFERENCES.md` | `test inav-real:linux_differences` | limits 2026-12-27 AI: the rows are right; missing are functions without `SITL_BUILD` at the place: turtle mode, ESC telemetry, RPM filter, beeper |
| P17 | The aircraft's program contains no simulator | `test inav-real:aircraft_program` | holds 2026-12-27 AI (third look): no simulator can be started; harmless test functions are left |
| P19 | Switched off in flight, in angle mode, position hold and return home: all motors get the stop command within 0.4 s and stay off. During a failsafe only after a stick was moved (INAV's way, kept by the owner, 2026-12-27) | `test inav-real:fly_switched_off` `test inav-real:fly_switch_in_failsafe` | holds 2026-12-27 AI (third look): 24 switch-offs, stop after 0.265 to 0.285 s; switched on again within 5 s it arms in the air, as INAV |
| P20 | Believable but wrong sensor data (GPS jump, one damaged IMU sample, one dead gyro axis): what happens is known and tested; GPS jumps are taken out ([SPEC-IR-29] in `inav-real`); a roll or pitch gyro that dies in flight ends in a crash, the owner keeps INAV's behaviour there (2026-12-27, [SPEC-IR-24]) | `test inav-real:fly_damaged_packets` `test inav-real:fly_gps_jump` `test inav-real:fly_gps_jump_rth` `test inav-real:fly_dead_axis` `test inav-real:fly_gps_repeats` | limits 2026-12-27 AI: dead gyro in flight not tested; a dead accelerometer z axis climbs away; a GPS that repeats itself was believed. The last one is caught since |
| P21 | Take-off, sticks on every axis both ways and landing in angle mode without GPS; back to angle mode when position hold goes wrong | `test inav-real:fly_angle_mode` | limits 2026-12-27 AI: "when position hold goes wrong" is not in the test; it worked in the reviewer's flights with a compass turned by 100 to 180 deg |
| P22 | Flies with vibration, and with an airframe that differs from the simulated one | `test inav-real:fly_frame_heavy` `test inav-real:fly_frame_light` `test inav-real:fly_frame_slow_motors` `test inav-real:fly_frame_more_inertia` `test inav-real:fly_frame_less_inertia` `test inav-real:fly_vibration` `test inav-real:fly_vibration_40` `test inav-real:fly_vibration_60` `test inav-real:fly_gusts` | limits 2026-12-27 AI (third look): holds from 35 to 1000 Hz at 100 deg/s, climbs away at 15 to 33 Hz; twice the thrust overshoots to 62 m |
| P28 | Motors and RC go through the E902's program and the shared memory. The E902 may start again in flight within 0.2 s, the FPGA within 0.16 s; after a longer silence of the FPGA the E902 holds the motors and says so, INAV disarms, and no motor starts before the pilot arms again | `test inav-real:board_hover` `test inav-real:board_rth` `test inav-real:board_rc_loss` `test inav-real:board_stall` `test inav-real:board_restarts` `test inav-real:board_fpga_gone` | limits 2026-12-27 AI (fourth look, on cab7a94): FPGA off 3 s, then the E902 restarted in 50 ms: the hold was forgotten, motors at 2047 on the ground. The FPGA border is 0.16 to 0.2 s. Not through `FlightShm::receive()` or `FpgaLink`, never on a board. The first is fixed since (INAV disarms), look again |
| P29 | The E902's program against the real FPGA design: each ESC reads its own command, stops 20 ms after INAV; a broken RC wire gives no RC packet | `test inav-real:bridge_motors` `test inav-real:bridge_rc` `test inav-real:bridge_faults` | holds 2026-12-27 AI (third look): 40 random commands; stop at most 21.02 ms after INAV; 24 wire faults |
| P30 | RC lost high up: nothing stops the motors before the ground, whatever INAV's default says | `test inav-real:fly_high_landing` | - |
| P31 | A packet of any kind behind every IMU sample does not stop the control steps; a step that waited does not run on IMU data older than 1 ms; an IMU at 50 Hz, 2 or 8 kHz is not armed, nor a loop time changed since the start; a gap of 0.2 s is judged before the next packet counts | `test inav-real:fly_packets_behind` `test inav-real:fly_imu_rate` `test inav-real:fly_stall_long` `test inav-real:fly_stale_step` `test inav-real:fly_looptime_changed` | limits 2026-12-27 AI (fourth look, on cab7a94): a packet of another type cut the steps to 16 %; a step ran on data 150 ms old; an IMU at 50 Hz from the start was armed. All three fixed since, look again. 200 ms held up flies, 201 ms disarms: holds |
| P32 | FPGA silent for 10 ms to 3 s: the motors either go on or stay stopped, never a short run in between. Held motors: INAV is told and disarms; nothing passes before the FPGA's first answer after a start of the E902 | `test inav-real:unit_tests` `test inav-real:bridge_faults` `test inav-real:board_fpga_gone` | limits 2026-12-27 AI (fourth look, on cab7a94): no short run in 201,222 silences. The border is 0.16 to 0.2 s, not 0.2. A restart of the E902 released the hold; 121 commands passed in the first 60 ms after its start without an answer. The last two fixed since, look again |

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
| B14 | How long the E902 needs from a restart to the first IMU packet and motor command; more than 0.2 s is a crash in flight | `open` | - |
| B15 | The new E902 program: stack used, with a margin; what happens when it hangs (no watchdog today) is decided | `open` | - |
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
| M12 | The motor pins give no pulse an ESC could take as a command while the board powers up and the FPGA loads | `open` | - |
| M13 | The 5 V supply of the board stays within its limits while the motors speed up and brake, on a scope | `open` | - |

## Gate 4: first hover

| ID | Must be true | Proof | Second look |
| :--- | :--- | :--- | :--- |
| F1 | Gates 0 to 3 passed with the same commits that are on the aircraft | `open` | - |
| F2 | The owner decided: Betaflight's vibration notches on or off | `open` | - |
| F3 | The recording holds gyro, sticks and motors; the blackbox file taken out of it opens in Blackbox Explorer | `open` | - |
| F4 | Frame, screws, props and battery checked; balance point in the middle. Nothing measures the battery on the first flight (owner, 2026-12-27): every cell is checked before with the owner's cell monitor on the balance connector. If it beeps, it stays plugged in, tied down, set to about 3.5 V per cell; if it only shows, the flight time is limited beforehand | `open` | - |
| F5 | Place, distance to people and local rules are fine; someone stands by with the stop switch. After landing the pilot switches off by hand; **after lost RC: move a stick, then switch off** ([SPEC-IR-21]): INAV may leave the motors on after a calm flight ([SPEC-IR-33] in `inav-real`) | `open` | - |
| F6 | Held down or tethered, props on: throttle up to hover power, no shaking that grows, the stop switch works | `open` | - |
| F7 | Range test: RC works at the planned distance with Wi-Fi and video on and the motors running | `open` | - |
| F8 | The first hover is defined and the owner agreed: mode, height, time, failsafe setting, checklist for the day ([FIRST_HOVER.md](FIRST_HOVER.md)) | `open` | - |

## After the first hover
Battery voltage and current through a converter on I2C, and a warning when low (was M9; owner, 2026-12-27).
Not needed for the first hover, but before relying on it: `failsafe_throttle` and `nav_mc_hover_thr` from the logged hover, notches checked with the logged gyro, return home tried on purpose, then lost RC on purpose.
