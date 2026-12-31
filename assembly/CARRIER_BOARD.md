# Carrier board for the quad (proposal, 2026-12-30)
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: the top board. -->

Replaces the jumper wires (risk 4 in [FIRST_HOVER.md](../docs/FIRST_HOVER.md), row D10 in [FLIGHT_READY.md](../docs/FLIGHT_READY.md)). Nothing here is drawn or built.
Pins: `AbstractX/docs/tier3_targets/hardware/CUBIE_A7Z_E902_WIRING.md` and `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md` [SPEC-TN20K-04];
if this page differs, those are right. IMU, GPS, compass and FPGA link ran with these pins on 2026-12-30. Motors, RC inputs and LEDs did not run that day.

## Idea: cheap because it holds bought modules
* The board has sockets, connectors and a few small parts. No BGA, no fine pitch, all of it can be soldered by hand.
* A7Z (65 x 30 mm) and Tang Nano 20K (54.04 x 22.55 mm) both plugged in on the upper side, one behind the other. Size and holes: below, "Mounting holes".
* 4 layers, with a whole ground layer: the 10 MHz link failed on the bench without a good ground.
* Motor current never crosses this board. It stays on the FCHUB-12S and the ESCs.

## The stack (owner, 2026-12-30)
From top to bottom:
1. A7Z, plugged into our PCB.
2. Our PCB: IMU, Nano 20K, all connectors, all on its upper side. One PCB of our own, no second one.
3. Rubber dampers.
4. Frame. The 8-pin motor cable and the two 5 V wires pass through it.
5. Matek FCHUB-12S, under the frame: battery and ESCs.

* The FCHUB does not share the space above the frame, so only its 50 x 55 mm and holes have to fit, not its height.
* It is the lowest part and has bare battery pads: it needs **landing legs and a cover that does not conduct**.
* **Open**: where the battery goes (on top, or under the cover).
* In 3D, with every wire: [3d/index.html](3d/index.html), open it in a browser (it loads its 3D library from the internet).

## Fit in the TBS Source One V6 (from the maker's drawing, not measured on a frame)
| | |
| :--- | :--- |
| Free length between the spacers, front to rear | 55.8 mm between their middles, about 50.8 mm free |
| Our PCB, 70 mm wide and 77.5 mm long | flat, the spacers go through two holes. 3.4 mm to the front spacers, about 5 mm from its rear corners to the props |
| Height above the middle plate | 22 mm as sold, 32 mm with 10 mm extensions |
| Our stack above the middle plate | about 20 mm, about 27 mm with a heat sink: damper 7, PCB 1.6, socket 8.5, A7Z with parts about 3. The heights of the parts are estimates |
| FCHUB under the frame | its 30.5 x 30.5 mm holes meet the frame's |

* **Flat, everything on the upper side** (owner: a stack with the Nano is too high): A7Z across the middle, Nano 20K across the rear, IMU and ADC on the board under the A7Z. The Nano under the PCB was 8 mm higher.
* The PCB stands out about 11 mm on each side of the frame's plate. In a crash it is less protected there.
* **5 mm to the rear props is little**: measure it on the real frame, with the PCB pushed aside on its dampers, before the PCB is ordered.
* The IMU's axes are turned with the board. Set and check the alignment again (roll, pitch, yaw by hand) before the first flight.

### Mounting holes
Measured from the middle of the frame's 30.5 mm pattern, seen from above: right is +, front is +.
| Holes | Right, front (mm) | For |
| :--- | :--- | :--- |
| 4 x M3, 3.2 mm | ±15.25, ±15.25 | PCB to the frame, through rubber dampers |
| 2 x M2, 2.2 mm | ±10, -43.5 | rear of the PCB to the frame's 20 mm holes |
| 2 x 8 mm, no copper | ±14.6, -27.9 | the frame's spacers go through |
| 4 x M2.5, 2.7 mm | ±29, +14 and ±29, -9 | A7Z on standoffs, 58 x 23 mm |

* Outline: 70 mm wide from +22 to -21, narrowing to 56 mm at -25, end at -55.5.
* The A7Z's middle is 2.5 mm in front of the frame's, so that its socket leaves the M3 screws free. Order: PCB to the frame first, then the A7Z.
* The Nano 20K has no screw holes (owner, 2026-12-30). A tie strap holds it: through a slot of 3.6 x 1.6 mm in the PCB (0, -30.4), over the Nano, around the PCB's rear edge. Soldering its pins is lower and stronger, but final.
* Holes of the A7Z: from the owner's stereo mount drawing in `cubie`. Holes of the frame: from the maker's drawing.

### Where the connectors are
| Place | Connectors |
| :--- | :--- |
| Front | J5 (motor signals, left), U1, J6 (receiver, right, pins lying flat). The A7Z's USB-C sockets and its camera cable come out here too |
| Between A7Z and Nano, left to right | J9 (5 V) with D1 and C1, J7 (NeoPixel bar), U2, J4 (GPS, compass), J10 (console) |

### Camera
* One, facing forward, for capturing video only, not for flying by it (owner, 2026-12-30). Radxa 13M 214, 32 x 32 mm, straight to the A7Z's socket J7 on its lower side with the 150 mm cable; nothing of it goes through our PCB.
* The frame's camera plates leave about 20 mm between them, so it gets a printed mount on the two front spacers.
* **Not done**: the camera in the Linux image that runs INAV, and its load and heat next to the control loop.

## Two boards, one of them bought
| | Top board | Bottom board |
| :--- | :--- | :--- |
| Which | this PCB | Matek FCHUB-12S V2 (owner's part, 2026-12-30) |
| Job | electronics (owner) | mounts to the quad, battery, 5 V, plug to the ESCs |
| Holds | A7Z, Nano 20K, IMU; GPS, LED and receiver connectors | battery pads, 5 V converter, current sensor, four corners for the ESCs |
| Between them | 4 spacers with rubber dampers; one 8-pin cable with the motor signals; two wires for 5 V | |

* The FCHUB already takes the four motor signals from an 8-pin plug to its corners. So a second PCB of our own is not needed, **if its 50 x 55 mm fit the frame**.
* The IMU goes near the middle of the quad, on the top board behind the dampers, away from the motor and battery wires.
* A cable, not a stiff plug between the boards: a plug would pass the shaking around the dampers.
* Size of the top board: 70 x 77.5 mm, for the chosen frame. Another frame, another size.
* A four-in-one ESC board in the stack was looked at on 2026-12-31 and dropped: the owner's FCHUB must be used ([BOM.md](BOM.md), the ESC's row). The FCHUB's 55 mm do not fit between the frame's spacers (50.8 mm free), so it stays under the frame.
* Motors, ESCs and the way the battery is wired: [WIRING.md](WIRING.md). Parts: [BOM.md](BOM.md).

## Connectors
| | To | Pins |
| :--- | :--- | :--- |
| J1 | A7Z, 2 x 20 socket, 2.54 mm | see the nets |
| J2 | Nano 20K, two rows of sockets | see the nets |
| J3 | IMU ICM-42688-P, soldered to the PCB: no plug, no cable (owner, 2026-12-30) | 3.3 V, GND, SCLK, MOSI, MISO, CS, INT1 |
| J4 | GPS and compass, 6 pins | 5 V, GND, TX, RX, SDA, SCL |
| J5 | FCHUB, 8 pins | S4, S3, S2, S1, free, current, GND, **free**: the FCHUB's last pin carries 12 V or battery voltage |
| J6 | Receiver, 6 PWM channels | 5 V, GND, 6 signals |
| J7 | NeoPixel bar, 3 pins | 5 V, GND, data |
| J8 | ADS1015 board, its place on the PCB beside the IMU; left empty at first. **Its battery input needs a divider**: more than 3.3 V destroys it | 3.3 V, GND, SDA, SCL, battery voltage, current |
| J9 | 5 V in | 5 V, GND. The A7Z's 5 V (header 2 and 4) is a net of its own up to J9, joined there by a link or a 0 ohm part: if the A7Z measures near 4 A it gets a regulator of its own, and only the link changes |
| J10 | A7Z console, 3 pins | GND, TX, RX |

Proposed types, all with a lock or soldered, because this board shakes:
| | Type | Why |
| :--- | :--- | :--- |
| J9, 5 V in | JST-XH, 2 pins, and two large solder pads beside it | 3 A a contact, and the budget is about 3.9 A ([WIRING.md](WIRING.md), "Power"): **in the aircraft the FCHUB's 5 V wires are soldered to the pads**; the plug is for the bench. **Not XT30**: that is a battery plug, and the battery on this input destroys everything |
| J5, FCHUB | JST-SH, 8 pins, and solder pads | the FCHUB has the same plug |
| J4 | JST-GH, 6 pins | it locks; common on flight controllers; about 1 A a contact |
| J6, receiver | 2.54 mm pins, 3 x 6 | fits normal servo cables |
| J7, NeoPixel bar | JST-XH, 3 pins | current of the bar; limit it in software |
| J1, J2 | 2.54 mm sockets, and a screw or strap for each module | sockets alone let go when it shakes |
| J10 | 2.54 mm pins, 3 | bench only |

Drawn with KiCad.

## Nets
| Net | A7Z header | Nano 20K FPGA pin | Goes to |
| :--- | :--- | :--- | :--- |
| FPGA_CS, FPGA_CLK | 7, 11 | 27, 28 | |
| FPGA_IO0, FPGA_IO1 | 29, 31 | 25, 26 | |
| FPGA_INT | 37 | 29 | |
| IMU_SCLK, MOSI, MISO | 22, 13, 15 | | J3 |
| IMU_CS, IMU_INT1 | 36, 33 | | J3 |
| GPS TX, GPS RX | 18, 16 | | J4 |
| SDA, SCL | 3, 5 | | J4, J8 |
| MOTOR 1 to 4 | | 42, 41, 56, 54 | J5, each with a place for 10k to the Nano's 3.3 V or to GND |
| RC 1 to 6 | | 48, 55, 74, 77, 30, 31 | J6 through U1 |
| LED data | | 80 | J7 through U2 |
| 5 V | 2, 4 | 5 V pin | J9, J4, J6, J7 |
| 3.3 V sensors | 1, 17 | | J3, J8. **Never joined to the Nano's 3.3 V**, which feeds the motor pull-ups and U1 |

## Small parts
| | Part | Why |
| :--- | :--- | :--- |
| U1 | 74LVC245 at 3.3 V | the FPGA takes 3.3 V only; a receiver may give 5 V. A 10k resistor to GND on each input: an open one must read "no signal" |
| U2 | 74AHCT1G125 at 5 V | 3.3 V data is too low for LEDs at 5 V |
| C1, D1 | large capacitor and TVS diode at J9 | the 5 V dips when the motors pull (row M13); value from a measurement |
| R | 10k at each motor signal: to 3.3 V as [SPEC-TN20K-04] says; flashing ESCs and two-way DShot need it so. The place for GND is only for the case that an ESC does not start its program with a high wire (row M12, on the bench); 33 ohm in series in clock and data of the link | [SPEC-TN20K-04]; less ringing |

## To settle before drawing
1. Frame: chosen, TBS Source One V6. Check the free space on the real one before the PCB is ordered.
2. A7Z: position of the header and holes, from Radxa's drawing.
3. Nano 20K: which header pin carries which FPGA pin, row distance, and whether its USB 5 V is joined to its 5 V pin (two supplies at once).
4. IMU: the breakout soldered flat, or the chip itself. The breakout's size, pin order and axes; the same for the ADS1015 board.
5. 5 V: the FCHUB gives 5 A. The A7Z's peak was not measured; the owner's estimate is 3 A (2026-12-31), and with the other users about 3.9 A ([WIRING.md](WIRING.md), "Power"). Measure it with the USB-C power meter before the board is drawn: near 4 A the A7Z needs a regulator of its own.
6. Receiver: six PWM wires, or a serial receiver (one wire, and it says when the transmitter is lost). Serial needs a new FPGA block.
7. Order: motors only after rows M12 and M13 on the bench.
