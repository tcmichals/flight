# Carrier board for the quad (proposal, 2026-12-30; ESC board and connectors changed 2026-12-31)
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: the top board. -->

Replaces the jumper wires (risk 4 in [FIRST_HOVER.md](../docs/FIRST_HOVER.md), row D10 in [FLIGHT_READY.md](../docs/FLIGHT_READY.md)). Nothing here is drawn or built.
**It comes first** (owner, 2026-12-31: "I will get the PCB done next, that is the most important, then frame etc."). What has to be closed before drawing: the last section.
Pins: `AbstractX/docs/tier3_targets/hardware/CUBIE_A7Z_E902_WIRING.md` and `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md` [SPEC-TN20K-04];
if this page differs, those are right. IMU, GPS, compass and FPGA link ran with these pins on 2026-12-30. Motors, RC inputs and LEDs did not run that day.

## Idea: cheap because it holds bought modules
* The board has sockets, connectors and a few small parts. No BGA, no fine pitch, all of it can be soldered by hand.
* A7Z (65 x 30 mm) and Tang Nano 20K (54.04 x 22.55 mm) both plugged in on the upper side, one behind the other. Size and holes: below, "Mounting holes".
* 4 layers, with a whole ground layer: the 10 MHz link failed on the bench without a good ground.
* Motor current and battery voltage never cross this board. They stay on the ESC board and the regulator.

## The stack (owner, 2026-12-30; ESC board 2026-12-31)
From top to bottom:
1. A7Z, plugged into our PCB.
2. Our PCB: IMU, Nano 20K, all connectors, all on its upper side. One PCB of our own, no second one.
3. Rubber dampers, 7 mm.
4. ESC board (SpeedyBee BLS 60A 30x30, [BOM.md](BOM.md)) on its own 8.1 mm grommets: heat sink up, battery pads to the rear, its plug on the lower side at the front edge.
5. Frame. Four M3 screws come up through it and hold both boards.

* The 5 V regulator is not in the stack. Drawn: on the middle plate behind our PCB. Its place is open ([WIRING.md](WIRING.md), "Power").
* Nothing hangs under the frame. Legs only if the battery goes there. **Open**: where the battery goes (on top, or under the frame).
* In 3D, with every wire: [3d/index.html](3d/index.html), open it in a browser (it loads its 3D library from the internet).

## Fit in the TBS Source One V6 (from the maker's drawing, not measured on a frame)
| | |
| :--- | :--- |
| Free length between the spacers, front to rear | 55.8 mm between their middles, about 50.8 mm free. The ESC board is 45.6 mm long |
| Our PCB, 70 mm wide and 77.5 mm long | flat, the spacers go through two holes. 3.4 mm to the front spacers, about 5 mm from its rear corners to the props |
| Our stack above the middle plate | ESC board on its grommets 8.1 (maker), damper 7, PCB 1.6, socket 8.5, A7Z 1.5 and its parts about 1.5: **about 28 mm, about 35 mm with a heat sink** of 7 mm. The lower side of our PCB is at 15.1 mm. Heights of our parts are estimates |
| Height above the middle plate | 22 mm as sold. With spacer extensions of 10 mm 32 mm, of 15 mm 37 mm, of 20 mm 42 mm. **Chosen: 20 mm**, which leaves about 7 mm over the heat sink |
| Under our PCB | 7 mm from the ESC board's grommets to the PCB, less about 2 mm of solder pins: about 5 mm over the heat sink. Polyimide tape on the heat sink |
| Rear bay under our PCB | 15 mm high, less the pins. The ESC board's capacitor and the battery lead go there, between the two M2 posts. **Tight, not checked with real parts** |

* **Flat, everything on the upper side** (owner: a stack with the Nano is too high): A7Z across the middle, Nano 20K across the rear, IMU and ADC on the board under the A7Z. The Nano under the PCB was 8 mm higher.
* The PCB stands out about 11 mm on each side of the frame's plate. In a crash it is less protected there.
* **5 mm to the rear props is little**, and with the ESC board under it the PCB is about 4 mm under the props' height. Measure it on the real frame, with the PCB pushed aside on its dampers, before the PCB is ordered.
* The IMU's axes are turned with the board. Set and check the alignment again (roll, pitch, yaw by hand) before the first flight.
* In the outlines taken from the maker's drawing the plate above the arms has no holes at 30.5 x 30.5 mm; the bottom plate and the arms have them. How the stack's screws come up has to be seen on the real frame ([BOM.md](BOM.md), "Measure first" row 2).

### Mounting holes
Measured from the middle of the frame's 30.5 mm pattern, seen from above: right is +, front is +.
| Holes | Right, front (mm) | For |
| :--- | :--- | :--- |
| 4 x M3, 3.2 mm | ±15.25, ±15.25 | the stack's screws: ESC board, rubber dampers, PCB, nut |
| 2 x M2, 2.2 mm | ±10, -43.5 | rear of the PCB to the frame's 20 mm holes, on a standoff of 8 mm and a damper of 7 mm |
| 2 x 8 mm, no copper | ±14.6, -27.9 | the frame's spacers go through |
| 4 x M2.5, 2.7 mm | ±29, +14 and ±29, -9 | A7Z on standoffs, 58 x 23 mm |

* Outline: 70 mm wide from +22 to -21, narrowing to 56 mm at -25, end at -55.5.
* The A7Z's middle is 2.5 mm in front of the frame's, so that its socket leaves the M3 screws free. Order: PCB to the frame first, then the A7Z.
* The Nano 20K has no screw holes (owner, 2026-12-30). A tie strap holds it: through a slot of 3.6 x 1.6 mm in the PCB (0, -30.4), over the Nano, around the PCB's rear edge. Soldering its pins is lower and stronger, but final.
* Holes of the A7Z: from the owner's stereo mount drawing in `cubie`. Holes of the frame: from the maker's drawing.

### Camera
* One, facing forward, for capturing video only, not for flying by it (owner, 2026-12-30). Radxa 13M 214, 32 x 32 mm, straight to the A7Z's socket J7 on its lower side with the 150 mm cable; nothing of it goes through our PCB.
* The frame's camera plates leave about 20 mm between them, so it gets a printed mount on the two front spacers.
* **Not done**: the camera in the Linux image that runs INAV, and its load and heat next to the control loop.

## Three boards, one of them ours
| | Top board | ESC board | Regulator |
| :--- | :--- | :--- | :--- |
| Which | this PCB | SpeedyBee BLS 60A 30x30, to buy | Pololu D24V50F5, to buy |
| Job | electronics (owner) | battery in, four ESCs, current signal | battery voltage to 5 V |
| Holds | A7Z, Nano 20K, IMU; GPS, LED and receiver connectors | battery pads, capacitor, three pads for each motor, 8-pin plug | 5 pads |
| To the top board | | one 8-pin cable: ground, four motor signals, current. Its battery voltage wire is taken out | two wires for 5 V, soldered to J9 |

* The ESC board has the frame's own hole pattern and sits in the stack. The owner's Matek FCHUB-12S V2 is not on the aircraft: its 55 mm do not fit between the frame's spacers (50.8 mm free), so it had to hang under the frame, with legs, a cover and crossed motor signals (owner, 2026-12-31: another power board is allowed if it makes the design easier).
* The IMU goes near the middle of the quad, on the top board behind the dampers, away from the motor and battery wires. The ESC board is now 7 mm under it: whether its currents disturb the gyro is not known; the compass is on the GPS mast.
* A cable, not a stiff plug between the boards: a plug would pass the shaking around the dampers.
* Size of the top board: 70 x 77.5 mm, for the chosen frame. Another frame, another size.
* Motors, ESC board and the way the battery is wired: [WIRING.md](WIRING.md). Parts: [BOM.md](BOM.md).

## Connectors
Owner, 2026-12-31: the GPS and the other signal connectors are pin headers of 2.54 mm, **one row, right angle**. J9 keeps solder pads for its current. J5 follows the ESC board's cable.

| | To | Kind | Pins, in their order |
| :--- | :--- | :--- | :--- |
| J1 | A7Z | 2 x 20 socket, 2.54 mm | see the nets |
| J2 | Nano 20K | two rows of sockets, 2.54 mm | see the nets |
| J3 | IMU breakout, soldered to the PCB: no plug, no cable (owner, 2026-12-30) | holes for its pins | 3.3 V, GND, SCLK, MOSI, MISO, CS, INT1. Order: after the board is chosen |
| J4 | GPS and compass, 6 wires | 1 x 6 header, right angle. Proposed: 1 x 7 | proposed: GND, TX, RX, 5 V, SDA, SCL, GND |
| J5 | ESC board, 8-pin cable | JST-SH 1.0 mm, 8 contacts | as printed on the ESC board: `-` GND, `+` **no copper** (battery voltage), `1` to `4` motor signals 1 to 4, `C` current, `T` free. Which end is contact 1: after the real cable is measured |
| J6 | Receiver, 6 PWM channels | 1 x 8 header, right angle. Proposed: 1 x 9 | proposed: GND, channels 1 to 3, 5 V, channels 4 to 6, GND |
| J7 | NeoPixel bar, 3 wires | 1 x 3 header, right angle | data, 5 V, GND |
| J8 | ADS1015 board, its place on the PCB beside the IMU; left empty at first. **Its inputs take 3.3 V at the most** | holes for its pins | 3.3 V, GND, SDA, SCL, battery voltage divided, current |
| J9 | 5 V in, from the regulator | two large solder pads; beside them JST-XH, 2 pins, for the bench | 5 V, GND. About 3.9 A in the budget ([WIRING.md](WIRING.md), "Power"), a plug contact takes 3 A: **in the aircraft the regulator's wires are soldered to the pads**. **Not XT30**: that is a battery plug, and the battery on this input destroys everything. The A7Z's 5 V (header 2 and 4) is a net of its own up to J9, joined there by a link or a 0 ohm part: if the A7Z measures near 4 A it gets a regulator of its own, and only the link changes |
| J10 | A7Z console, 3 wires, bench only | 1 x 3 header, right angle | TX, GND, RX |

### Right-angle headers: height, room, direction
* A right-angle header of 2.54 mm is about 2.5 mm high, and its pins lie about 1.5 mm over the board. A plug housing is about 14 mm long and 2.5 mm thick (general sizes: measure the owner's plugs). So the plug is low and the cable leaves sideways, under the A7Z and the top plate. In front of the pins about 14 mm and the cable's bend must be free, and under the plug no part.
* Proposed directions, to be fixed in the layout. The 3D drawing still shows J4, J7 and J10 at their old places.

| Connector | Place | Points | Clears |
| :--- | :--- | :--- | :--- |
| J5, ESC board | front edge, left of the left front spacer | forward and down | the cable goes down beside the spacer to the ESC board's front edge. The middle of the front edge would give a shorter cable |
| J6, receiver, 20 or 23 mm wide | front edge, between the two front spacers (24 mm free) | forward | the plug passes between the spacers, 3.4 mm in front of the edge, into the front bay where the receiver lies. The A7Z's USB-C sockets and camera cable are 8.5 mm higher |
| J4, GPS, 15 or 18 mm wide | front edge, right of the right front spacer (about 18 mm free) | forward | the cable turns up and back to the mast |
| J7, NeoPixel bar | between A7Z and Nano, right side | to the right, set back about 14 mm so that the plug ends at the board's edge | the A7Z's standoff 4 mm in front of it, the spacer hole behind it; nothing stands out toward the props |
| J10, console | where room is left | any | bench only |
| J9, pads | between A7Z and Nano, left side | wires come up at the step of the outline | D1 and C1 beside it |

* **These plugs are not keyed**: J4, J6, J7 and J10 can be put in turned round. J5 and the bench plug of J9 can not.
* What protects, proposed by the assistant, the owner decides: an odd number of pins with **5 V in the middle and ground at both ends** (J4 with 7 pins, J6 with 9). Turned round, 5 V and ground still meet their own wires and only signals change places; nothing burns. It costs one pin each and a plug with one contact more. With 6 and 8 pins a turned plug feeds the GPS or the receiver the wrong way round.
* J7 has 5 V in the middle, the order of servo plugs (general knowledge: check on the owner's bar and lead). Turned round, data and ground change places: with a resistor in the data line nothing burns.
* J10 has ground in the middle: turned round, only TX and RX change places.
* On every header: pin 1 is marked on the board with a square pad and a printed "1", and the plug gets a mark of paint on the same end.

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
| MOTOR 1 to 4 | | 42, 41, 56, 54 | J5 contacts `1` to `4`, not crossed; each with a place for 10k to the Nano's 3.3 V or to GND |
| ESC current | | | J5 contact `C` to J8, with a place for a resistor in series |
| RC 1 to 6 | | 48, 55, 74, 77, 30, 31 | J6 through U1 |
| LED data | | 80 | J7 through U2 |
| 5 V | 2, 4 | 5 V pin | J9, J4, J6, J7 |
| 3.3 V sensors | 1, 17 | | J3, J8. **Never joined to the Nano's 3.3 V**, which feeds the motor pull-ups and U1 |

## Small parts
| | Part | Why |
| :--- | :--- | :--- |
| U1 | 74LVC245 at 3.3 V | the FPGA takes 3.3 V only; a receiver may give 5 V. A 10k resistor to GND on each input: an open one must read "no signal" |
| U2 | 74AHCT1G125 at 5 V, and 330 ohm in series at its output (proposed) | 3.3 V data is too low for LEDs at 5 V. The resistor: less ringing, and a turned plug at J7 does no harm |
| C1, D1 | large capacitor and TVS diode at J9 | the 5 V dips when the motors pull (row M13); value from a measurement |
| R | 10k at each motor signal: to 3.3 V as [SPEC-TN20K-04] says; flashing ESCs and two-way DShot need it so. The place for GND is only for the case that an ESC does not start its program with a high wire (row M12, on the bench); 33 ohm in series in clock and data of the link | [SPEC-TN20K-04]; less ringing |

## To settle before drawing
Each point says who or what closes it. Points 1, 2 and 9 can hold up the drawing; the others have a value to draw with.

| | Point | State | Closed by |
| :--- | :--- | :--- | :--- |
| 1 | **IMU board (J3)** | **open**. Owner, 2026-12-31: two small ICM-42688 boards are there (one with pins in the breadboard, which ran on 2026-12-30; one bare; pins 2.54 mm apart), and bigger ones from another source, meant for the PCB once they are shown to be real. Soldered to our PCB through its pins, as low as it goes, without a socket: a gyro in a socket can move against the board, and then it measures the socket. Its place is under the A7Z, where only the socket's 8.5 mm of height and the A7Z's outline are free: **the bigger board's size decides whether it still fits there**. The signals are settled: 3V3, GND, SCLK, SDI, SDO, CS, INT1; INT2 and FSYNC open (AbstractX `CUBIE_A7Z_E902_WIRING.md`, "IMU: ICM-42688-P (SPI)") | the owner: test the bigger boards (a check that an IMU board is real is not written yet: identity register, self-test, noise at rest against the data sheet, sample rate). Then read from the chosen board: length and width, one row of pins or two and their distance, the labels in their order along the edge, holes, the side the chip is on, the axis arrows if printed. A photo of both sides does it |
| 2 | Plug to the ESC board (J5) | pin order from the maker's manual ([WIRING.md](WIRING.md), "Signals"). Open: which end of the cable is contact 1, the socket lying or standing, its place on the front edge | the real ESC board and its cable, with a multimeter ([BOM.md](BOM.md), "Measure first" row 7). The board can be ordered now |
| 3 | 5 V in (J9) | settled: from the regulator, two solder pads, a bench plug beside them. C1's value open | row M13 on the bench; C1 gets a footprint for 470 uF and larger |
| 4 | The A7Z's own 5 V net | settled: its own net up to J9, joined by a link. Owner's estimate 3 A, sum about 3.9 A of about 5 A | the owner, with the USB-C power meter: near 4 A the A7Z gets a regulator of its own. The PCB is the same in both cases |
| 5 | Headers | settled by the owner: one row, right angle, 2.54 mm. Open: 6 and 8 pins, or 7 and 9 with ground at both ends; the directions | the owner (pins); the layout (directions) |
| 6 | Receiver (J6) | six PWM wires from the owner's old receiver; its model is not named. Open: does it give 3.3 V or 5 V signals (U1 takes both), and the plugs at its end. A serial receiver would need one wire and a new FPGA block | the owner: name the receiver. J6 can be drawn before that |
| 7 | ADS1015 board (J8) | **open**: which board it is. Left empty at first, so only its footprint is needed | the owner: size, labels of the pins in their order. If not answered, J8 is drawn as a plain row of 6 holes and the board is wired to it |
| 8 | A7Z: position of the header and the holes | holes from the owner's stereo mount drawing in `cubie`; the header's position not checked | Radxa's drawing of the Cubie A7Z v2 |
| 9 | Nano 20K: which header pin carries which FPGA pin, the distance of its two rows | FPGA pins: `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md`, "[SPEC-TN20K-04] Design for the Cubie A7Z" (its table, and "the five link wires are in a row, 8th to 12th position of the left row from USB"). Header positions of the other pins and the row distance: not written down. Whether its USB 5 V is joined to its 5 V pin (two supplies at once): not checked | Sipeed's pin drawing and schematic; a multimeter for the 5 V question |
| 10 | Height of the PCB above the ESC board | 7 mm damper: lower side 15.1 mm above the middle plate. It decides the rear standoffs and the room for the capacitor | the real frame and ESC board ([BOM.md](BOM.md), "Measure first" rows 2 to 4) |
| 11 | Outline: 5 mm to the rear props | from the drawing only | a paper or card copy of the outline on the real frame, before the PCB is ordered |
| 12 | Drawing tool | this page says KiCad. **KiCad is not installed on this PC** (checked 2026-12-31: no `kicad-cli`, no `pcbnew`) | the owner: where it is drawn and by whom |
| 13 | Order of work | motors only after rows M12 and M13 on the bench | [README.md](README.md) |
