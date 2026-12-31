# Putting the quad together
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: parts, wiring and boards of the aircraft in one folder. -->

| Page | What it is |
| :--- | :--- |
| [BOM.md](BOM.md) | Every part: what is there, what to buy, what to decide |
| [WIRING.md](WIRING.md) | Battery to motors, 5 V, and every signal, pin by pin, with the order to switch things on |
| [3d/index.html](3d/index.html) | The whole aircraft in 3D with every wire, each board by itself, and how it is mounted; open it in a browser |
| [CARRIER_BOARD.md](CARRIER_BOARD.md) | The top board to be drawn in KiCad: connectors, nets, parts |

**Not built.** No ESC, motor, battery or receiver was connected to the A7Z or the FPGA until now. May it fly: [../docs/FLIGHT_READY.md](../docs/FLIGHT_READY.md).

## Order of work
1. Order the frame (TBS Source One V6) with spare arms, the motors, the ESCs, the props and the USB-C power meter ([BOM.md](BOM.md)). When they are there, measure: ESC, motor holes, FCHUB and the free space ("Measure first").
2. The A7Z's current at 5 V with the power meter. One of the old ESCs read in Studio, props off.
3. Bench, **no props**, with wires as today: FCHUB alone, then 5 V, then the motor pins on a scope, then one ESC ([WIRING.md](WIRING.md), "First power-on").
4. Schematic of the top board, checked against [WIRING.md](WIRING.md), then layout for the chosen frame, then order.
5. ESC firmware (Bluejay), one ESC first.
6. Assembly in the frame, all bench rows of the checklist again, then props.
