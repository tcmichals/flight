# Parts list
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: one list of parts. -->

State on 2026-12-31. **Have**: named by the owner or seen on the bench. **Buy**, **Decide**: not there. Prices were not looked up, except where a row names one.
Values marked "shop" or "sellers" come from sellers' pages and were not measured.
Frame, motors, props and ESCs were chosen on 2026-12-31 by the assistant, on the owner's order ("figure out the best frame, motors, props and ESC"); each row says why. The power board is the owner's: the Matek FCHUB-12S V2 is bought and must be used (2026-12-31).

## Aircraft
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Frame, 5 inch, 30.5 x 30.5 mm holes | Buy | **TBS Source One V6, 5 inch** (owner, 2026-12-30: spare parts are easier to get than for the V5), 240 mm. The maker's drawing: [github.com/tbs-trappy/source_one](https://github.com/tbs-trappy/source_one/tree/232ccff), GPL-3.0. Sold by [TBS](https://www.team-blacksheep.com/product/tbs-source-one-v6-5inch) and many shops. **It stays** (2026-12-31, a better one was looked for). Our PCB is 70 mm wide, and 5 inch frames have a body of about 50 mm (general knowledge; this one: 48.5 mm by its drawing), so another 5 inch frame does not end the overhang. The roomy development frame looked at, Holybro X500 V2 (500 mm, body 144 x 144 mm, 329 USD with motors and ESCs at the maker; whether its 20 A BLHeli_S ESCs take DShot600 was not found), does not go with [../docs/FIRST_HOVER.md](../docs/FIRST_HOVER.md): 5 inch props, INAV's default tune made for this size, goal 5. And this frame's drawing is open: our PCB's holes and the 3D drawing are built on it |
| 2 to 4 | Spare arms for the V6 | Buy with the frame | arms break; sold in packs of two (maker's drawing). V5 arms do not fit (shop) |
| 8 | Spacer extension M3, **10 mm**, inside and outside thread | Buy with the frame | as sold it has 22 mm above the middle plate; our boards need about 20 mm, 27 mm with a heat sink, and the camera about 35 mm at the front |
| 4 | Standoff M2.5, 8.5 mm, with screws | Buy | hold the A7Z on the PCB; the height must match the socket |
| 2 | Rubber damper M2, 7 mm | Buy | rear of the PCB |
| 2 | Motor Racerstar 2205S | Have, for the bench only | 2 to 4 cells, M3 screws (shop). KV: read it from the motor. Enough for the tests with one or two motors, props off. Not for the aircraft: only two are there and the motor is no longer made (owner, 2026-12-31; on 2026-12-31 the shops found listed it as sold out or with a few left, e.g. [getfpv.com](https://www.getfpv.com/racerstar-br2205s-2300kv-brushless-motor.html)) |
| 4, and 1 spare | Motor for the aircraft, four of one kind: **EMAX ECO II 2207 2400KV** | Buy | chosen 2026-12-31. 3 to 4 cells, screw holes 16 x 16 mm for M3, M5 prop shaft, about 33.5 g without wires, about 43 A at the most on 4 cells, about 16 USD (sellers' pages, which differ in details; the maker: [emax-usa.com](https://shop.emax-usa.com/products/eco-ii-2207-brushless-motor-1700kv-1900kv-2400kv); no shop's stock was checked). The frame's slots take hole circles of 16 to about 19 mm ("Measure first"). Chosen for the lower KV of the two usual cheap ones: the other, T-Hobby Velox V2207 2550KV, draws more. **Its 43 A are more than the ESCs' 35 A.** So the first flights are on the owner's 3-cell batteries, where the peak is lower (not measured), and before 4 cells either a throttle limit in INAV or the 45 A ESC |
| 4, and 2 spare | ESC, single, one on each arm: **BLHeli_S with the chip EFM8BB21, 2 to 6 cells, DShot600, 35 A, 13 x 28.5 mm** | Buy | chosen 2026-12-31. Sold under several names, e.g. [amazon.com](https://www.amazon.com/BLHeli_S-DSHOT600-options-EFM8BB21F16G-13%C3%9728-5mm/dp/B0HS7KBT8T), and in packs of two, e.g. [amazon.com](https://www.amazon.com/clp/B0F8P985VQ) (shops; who makes them and stock were not checked). **The FPGA and our software do not limit the choice of ESC** (owner, 2026-12-31: "we can always change it"). What a choice would cost in work: today the FPGA sends DShot600 only, its rate is three constants in `abstractx-fpga` `rtl/motor/asp_dshot_core.sv` and can become a register; the ESC server knows the SiLabs and Atmel bootloaders, not the 32-bit ones (`src/axfpga/esc.py`), so a BLHeli_32 or AM32 ESC would turn the motors but could not be read or flashed from Studio until that is written. This kind needs neither change, and Bluejay is made for its chip (its README). On the arm it lies fully only between about 40 and 68 mm from the frame's middle ("Measure first"). The 45 A kind of the first listing only if its width fits the arm: its size was not found. One spare is for the first Bluejay flash. **Looked at and dropped, 2026-12-31**: a four-in-one board in the stack (SpeedyBee BLS 50A 30x30). The owner's FCHUB must be used, and beside it such a board would be a second power board |
| ? | ESCs that are there: an older kind, model and number not known | Have, for the bench | owner, 2026-12-31: they have the BLHeli bootloader and worked with the Python ESC configurator. So they are the first real test of the ESC screens in Studio ([SPEC-FLIGHT-28]): one ESC, read only at first, props off. Not for the aircraft: probably fewer than four |
| 1 | Matek FCHUB-12S V2 | Have | owner, 2026-12-31: bought, and it must be used. Matek's guide: 8 to 60 V in; 5 V 5 A; 12 V 4 A; 4 x 70 A; current sensor 440 A. 50 x 55 mm, 21 g (shop) |
| 16 | Props, 3 blades (owner, 2026-12-30): **HQProp 5x4x3 V1S** | Buy | 8 clockwise, 8 counter-clockwise: one set and three spares. 5 mm hole, for the motor's M5 shaft; about 4.7 g (shop). Not 5045 with 3 blades: a similar 2205 motor took 35.9 A with it at full throttle on 4 cells ([test](https://oscarliang.com/emax-rs2205s-2300kv-motors/)), the new ESCs are 35 A and the new motor is larger. Not 5.1 inch: only about 5 mm are free to the PCB. The first hover plan still says 5030 first ([../docs/FIRST_HOVER.md](../docs/FIRST_HOVER.md)) |
| 2 | Battery 3S LiPo | Have | owner, 2026-12-31: two, "I think 40C". Capacity, age and the state of the cells are not known: check every cell before use. Enough for the bench and the first hovers if the cells are good: FCHUB 8 to 60 V (Matek's guide), ESCs 2 to 6 cells (shop), motor 3 to 4 cells (sellers). Its plug: XT60, or an adapter |
| 1 | Battery 4S LiPo with XT60 | Decide, later | **4 cells at most: the motor's limit** (sellers). Before it, the motor's 43 A against the ESCs' 35 A has to be settled, see the motor's row. Capacity after the weight is known |
| 3 + spares | Tie straps, 2.5 mm wide, 100 mm long | Buy | two for the NeoPixel bar at the rear spacers, one over the Nano 20K, which has no screw holes |
| - | Double-sided foam tape, about 2 mm | Buy | between bar and spacer: no sliding, no contact with the metal |
| 1 | Battery strap, non-slip pad | Buy | |

## Electronics
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Radxa Cubie A7Z v2, 2 GB | Have | 65 x 30 mm |
| 1 | Heat sink for the A7Z | Decide | 57 °C at the most with all cores busy, on the bench, for 47 s (2026-12-30) |
| 1 | Sipeed Tang Nano 20K | Have | 54.04 x 22.55 mm; design in its flash |
| 1 | IMU ICM-42688-P | Have, as a breakout | ran on 2026-12-30. On the PCB itself, no cable (owner) |
| 1 | Camera Radxa 13M 214 (Sony IMX214) and its 150 mm cable | Have (owner's `cubie` project) | one, facing forward (owner). 32 x 32 mm, screw holes 28 x 28 mm, M2. For capturing video only, not for flying by it (owner), so 66 degrees across is enough. Ran on an A7Z v2 with the owner's other Linux image, not together with INAV |
| 1 | Camera mount, TPU, printed | To design | on the two front spacers; the frame's own camera plates leave only about 20 mm |
| 1 | GPS (u-blox 8) with compass | Have | ran on 2026-12-30 |
| 1 | ADS1015 breakout | Have, not connected (owner) | battery voltage and current, later. Its place on the PCB is beside the IMU |
| 1 | Receiver and transmitter | **Decide** | six PWM wires work with today's FPGA. A serial receiver needs a new FPGA block |
| 1 | NeoPixel bar, 8 LEDs (WS2812), about 51 x 10 mm | Decide | across the rear, facing back, tied to the two rear spacers. Up to 60 mA for each LED at full white (general knowledge): 0.5 A |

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
| 1 + 2 | Sockets 2.54 mm: 2 x 20 for the A7Z, 1 x 20 twice for the Nano | Buy |
| 1 | JST-SH 1.0 mm, 8 pins (J5), and its cable | Buy |
| 1 | JST-GH, 6 pins (J4) | Buy |
| 1 each | JST-XH, 2 and 3 pins (J9, J7) | Buy |
| 1 | Pins 2.54 mm: 3 x 6 (J6), 1 x 3 (J10) | Buy |

## Wire, protection and tools
| Qty | Part | State | Why |
| :--- | :--- | :--- | :--- |
| 1 | XT60 with wire AWG 12 | Buy | battery to FCHUB |
| - | Silicone wire AWG 16, red and black | Buy | FCHUB to each ESC |
| - | Silicone wire AWG 20, red and black | Buy | 5 V to the top board |
| 1 | Capacitor 1000 uF, 35 V, low ESR | Buy | at the battery pads: takes the voltage peaks of the ESCs |
| 4 | Landing legs, higher than the FCHUB with its wires | Decide | the FCHUB is under the frame (owner, 2026-12-30) |
| 1 | Cover under the FCHUB, plastic | Decide | bare battery pads face the ground. Not carbon: it conducts |
| 4 | M3 rubber dampers, about 7 mm high, and spares | Buy | top board; motor shaking disturbs the gyro |
| 1 set | M3 screws and spacers, nylon at the boards | Buy | length after the frame |
| 1 | **Current limiter ("smoke stopper") with XT60** | **Buy first** | a wiring fault then costs nothing |
| 1 | Flight controller that runs INAV | Decide | the first hover plan wants the airframe flown with a normal one before ours |
| 1 | USB-C power meter, in line | Buy | owner, 2026-12-31; there is no bench supply that shows current. Shows volts and amps, range of 5 A or more, keeps the highest current seen. For "Measure first" row 5. A plain USB-C supply gives 3 A at the most at 5 V (general knowledge, not checked): the supply and its cable must be able to give more, or the reading ends at what the supply can give |
| 1 | USB-C breakout to screw terminals or bare wires | Buy | so that the same USB supply, through the meter, feeds J9 for the first power-on of the top board: 5 V through the header pins as in the aircraft, without battery and FCHUB |
| 1 | Scope or logic analyser | Decide | rows M3, M12 and M13 can not be judged without one |

## Measure first
| | What | Needed for |
| :--- | :--- | :--- |
| 1 | FCHUB: hole distance and outline | Matek's drawing fits 30.5 mm and 50 x 54.5 mm, by its proportions. **50 mm is wide for a 5 inch frame**: its spacers may be in the way |
| 2 | Frame: free width and length between the spacers, height | the FCHUB (50 x 55 mm), the A7Z (30 mm wide) |
| 3 | ESC: length and width; width of the frame's arm | arm, from the maker's drawing (not measured): 15.7 mm wide at 42 mm from the frame's middle, 14.3 at 54, 12.6 at 72, 11.1 at 90. A single ESC of 13 x 28.5 mm (shop) lies fully on it only between about 40 and 68 mm; the 3D drawing has it there since 2026-12-31 (before: at 72 mm, where it stood over the edge) |
| 4 | Motor: distance of its screw holes | the frame, from the maker's drawing (not measured): four slots for M3, their middles 8.7 mm from the motor's middle, 4.5 mm long, so hole circles of 16 to about 19 mm fit. The new motor: 16 x 16 mm (sellers). The Racerstar was expected at 16 x 19 mm, not confirmed |
| 5 | A7Z: current at 5 V, all cores and video running | is 5 A enough for all. Owner's estimate, 2026-12-31: 3 A for the A7Z, not measured. With it the sum is about 3.9 A of the FCHUB's 5 A: Tang Nano 20K about 0.2 A, GPS about 0.1 A, receiver about 0.1 A, NeoPixel bar up to about 0.5 A at full white (these four: general knowledge, not measured). At 4 A for the A7Z the sum is about 4.9 A: no room left, and then the A7Z gets a regulator of its own ([CARRIER_BOARD.md](CARRIER_BOARD.md), J9). Measured with the USB-C power meter of the list above. **Open until it is measured** |
