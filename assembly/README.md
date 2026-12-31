# Putting the quad together
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: parts, wiring and boards of the aircraft in one folder. -->

| Page | What it is |
| :--- | :--- |
| [BOM.md](BOM.md) | Every part: what is there, what to buy, what to decide, and a list to order from |
| [WIRING.md](WIRING.md) | Battery to motors, 5 V, and every signal, pin by pin, with the order to switch things on |
| [3d/index.html](3d/index.html) | The whole aircraft in 3D with every wire, each board by itself, and how it is mounted; open it in a browser |
| [CARRIER_BOARD.md](CARRIER_BOARD.md) | The top board to be drawn: connectors, nets, parts, and what is open before drawing |

**Not built.** No ESC, motor, battery or receiver was connected to the A7Z or the FPGA until now. May it fly: [../docs/FLIGHT_READY.md](../docs/FLIGHT_READY.md).

The plan since 2026-12-31: one ESC board (SpeedyBee BLS 60A 30x30) in the frame's stack under our PCB, and a separate 5 V regulator (Pololu D24V50F5). The Matek FCHUB-12S V2 is not on the aircraft.

## Order of work
Owner, 2026-12-31: the carrier PCB comes first, then the frame and the rest.
1. Close the open points of [CARRIER_BOARD.md](CARRIER_BOARD.md), "To settle before drawing". Order the frame and the ESC board now: both are cheap, and step 3 needs them.
2. Our PCB: net list, schematic checked against [WIRING.md](WIRING.md), layout.
3. **Before the PCB is ordered**: its outline on the real frame, and its plug on the real ESC board with the real cable. The 5 mm to the rear props, the stack's height and the screw holes are from drawings only ([BOM.md](BOM.md), "Measure first").
4. Order the rest ([BOM.md](BOM.md), "To order"). The A7Z's current at 5 V with the power meter. One of the old ESCs read in Studio, props off.
5. Bench, **no props**: ESC board alone, then the regulator, then the top board, then the motor pins on a scope, then one motor ([WIRING.md](WIRING.md), "First power-on").
6. ESC firmware (Bluejay), one of the four ESCs first.
7. Assembly in the frame, all bench rows of the checklist again, then props.
