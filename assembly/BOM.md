# Parts list
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: one list of parts. -->

State on 2026-12-30. **Have**: named by the owner or seen on the bench. **Buy**, **Decide**: not there. Prices were not looked up.
Values marked "shop" come from sellers' pages and were not measured.

## Aircraft
| Qty | Part | State | Facts |
| :--- | :--- | :--- | :--- |
| 1 | Frame, 5 inch, 30.5 x 30.5 mm holes | Buy | **TBS Source One V6, 5 inch** (owner, 2026-12-30: spare parts are easier to get than for the V5), 240 mm. The maker's drawing: [github.com/tbs-trappy/source_one](https://github.com/tbs-trappy/source_one/tree/232ccff), GPL-3.0. Sold by [TBS](https://www.team-blacksheep.com/product/tbs-source-one-v6-5inch) and many shops |
| 2 to 4 | Spare arms for the V6 | Buy with the frame | arms break; sold in packs of two (maker's drawing). V5 arms do not fit (shop) |
| 8 | Spacer extension M3, **10 mm**, inside and outside thread | Buy with the frame | as sold it has 22 mm above the middle plate; our boards need about 20 mm, 27 mm with a heat sink, and the camera about 35 mm at the front |
| 4 | Standoff M2.5, 8.5 mm, with screws | Buy | hold the A7Z on the PCB; the height must match the socket |
| 2 | Rubber damper M2, 7 mm | Buy | rear of the PCB |
| 2 | Motor Racerstar 2205S | Have, for the bench only | 2 to 4 cells, M3 screws (shop). KV: read it from the motor. Enough for the tests with one or two motors, props off. Not for the aircraft: only two are there and the motor is no longer made (owner, 2026-12-31; on 2026-12-31 the shops found listed it as sold out or with a few left, e.g. [getfpv.com](https://www.getfpv.com/racerstar-br2205s-2300kv-brushless-motor.html)) |
| 4, and 1 spare | Motor for the aircraft, four of one kind: **EMAX ECO II 2207 2400KV** proposed | Decide, then buy | 4 cells, about 16 USD each ([oscarliang.com](https://oscarliang.com/best-5-inch-fpv-drone-parts/), 2026; no shop's stock was checked). Chosen for the lower KV of the two usual cheap ones: the other, T-Hobby Velox V2207 2550KV, draws more. **Open before buying**: its full-throttle current with our props against the ESCs' limit, which is unknown until the ESC model is read; its screw holes against the frame's arm (general knowledge: 16 x 16 mm, M3; not checked) |
| 1, and 1 spare | ESC board, four in one, in the frame's 30.5 mm stack under our PCB: **SpeedyBee BLS 50A 30x30** proposed | Decide, then buy | owner, 2026-12-31: the ESCs that are there are an older kind and probably fewer than four; which kind is best for the frame was left to be worked out. From the frame's drawing: single ESCs of 13 x 28.5 mm only just fit its arms (see "Measure first"), and a power board of 55 mm does not fit between the spacers, which is why the FCHUB had to go under the frame with legs and a cover. This board is 45.6 x 44 mm on 30.5 mm holes, 6.1 mm high, 13.8 g, 3 to 6 cells, 50 A for each motor, chip BB21 with BLHeli_S, DShot600, current output, 35 to 46 USD (shops; nothing measured, stock not checked). It has to be an 8-bit BLHeli_S board: the FPGA sends DShot600 only, and `abstractx-fpga`'s ESC server knows the SiLabs and Atmel bootloaders, not the 32-bit ones (`src/axfpga/esc.py`), so no BLHeli_32 and no AM32. **Costs**: our PCB sits about 5 mm higher (estimate), a 5 V regulator is needed, the ESCs' heat is under our PCB, and a failed flash of one of its four chips stops the whole board |
| 2 | ESC, single, BLHeli_S with the chip EFM8BB21 | Decide, then buy | for the bench only: the first read and the first Bluejay flash through the FPGA are tried on these, not on the aircraft's board. Sold in packs of two, e.g. [amazon.com](https://www.amazon.com/clp/B0F8P985VQ) (shop, not checked) |
| 1 | 5 V regulator from the battery, 5 A or more | Decide | only with the four-in-one board: it passes on battery voltage and has no 5 V. Which one, and where it sits, is open. Battery voltage still never reaches our PCB |
| ? | ESCs that are there: older kind, model and number not known | Have, for the bench if they can be read | owner, 2026-12-31. Not for the aircraft |
| 1 | Matek FCHUB-12S V2 | Have | Matek's guide: 8 to 60 V in; 5 V 5 A; 12 V 4 A; 4 x 70 A; current sensor 440 A. 50 x 55 mm, 21 g (shop). **Not used if the four-in-one board is chosen**; it stays the plan until the owner agrees |
| 16 | Props, 3 blades (owner, 2026-12-30): **HQProp 5x4x3 V1S** proposed | Buy | 8 clockwise, 8 counter-clockwise: one set and three spares. 5 mm hole, about 4.7 g (shop). Not 5045 with 3 blades: a similar 2205 motor took 35.9 A at full throttle on 4 cells ([test](https://oscarliang.com/emax-rs2205s-2300kv-motors/)), our ESCs are 30 A. Not 5.1 inch: only about 5 mm are free to the PCB. The first hover plan still says 5030 first ([../docs/FIRST_HOVER.md](../docs/FIRST_HOVER.md)) |
| 1 | Battery 4S LiPo with XT60 | Decide | **4 cells at most**: ESCs and motors. Capacity after the weight is known |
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
| 1 | Scope or logic analyser | Decide | rows M3, M12 and M13 can not be judged without one |

## Measure first
| | What | Needed for |
| :--- | :--- | :--- |
| 1 | FCHUB: hole distance and outline | Matek's drawing fits 30.5 mm and 50 x 54.5 mm, by its proportions. **50 mm is wide for a 5 inch frame**: its spacers may be in the way |
| 2 | Frame: free width and length between the spacers, height | the FCHUB (50 x 55 mm), the A7Z (30 mm wide) |
| 3 | ESC: length and width; width of the frame's arm | arm, from the maker's drawing (not measured): 15.7 mm wide at 42 mm from the frame's middle, 14.3 at 54, 12.6 at 72, 11.1 at 90. A single ESC of 13 x 28.5 mm (shop) lies fully on it only between about 40 and 68 mm |
| 4 | Motor: distance of its screw holes | the frame, from the maker's drawing (not measured): four slots for M3, their middles 8.7 mm from the motor's middle, 4.5 mm long, so hole circles of 16 to about 19 mm fit. The Racerstar was expected at 16 x 19 mm, not confirmed; the proposed motor's holes: read them from its data sheet |
| 5 | A7Z: current at 5 V, all cores and video running | is 5 A enough for all |
