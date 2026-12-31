# Wiring
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: wiring of the aircraft, battery included. -->

In 3D: [3d/index.html](3d/index.html).

A plan. Tried on the bench until now: A7Z with IMU, GPS, compass and FPGA (2026-12-30). **Never connected: battery, FCHUB, ESCs, motors, receiver.**
Pins of the A7Z and the FPGA belong to `AbstractX/docs/tier3_targets/hardware/CUBIE_A7Z_E902_WIRING.md` and `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md`
[SPEC-TN20K-04]; if this page differs, those are right. FCHUB: Matek's [quick start guide](https://www.mateksys.com/downloads/Manual/FCHUB-12S-V2_Manual.pdf), Rev 1.0.

## Rules
1. **No props** until the checklist allows them.
2. Battery off before any wire is touched.
3. Only one 5 V source at a time: FCHUB **or** USB. Whether the A7Z's and the Nano's USB 5 V is joined to their 5 V pins is not checked yet.
   The A7Z is fed through its header, pins 2 and 4 (5 V) and 6 (GND), from J9; not through its USB-C socket.
4. Battery voltage never reaches the top board. **The `V` pin of the FCHUB's 8-pin plug carries 12 V or battery voltage: leave it out of the cable.**

## Power
![Battery through a current limiter to the FCHUB, from there to four ESCs and motors, and 5 V to the top board](assets/power.svg)

| From | To | Wire |
| :--- | :--- | :--- |
| Battery XT60, + and - | FCHUB, large pads + and - at its short edge | AWG 12, short. The owner's two 3-cell batteries first (12.6 V full); 4 cells later, and no more: the motor's limit |
| Capacitor 1000 uF, 35 V: long leg to +, striped side to - | the same pads | as short as possible. **Reversed it bursts** |
| FCHUB corner + and - | ESC of that corner, + and - | AWG 16. The ESC is 35 A; the motor can take about 43 A on 4 cells (sellers): see [BOM.md](BOM.md) before 4 cells |
| ESC, three pads | motor, three wires | any order; exchange two wires to turn the other way |
| FCHUB `5V` and `G` | top board J9, **soldered to its two large pads** | AWG 20, twisted. Not through J9's 2-pin plug alone: about 3.9 A against 3 A a contact |

The FCHUB's 5 V gives 5 A, 6 A for a moment (Matek's guide). **The users' sum is not measured.** The budget until then:

| User of 5 V | Current | Known from |
| :--- | :--- | :--- |
| A7Z | 3 A | owner's estimate, 2026-12-31 |
| Tang Nano 20K | about 0.2 A | general knowledge, not measured |
| GPS with compass | about 0.1 A | general knowledge, not measured |
| Receiver | about 0.1 A | general knowledge, not measured |
| NeoPixel bar, 8 LEDs at full white | up to about 0.5 A | general knowledge, not measured |
| Sum | about 3.9 A of 5 A | |

If the A7Z measures near 4 A, nothing is left: then it gets a regulator of its own, and the top board keeps a place for that ([CARRIER_BOARD.md](CARRIER_BOARD.md), J9).
The measurement: a USB-C power meter in line, all cores busy and video running ([BOM.md](BOM.md), "Measure first" row 5). There is no bench supply that shows current (owner, 2026-12-31).

## Motors: which corner
The FCHUB is **under** the frame, parts facing down, battery pads to the **rear** (owner's stack, 2026-12-30). That turns it over: its left and right change sides.
**Wired by its labels, every motor gets another motor's command, and the aircraft flips at take-off.** So our PCB crosses them at J5. Seen from above, nose up:

| | Left | Right |
| :--- | :--- | :--- |
| **Front** | motor 4 at `S2`, clockwise | motor 2 at `S4`, counter-clockwise |
| **Rear** | motor 3 at `S1`, counter-clockwise | motor 1 at `S3`, clockwise |

This is worked out from Matek's drawing and INAV's order, not tried. Row M2 of the checklist proves it, props off. Mounted another way (parts up, or battery pads to the front) the table is wrong.

## Signals
![IMU, GPS and later the ADS1015 to the A7Z; A7Z to the Nano 20K; receiver, LEDs and four motor signals at the Nano; motor signals through the FCHUB to the ESCs](assets/signals.svg)

Top board J5 to the FCHUB's 8-pin JST-SH plug, in the order printed on the FCHUB:

| FCHUB | S4 | S3 | S2 | S1 | TLM | Cur | G | V |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Motor | 2 | 1 | 4 | 3 | | | | |
| Goes to | FPGA 41 | FPGA 42 | FPGA 54 | FPGA 56 | open | ADS1015 A1, later | GND | **not wired** |

* From the FCHUB's corner, `S` and `G` go to that ESC's signal wire and signal ground, twisted. `TLM` stays open.
* IMU, GPS, compass, FPGA link, receiver and LEDs: nets and header pins in [CARRIER_BOARD.md](CARRIER_BOARD.md), "Nets".
* A receiver that gives 5 V signals needs U1 between; directly at the FPGA only 3.3 V.

## Battery measurement, later (owner: ADS1015 not connected yet)
| FCHUB | ADS1015 | Values |
| :--- | :--- | :--- |
| `1/21 VBat` | A0 | 12.6 V (3 cells, full) gives 0.60 V, 16.8 V (4 cells) 0.80 V; at most 2.86 V. Voltage scale 2100 in INAV |
| `Cur` | A1 | 0 to 3.3 V for 0 to 440 A: 100 A gives 0.75 V. Current scale 75 in INAV |

No resistors are needed: the FCHUB has the divider. The ADS1015 is supplied with 3.3 V.

## First power-on, no props
Before the battery: the top board, or today's wires, gets 5 V from a USB supply through the USB-C power meter and a USB-C breakout, at J9 or at the A7Z's header pins 2, 4 and 6. That shows that A7Z and Nano start from the header pins, and what they draw. A plain USB-C supply gives 3 A at the most (general knowledge): the reading ends there.

Then with the battery. Each step with the current limiter, and only when the one before was right.
1. Nothing connected: measure battery + to - at the FCHUB with a meter. No short.
2. FCHUB alone: `5V` pad 4.9 to 5.2 V. Every corner has the battery's voltage, the right way round. Pin `V`: note what it carries.
3. FCHUB and top board without modules: 5 V at the sockets, right pins.
4. A7Z and Nano plugged in, USB cables off: both start. A7Z temperature and 5 V measured with all cores busy.
5. Scope on the four motor signals, **no ESC**: level and pulses while the board powers up and the FPGA loads (row M12). Planned is 10k to 3.3 V. An ESC that then does not start its program at power-on is a problem to solve: flashing and two-way DShot need the wire high.
6. One ESC and motor. Then the others, one by one. Order and direction (row M2), stop time (row M3).
7. 5 V on the scope while the motors speed up and brake (row M13).

## ESC firmware: Bluejay (owner, 2026-12-30)
Studio, A7Z and FPGA flash the ESCs through the motor wires, [SPEC-FLIGHT-28]. **Works in simulation; no real ESC was tried.**
The first real ESC is one of the owner's old ones: they have the BLHeli bootloader and worked with the Python ESC configurator (owner, 2026-12-31). Read only at first; the new ESCs after that. `abstractx-fpga/tools/esc_server.py` gives the ESC
configurator a serial port. The FPGA needs the new design for it; the one in the Nano's flash (`9fdd750`) has no serial.
* The motor wire must rest high for the bootloader: **10k to 3.3 V, not to GND**.
* Read each ESC first and keep its settings and target name. Bluejay must have the same target; a wrong one can burn the ESC or the motor.
* One ESC first, and test it before the others. The motor battery stays on while it is written: losing power then can leave an ESC without a program.
* Two-way DShot (motor speed) needs Bluejay. The FPGA has it, in simulation only; the E902's program does not use it yet. First motor tests with normal DShot.
