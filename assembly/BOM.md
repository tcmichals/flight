# Parts list
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: one list of parts. -->

State on 2026-12-31. Every part needed to build this quad, from the battery to the props and from the A7Z to every plug.
**Have**: named by the owner or seen on the bench. **Buy**, **Decide**: not there, or not said to be there. A price stands only where a shop's page was read, with its date.
Values marked "shop", "sellers" or "maker" come from their pages and were not measured.
Frame, motors, props, ESC board and 5 V regulator were chosen on 2026-12-31 by the assistant, on the owner's order ("figure out the best frame, motors, props and ESC"); each row says why.
**The plan of 2026-12-31, last state**: one ESC board in the frame's stack and a separate 5 V regulator. The Matek FCHUB-12S V2 is not on the aircraft
(owner, 2026-12-31: another power board is allowed if it makes the design easier). What to order: the list at the end.

## Frame and what holds it together
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Frame, 5 inch, 30.5 x 30.5 mm holes | Buy | **TBS Source One V6, 5 inch** (owner, 2026-12-30: spare parts are easier to get than for the V5), 240 mm. The maker's drawing: [github.com/tbs-trappy/source_one](https://github.com/tbs-trappy/source_one/tree/232ccff), GPL-3.0. Sold by [TBS](https://www.team-blacksheep.com/product/tbs-source-one-v6-5inch) and many shops. **It stays** (2026-12-31, a better one was looked for). Our PCB is 70 mm wide, and 5 inch frames have a body of about 50 mm (general knowledge; this one: 48.5 mm by its drawing), so another 5 inch frame does not end the overhang. The roomy development frame looked at, Holybro X500 V2 (500 mm, body 144 x 144 mm, 329 USD with motors and ESCs at the maker; whether its 20 A BLHeli_S ESCs take DShot600 was not found), does not go with [../docs/FIRST_HOVER.md](../docs/FIRST_HOVER.md): 5 inch props, INAV's default tune made for this size, goal 5. And this frame's drawing is open: our PCB's holes and the 3D drawing are built on it |
| 2 to 4 | Spare arms for the V6 | Buy with the frame | arms break; sold in packs of two (maker's drawing). V5 arms do not fit (shop) |
| 8 | Spacer extension M3, **20 mm**, inside and outside thread | Buy | as sold the frame has 22 mm above the middle plate. With the ESC board in the stack our boards need about 28 mm, about 35 mm with a heat sink ([CARRIER_BOARD.md](CARRIER_BOARD.md), "Fit"). 10 mm more gives 32 mm: too little. 15 mm gives 37 mm: 2 mm over the heat sink. 20 mm gives 42 mm. The heights of the parts are estimates |
| 4, and spares | Screw M3 x 35 mm, for the stack | Buy | from below through the frame (10 mm by the drawing), the ESC board's grommet (8.1 mm, maker), our PCB's damper (7 mm), our PCB (1.6 mm), then the nut: about 27 mm and the nut. 30 mm may be enough: measure on the frame ("Measure first" row 2) |
| 4, and spares | Nut M3, nylon | Buy | on top of our PCB. Nylon: no metal on the board |
| 4 | Silicone grommet M3, 8.1 mm, for the ESC board's 4 mm holes | Comes with the ESC board | the maker's manual lists them for the stack; the shop's page says "hardware set" ([getfpv.com](https://www.getfpv.com/speedybee-60a-3-6s-blheli-s-4-in-1-esc-30x30.html), read 2026-12-31). Look when it is there |
| 4, and spares | Rubber damper for M3, about 7 mm high, **with a hole through it** | Buy | between the ESC board and our PCB; motor shaking disturbs the gyro. The stack's screw goes through it, so not the kind with a thread at each end. 7 mm also keeps our PCB's solder pins about 5 mm above the ESC board's heat sink |
| 2 | Standoff M2, 8 mm, and rubber damper M2, 7 mm, with screws | Buy | rear of the PCB, on the frame's two M2 holes: the PCB now sits 15 mm above the middle plate |
| 4 | Standoff M2.5, 8.5 mm, with screws | Buy | hold the A7Z on the PCB; the height must match the socket |
| 1 roll | Polyimide tape (Kapton), about 20 mm wide | Buy if not there | on the ESC board's heat sink, under our PCB's solder pins |
| 3 + spares | Tie straps, 2.5 mm wide, 100 mm long | Buy | two for the NeoPixel bar at the rear spacers, one over the Nano 20K, which has no screw holes. More for the wires |
| - | Double-sided foam tape, about 2 mm | Buy | between NeoPixel bar and spacer; under the 5 V regulator |
| 1 | Battery strap, about 20 x 250 mm, and a non-slip pad | Buy | battery on the top plate |
| 1 | Camera mount, TPU, printed | To design | on the two front spacers; the frame's own camera plates leave only about 20 mm |
| 4 | Landing legs | Decide | only if the battery goes under the frame. With the battery on top the quad stands on its bottom plate |

## Motors, ESC board, props, battery
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 4, and 1 spare | Motor, four of one kind: **EMAX ECO II 2207 2400KV** | Buy | chosen 2026-12-31. 3 to 4 cells, screw holes 16 x 16 mm for M3, M5 prop shaft, about 33.5 g without wires, about 43 A at the most on 4 cells (sellers' pages, which differ in details; no price was read from a shop's page; the maker: [emax-usa.com](https://shop.emax-usa.com/products/eco-ii-2207-brushless-motor-1700kv-1900kv-2400kv); no shop's stock was checked). The frame's slots take hole circles of 16 to about 19 mm ("Measure first"). Chosen for the lower KV of the two usual cheap ones: the other, T-Hobby Velox V2207 2550KV, draws more. Its wires: AWG 20, 115 or 120 mm (sellers differ). From the motor to the ESC board's pads about 90 mm are needed by the 3D drawing, so no wire is added |
| 16 | Screw M3 x 8 mm for the motors | Buy if not with the motors | four a motor, through the 6 mm arm. Not longer: a screw that is too long touches the winding (general knowledge). Whether the motor comes with screws and a prop nut was not checked |
| 1, and 1 spare | ESC board, four ESCs in one, in the stack: **SpeedyBee BLS 60A 30x30** | Buy | chosen 2026-12-31. The maker's manual ("F405 V4 BLS 60A 30x30 Stack User Manual V1.0", a copy read 2026-12-31): 60 A for each motor, 80 A for 10 s, 3 to 6 cells, 45.6 x 44 x 8 mm, holes 30.5 x 30.5 mm of 4 mm, 23.5 g, DShot300 and DShot600, BLHeli_S with the layout J-H-50 on the chip BB21, Bluejay with two-way DShot named by the maker, current output with scale 400, no ESC telemetry, 8-pin plug or solder pads. Price and stock: 61.49 USD and out of stock at [getfpv.com](https://www.getfpv.com/speedybee-60a-3-6s-blheli-s-4-in-1-esc-30x30.html) (read 2026-12-31); other shops list it, their pages were not opened. In the package there: the board, a 25 mm 8-pin cable, a capacitor 1000 uF 35 V, an XT60 cable of 100 mm, a hardware set. **Why this one**: it sits in the frame's own stack holes, so nothing hangs under the frame and no power wire crosses to the arms; its 60 A cover the motor's 43 A, also on 4 cells; it is an 8-bit board the maker still lists (its page marks the BLS 50A stack as discontinued), so neither our FPGA nor our ESC server has to change. **The FPGA and our software do not limit the choice of ESC** (owner, 2026-12-31: "we can always change it"). What another choice would cost in work: today the FPGA sends DShot600 only, its rate is three constants in `abstractx-fpga` `rtl/motor/asp_dshot_core.sv` and can become a register; the ESC server knows the SiLabs and Atmel bootloaders, not the 32-bit ones (`src/axfpga/esc.py`), so a BLHeli_32 or AM32 board would turn the motors but could not be read or flashed from Studio until that is written. **Flashing**: a write that fails costs nothing, the bootloader stays and it is written again (owner, 2026-12-31). The danger is firmware for another layout: it can burn an ESC when the motor runs, and here one burnt ESC ends the whole board. So read the layout from the board first (shops also name J-H-40), and write one of the four ESCs before the others. That is what the spare is for. If a shop has it, the SpeedyBee BLS 50A 30x30 does the same (50 A, 6.1 mm high, 13.8 g, same plug and pad order by its manual) |
| 1 | Capacitor 1000 uF, 35 V, low ESR | Comes with the ESC board (shop, maker) | at the battery pads: takes the voltage peaks of the ESCs. Its size is not in the manual; under the rear of our PCB about 13 mm are free ("Measure first" row 4) |
| 1 | Battery lead: XT60 with two wires, 100 mm | Comes with the ESC board (shop) | battery to the ESC board's two rear pads. Its wire size is not on the shop's page: look when it is there, AWG 12 is wanted |
| 16 | Props, 3 blades (owner, 2026-12-30): **HQProp 5x4x3 V1S** | Buy | 8 clockwise, 8 counter-clockwise: one set and three spares. 5 mm hole, for the motor's M5 shaft; about 4.7 g (shop). Not 5045 with 3 blades: a similar 2205 motor took 35.9 A with it at full throttle on 4 cells ([test](https://oscarliang.com/emax-rs2205s-2300kv-motors/)), and the new motor is larger. Not 5.1 inch: only about 5 mm are free to the PCB. The first hover plan still says 5030 first ([../docs/FIRST_HOVER.md](../docs/FIRST_HOVER.md)) |
| 2 | Battery 3S LiPo | Have | owner, 2026-12-31: two, "I think 40C". Capacity, age and the state of the cells are not known: check every cell before use. They come first because they are there. ESC board 3 to 6 cells (maker), regulator 6 to 38 V (Pololu), motor 3 to 4 cells (sellers). Their plug is not known: XT60, or an adapter |
| 1 | Battery 4S LiPo with XT60 | Decide, later | 4 cells at most: the motor's limit (sellers). Capacity after the weight is known |
| 1 | LiPo charger with balancing, and a way to read each cell | Buy if not there | the owner did not name one. A multimeter at the balance plug reads the cells |
| 2 | Motor Racerstar 2205S | Have, for the bench only | 2 to 4 cells, M3 screws (shop). KV: read it from the motor. Enough for tests with one or two motors, props off. Not for the aircraft: only two are there and the motor is no longer made (owner, 2026-12-31; shops listed it as sold out or with a few left, e.g. [getfpv.com](https://www.getfpv.com/racerstar-br2205s-2300kv-brushless-motor.html)) |
| ? | ESCs that are there: an older kind, model and number not known | Have, for the bench | owner, 2026-12-31: they have the BLHeli bootloader and worked with the Python ESC configurator. So they are the first real test of the ESC screens in Studio ([SPEC-FLIGHT-28]): one ESC, read only at first, props off. Not for the aircraft: probably fewer than four. **Open: how it is fed.** It needs battery voltage; proposed is one of the 3-cell batteries through the current limiter and an XT60 lead soldered to the ESC |
| 1 | Matek FCHUB-12S V2 | Have, not on the aircraft | owner, 2026-12-31: bought. Replaced in the plan by the ESC board and the regulator: its 55 mm do not fit between the frame's spacers (50.8 mm free, maker's drawing), so it had to hang under the frame, with legs, a cover and crossed motor signals. Matek's guide: 8 to 60 V in; 5 V 5 A; 12 V 4 A; 4 x 70 A; current sensor 440 A |

## 5 V
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Regulator from battery voltage to 5 V: **Pololu D24V50F5** | Buy | chosen 2026-12-31. [pololu.com](https://www.pololu.com/product/2851), read 2026-12-31: 6 to 38 V in, 5 V out, 5 A is the typical highest continuous current and heat limits it, its lowest input rises to about 6.2 V at 5 A, protected against a reversed input, switches off when too hot, 17.8 x 20.3 x 8.8 mm, 3 g, 32.95 USD, state "rationed", orders taken. It comes with a strip of 5 pins, straight and right angle; here the wires are soldered to it. **Why not the Matek BEC12S-PRO first** (5 A continuous, 9 A peak, 9 to 55 V; shop): its lowest input is 9 V, and an old 3-cell battery can sag to that when the throttle is pushed. Then the 5 V drops and the A7Z restarts in the air. With 4 cells or more the Matek is the other choice. **Open**: its place (drawn on the middle plate behind our PCB), its heat at 3 to 4 A ("Measure first" rows 1 and 8), and 38 V is its highest input: 6 cells full are 25.2 V |
| - | Silicone wire AWG 22, red and black | Buy if not there | battery pads of the ESC board to the regulator |
| - | Silicone wire AWG 20, red and black | Buy if not there | regulator to J9 of our PCB, twisted |
| - | Heat shrink, several sizes; one of about 25 mm for the regulator | Buy if not there | bare joints; the regulator has no case |
| 2 | Resistors for a battery voltage divider, 20k and 1k, 1 % | Decide, later | the ESC board's plug gives the full battery voltage, which must not reach our PCB. A divider in the cable, at the ESC board's end, gives 1/21 of it ([WIRING.md](WIRING.md), "Battery measurement") |

## Electronics
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Radxa Cubie A7Z v2, 2 GB, with the card it starts from | Have | 65 x 30 mm. Ran on the bench on 2026-12-30 |
| 1 | Heat sink for the A7Z | Decide | 57 °C at the most with all cores busy, on the bench, for 47 s (2026-12-30), without one. About 7 mm of height |
| 1 | Sipeed Tang Nano 20K | Have | 54.04 x 22.55 mm; design in its flash |
| 2 | IMU ICM-42688-P, breakout board | Have | owner, 2026-12-31: two generic boards, sold as "Imu 6Dof Accelerometer Gyroscope icm-42688 High Precision Nano Size Sensor Low Power SPI 6 axis Motion Tracking Breakout Board for Arduino or Raspberry"; pins 2.54 mm apart. One has its pins soldered and is in the breadboard: it ran on 2026-12-30. The other has no pins yet. Boards sold under such names differ in size and pin order: what to read from it is in [CARRIER_BOARD.md](CARRIER_BOARD.md), "To settle before drawing" |
| ? | IMU breakouts from another source, bigger | Have, not tested | owner, 2026-12-31: these are meant for our PCB, once they are shown to be real ("I need to test those to make sure they are not fake"). Number, chip, size and pin order: not known yet. **Which IMU board goes on our PCB is open** until then. The check itself is not written: identity register, self-test, noise at rest against the data sheet, sample rate |
| 1 | ADS1015 breakout | Have, not connected (owner) | battery voltage and current, later. Its place on the PCB is beside the IMU. Which board it is: not said |
| 1 | GPS (u-blox 8) with compass | Have | ran on 2026-12-30, on jumper wires |
| 1 | Cable for GPS and compass, 6 wires, about 200 mm, with a one-row plug of 2.54 mm at our PCB | Buy or make | from J4 at the front of the PCB to the mast at the rear. The plug at the GPS's end: as the module has it |
| 1 | Mast or mount for the GPS on the top plate | Decide | high and away from the power wires: current disturbs the compass |
| 1 | Camera Radxa 13M 214 (Sony IMX214) and its 150 mm cable | Have (owner's `cubie` project) | one, facing forward (owner). 32 x 32 mm, screw holes 28 x 28 mm, M2. For capturing video only, not for flying by it (owner), so 66 degrees across is enough. Ran on an A7Z v2 with the owner's other Linux image, not together with INAV |
| 4 | Screw M2 x 6 mm for the camera | Buy | camera to its printed mount |
| 1 | Receiver and transmitter | Decide | owner, 2026-12-31: the old ones are there ("all my parts are old, transmitter etc."); their models are not named. Six PWM wires work with today's FPGA. A serial receiver needs a new FPGA block |
| 1 | Cable to the receiver: 8 wires (5 V, ground, 6 signals), one-row plug of 2.54 mm at our PCB | Buy or make, after the receiver is known | the receiver's end: single contacts or 3-pin servo plugs |
| 1 | NeoPixel bar, 8 LEDs (WS2812), about 51 x 10 mm | Decide | across the rear, facing back, tied to the two rear spacers. Up to 60 mA for each LED at full white (general knowledge): 0.5 A |
| 1 | Cable to the NeoPixel bar, 3 wires, about 120 mm, 1 x 3 plug of 2.54 mm | Buy or make | soldered to the bar |

## Top board (one PCB)
| Qty | Part | State |
| :--- | :--- | :--- |
| 1 | PCB, 4 layers | to be drawn |
| 1 | U1 74LVC245, 3.3 V, SO-20 | Buy |
| 1 | U2 74AHCT1G125, 5 V, SOT-23-5 | Buy |
| 1 | D1 TVS diode, 5 V type (SMBJ5.0A or similar) | Buy |
| 1 | C1 at J9 | value after row M13; plan 470 uF, 10 V, low ESR |
| 6 | 100 nF at U1, U2 and the 3.3 V and 5 V connectors | Buy |
| 10 | 10k, 0805: 4 at the motor signals, 6 at the RC inputs | Buy |
| 3 | 33 ohm, 0805: clock and data of the link | Buy |
| 1 | 330 ohm, 0805: LED data, after U2 (proposed) | Buy |
| 1 | 0 ohm, 1206, or a wire link: the A7Z's 5 V net to J9 | Buy |
| 1 + 2 | Sockets 2.54 mm: 2 x 20 for the A7Z, 1 x 20 twice for the Nano | Buy |
| 2 strips | Pin header 2.54 mm, one row, **right angle**, 40 pins, to cut: J4 (6, or 7), J6 (8, or 9), J7 (3), J10 (3) | Buy (owner, 2026-12-31: one row, right angle). 7 and 9: ground at both ends, proposed in [CARRIER_BOARD.md](CARRIER_BOARD.md) |
| 1 set | Plug housings 2.54 mm, one row, with crimp contacts: 1 x 3 (2), 1 x 6 or 1 x 7, 1 x 8 or 1 x 9; or ready cables | Buy |
| 1 | JST-SH 1.0 mm socket, 8 pins, for J5 | Buy. The kind, lying or standing, after the cable is tried on the real ESC board |
| 1 | Cable JST-SH 1.0 mm, 8 wires, a plug at each end, about 75 mm | Buy. The 25 mm cable of the ESC board is too short: about 50 mm by the 3D drawing |
| 1 | JST-XH, 2 pins, with plug (J9, bench only) | Buy |

## Tools and test gear
| Qty | Part | State | Why |
| :--- | :--- | :--- | :--- |
| 1 | **Current limiter ("smoke stopper") with XT60** | **Buy first** | a wiring fault then costs nothing |
| 1 | USB-C power meter, in line | Buy | owner, 2026-12-31; there is no bench supply that shows current. Shows volts and amps, range of 5 A or more, keeps the highest current seen. For "Measure first" row 1. A plain USB-C supply gives 3 A at the most at 5 V (general knowledge, not checked): the supply and its cable must be able to give more, or the reading ends at what the supply can give |
| 1 | USB-C breakout to screw terminals or bare wires | Buy | so that the same USB supply, through the meter, feeds J9 for the first power-on of the top board: 5 V through the header pins as in the aircraft, without battery and regulator |
| 1 | Multimeter | Buy if not there | the owner did not name one. Every first power-on starts with it; it also reads the battery's cells and which wire of the 8-pin cable goes where |
| 1 | Soldering iron of 60 W or more, solder, flux | Buy if not there | the owner did not name one. The battery pads and thick wire take much heat |
| 1 set | Hex drivers 1.5, 2 and 2.5 mm; 8 mm wrench for the prop nuts | Buy if not there | |
| 1 | Thread lock, medium (blue) | Buy if not there | motor screws (general practice) |
| 1 | Scope or logic analyser | **Decide: still open** | rows M3, M12 and M13 can not be judged without one |
| 1 | Flight controller that runs INAV | Decide | the first hover plan wants the airframe flown with a normal one before ours |

## Measure first
| | What | Needed for |
| :--- | :--- | :--- |
| 1 | A7Z: current at 5 V, all cores and video running | is the regulator enough. Owner's estimate, 2026-12-31: 3 A for the A7Z, not measured. With it the sum is about 3.9 A: Tang Nano 20K about 0.2 A, GPS about 0.1 A, receiver about 0.1 A, NeoPixel bar up to about 0.5 A at full white (these four: general knowledge, not measured). The regulator gives about 5 A and less when hot. At 4 A for the A7Z the sum is about 4.9 A: no room left, and then the A7Z gets a regulator of its own ([CARRIER_BOARD.md](CARRIER_BOARD.md), J9). Measured with the USB-C power meter. **Open until it is measured** |
| 2 | Frame: where the stack's four screws come up, and how long they must be | in the outlines taken from the maker's drawing the bottom plate and the arms have 3 mm holes at 30.5 x 30.5 mm; the plate above the arms shows none there. Our plan and the 3D drawing put the stack on that plate. Look at the real frame |
| 3 | Frame: height from the middle plate to the top plate; height of ESC board, socket, A7Z and heat sink | 42 mm with 20 mm extensions against about 35 mm of boards. All heights of parts are estimates or makers' values |
| 4 | Rear bay under our PCB: capacitor, battery lead and the two M2 posts together | 15 mm from the middle plate to the PCB, less about 2 mm of solder pins. A capacitor of this value is about 13 mm thick (general size, not the maker's). The posts are 20 mm apart |
| 5 | Frame: our PCB's rear corners to the rear props | about 5 mm by the drawing, sideways. The PCB now lies about 4 mm under the props' height, the Nano 20K at it |
| 6 | Motor: distance of its screw holes | the frame, from the maker's drawing (not measured): four slots for M3, their middles 8.7 mm from the motor's middle, 4.5 mm long, so hole circles of 16 to about 19 mm fit. The new motor: 16 x 16 mm (sellers) |
| 7 | ESC board: the 8-pin cable, wire by wire with the multimeter; the length it needs | which contact of J5 gets ground and which the battery voltage depends on the cable and on how J5 lies. Before our PCB is ordered |
| 8 | ESC board: highest voltage at its current output. Regulator: its heat at the measured current; the compass with the load on and off | the ADS1015 takes 3.3 V at the most. The regulator is drawn under the GPS mast |

## To order
Only the rows that say "buy". Rows that say "buy if not there" and "decide" are not here.

**FPV shop**
* 1 TBS Source One V6, 5 inch, and 2 to 4 spare arms for the V6
* 5 motors EMAX ECO II 2207 2400KV (4 and 1 spare)
* 2 ESC boards SpeedyBee BLS 60A 30x30 (1 and 1 spare)
* 16 props HQProp 5x4x3 V1S: 8 clockwise, 8 counter-clockwise
* 1 current limiter ("smoke stopper") with XT60: first
* 1 battery strap, about 20 x 250 mm, with a non-slip pad
* 1 cable JST-SH 1.0 mm, 8 wires, a plug at each end, about 75 mm
* 4 and spares: rubber dampers for M3, 7 mm, with a hole through
* 2 rubber dampers M2, 7 mm

**Electronics distributor**
* 1 Pololu D24V50F5, 5 V regulator (Pololu or one of its distributors)
* 1 each: 74LVC245 (SO-20), 74AHCT1G125 (SOT-23-5), TVS diode SMBJ5.0A
* 6 capacitors 100 nF; 10 resistors 10k, 3 of 33 ohm, 1 of 330 ohm, 1 of 0 ohm
* Sockets 2.54 mm: one 2 x 20, two 1 x 20
* 2 strips pin header 2.54 mm, one row, right angle, 40 pins
* Plug housings 2.54 mm, one row, with crimp contacts: two 1 x 3, one 1 x 6 or 1 x 7, one 1 x 8 or 1 x 9; or ready cables
* 1 JST-SH 1.0 mm socket, 8 pins; 1 JST-XH with plug, 2 pins
* 1 USB-C power meter, 5 A or more, that keeps the highest current
* 1 USB-C breakout to screw terminals

**General (screws, small parts)**
* 8 spacer extensions M3, 20 mm, inside and outside thread
* 4 and spares: screws M3 x 35 mm; nuts M3, nylon
* 2 standoffs M2, 8 mm, with screws; 4 standoffs M2.5, 8.5 mm, with screws
* 4 screws M2 x 6 mm
* Tie straps 2.5 x 100 mm; double-sided foam tape, about 2 mm

**After a look at what is there**: screws M3 x 8 mm for the motors, wire AWG 20 and AWG 22, heat shrink, polyimide tape, multimeter, soldering iron and solder, hex drivers, thread lock, LiPo charger, the three cables to GPS, receiver and LED bar.
**The PCB** is ordered after it is drawn and checked on the real frame and ESC board ([README.md](README.md)).
