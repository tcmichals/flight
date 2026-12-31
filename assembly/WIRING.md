# Wiring
<!-- @impl [SPEC-FLIGHT-29] docs/SPECIFICATION.md: wiring of the aircraft, battery included. -->

In 3D: [3d/index.html](3d/index.html).

A plan. Tried on the bench until now: A7Z with IMU, GPS, compass and FPGA (2026-12-30). **Never connected: battery, ESC board, regulator, motors, receiver.** The ESC board and the regulator are not bought.
Pins of the A7Z and the FPGA belong to `AbstractX/docs/tier3_targets/hardware/CUBIE_A7Z_E902_WIRING.md` and `abstractx-fpga/hw/tang_nano20k/SPECIFICATION.md`
[SPEC-TN20K-04]; if this page differs, those are right.
ESC board: SpeedyBee's "F405 V4 BLS 60A 30x30 Stack User Manual V1.0", pages 2, 3, 4, 10, 11 and 14 of 14, in a copy read on 2026-12-31
([rcscomponents.kiev.ua](https://www.rcscomponents.kiev.ua/datasheets/20240119-F405_V4_Stack_Manual_EN.pdf)). Regulator: [pololu.com](https://www.pololu.com/product/2851), read the same day.

## Rules
1. **No props** until the checklist allows them.
2. Battery off before any wire is touched.
3. Only one 5 V source at a time: the regulator **or** USB. Whether the A7Z's and the Nano's USB 5 V is joined to their 5 V pins is not checked yet.
   The A7Z is fed through its header, pins 2 and 4 (5 V) and 6 (GND), from J9; not through its USB-C socket.
4. Battery voltage never reaches the top board. **The second contact of the ESC board's 8-pin plug, printed `+`, carries battery voltage: that wire is taken out of the cable,**
   and J5 has no copper at that contact.

## Power
![Battery through a current limiter to the ESC board, from there to four motors and to the 5 V regulator, which feeds the top board](assets/power.svg)

| From | To | Wire |
| :--- | :--- | :--- |
| Battery XT60, + and - | ESC board, the two large pads at its rear edge. Seen from above, heat sink up: `-` left, `+` right (manual, page 10) | the board's XT60 cable, 100 mm (shop); AWG 12 is wanted, its size is not on the shop's page. The owner's two 3-cell batteries first (12.6 V full) |
| Capacitor 1000 uF, 35 V: long leg to +, striped side to - | the two holes beside those pads | as short as possible. **Reversed it bursts**. The maker: without it voltage peaks at power-on can burn the board |
| ESC board, three pads `MOTOR n` on its left and right edge | motor n, three wires | the motor's own wires, AWG 20, 115 or 120 mm (sellers); about 90 mm are needed by the 3D drawing. Any order; exchange two wires to turn the other way |
| ESC board, battery pads + and - | regulator `VIN` and `GND` | AWG 22, short. 6 to 38 V. A reversed input does no harm (Pololu) |
| Regulator `VOUT` and `GND` | top board J9, **soldered to its two large pads** | AWG 20, twisted. Not through J9's 2-pin plug alone: about 3.9 A against 3 A a contact |

The regulator, Pololu D24V50F5, gives 5 V at about 5 A; heat limits it, and how much it gives where it sits was not measured. **The users' sum is not measured.** The budget until then:

| User of 5 V | Current | Known from |
| :--- | :--- | :--- |
| A7Z | 3 A | owner's estimate, 2026-12-31 |
| Tang Nano 20K | about 0.2 A | general knowledge, not measured |
| GPS with compass | about 0.1 A | general knowledge, not measured |
| Receiver | about 0.1 A | general knowledge, not measured |
| NeoPixel bar, 8 LEDs at full white | up to about 0.5 A | general knowledge, not measured |
| Sum | about 3.9 A of about 5 A | |

If the A7Z measures near 4 A, nothing is left: then it gets a regulator of its own, and the top board keeps a place for that ([CARRIER_BOARD.md](CARRIER_BOARD.md), J9).
The measurement: a USB-C power meter in line, all cores busy and video running ([BOM.md](BOM.md), "Measure first" row 1). There is no bench supply that shows current (owner, 2026-12-31).

* Why this regulator: it works down to 6 V, about 6.2 V at 5 A. A 3-cell battery that sags to 9 V under a throttle push still feeds it. The Matek BEC12S-PRO stops at 9 V.
* Where it sits is open. Drawn: on the middle plate behind the top board, on foam tape, in heat shrink. That is under the GPS mast: check the compass with the load on and off.

## Motors: which corner
The ESC board is mounted **heat sink up, battery pads to the rear**. Then its pads `MOTOR 1` to `MOTOR 4` lie at INAV's motors 1 to 4, and nothing is crossed. Seen from above, nose up:

| | Left | Right |
| :--- | :--- | :--- |
| **Front** | motor 4 at `MOTOR 4`, signal `S4`, clockwise | motor 2 at `MOTOR 2`, signal `S2`, counter-clockwise |
| **Rear** | motor 3 at `MOTOR 3`, signal `S3`, counter-clockwise | motor 1 at `MOTOR 1`, signal `S1`, clockwise |

Where this comes from:
* The manual's page 10 shows the heat sink side with the battery pads at the bottom: `MOTOR 4` top left, `MOTOR 2` top right, `MOTOR 3` bottom left, `MOTOR 1` bottom right. Page 11 shows the same with four motors.
* INAV's order for a quad in X: 1 rear right, 2 front right, 3 rear left, 4 front left.
* Heat sink up is our reading of the stack's picture on page 2 and of the note on page 3 ("when the ESC tail faces the drone's front" a longer cable is needed). The manual does not say it in words.
* That signal `S1` turns the motor at `MOTOR 1` is taken from the names. The manual does not say it in words either.

**Not tried.** Row M2 of the checklist proves it, props off. Mounted heat sink down, left and right change places: then every motor gets another motor's command and the aircraft flips at take-off.

## Signals
![IMU, GPS and later the ADS1015 to the A7Z; A7Z to the Nano 20K; receiver, LEDs and four motor signals at the Nano; motor signals through one cable to the ESC board](assets/signals.svg)

Top board J5 to the ESC board's 8-pin plug (JST-SH, 1 mm). The plug is on the board's lower side at its front edge; the cable passes a notch in the edge. In the order printed on the board:

| Print on the ESC board | `-` | `+` | `1` | `2` | `3` | `4` | `C` | `T` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Manual, page 11 | GND | VBAT | S1 | S2 | S3 | S4 | CURRENT | N/A |
| Motor | | | 1 | 2 | 3 | 4 | | |
| Goes to | GND | **not wired** | FPGA 42 | FPGA 41 | FPGA 56 | FPGA 54 | ADS1015 A1, later | open |

* **Before the cable is used and before J5 is drawn**: find with a multimeter which wire of the real cable ends at which contact. Whether contact 1 of J5 gets ground or `T` depends on the cable and on how J5 lies ([BOM.md](BOM.md), "Measure first" row 7).
* The board has no ESC telemetry (manual, page 14). Motor speed comes over the signal wire, with Bluejay and two-way DShot.
* The cable: about 50 mm by the 3D drawing. The 25 mm cable of the package is too short.
* IMU, GPS, compass, FPGA link, receiver and LEDs: nets and header pins in [CARRIER_BOARD.md](CARRIER_BOARD.md), "Nets".
* A receiver that gives 5 V signals needs U1 between; directly at the FPGA only 3.3 V.

## Battery measurement, later (owner: ADS1015 not connected yet)
| From | ADS1015 | Values |
| :--- | :--- | :--- |
| Battery voltage, through a divider that is **not on our PCB** | A0 | proposed: 20k and 1k in the cable at the ESC board's end, in heat shrink, from the wire `+` of the plug. That gives 1/21: 12.6 V (3 cells, full) gives 0.60 V, 16.8 V (4 cells) 0.80 V, 25.2 V (6 cells) 1.20 V. INAV's voltage scale 2100 then stays. **Open, not decided** |
| `C`, current of all four motors | A1 | 40 mV for each ampere (maker: scale 400): 20 A give 0.8 V, 82 A give 3.3 V. INAV's current scale must become 400; `inav-real` has 75 today, for the FCHUB. **Its highest voltage is not known: measure it before it goes to the ADS1015**, which takes 3.3 V at the most |

Until the divider is there, the wire `+` is out of the cable. The ADS1015 is supplied with 3.3 V.

## First power-on, no props
Before the battery: the top board, or today's wires, gets 5 V from a USB supply through the USB-C power meter and a USB-C breakout, at J9 or at the A7Z's header pins 2, 4 and 6. That shows that A7Z and Nano start from the header pins, and what they draw. A plain USB-C supply gives 3 A at the most (general knowledge): the reading ends there.

Then with the battery. Each step with the current limiter, and only when the one before was right.
1. Nothing connected: measure battery + to - at the ESC board's pads with a meter. No short. Capacitor the right way round.
2. ESC board alone, no cable to the top board, no motors: it gets the battery, nothing gets warm. At the plug: which contact carries battery voltage. It must be the one whose wire is out.
3. Regulator alone at the battery pads: 4.8 to 5.2 V at its output, the right way round.
4. Regulator and top board without modules: 5 V at the sockets, right pins.
5. A7Z and Nano plugged in, USB cables off: both start. A7Z temperature, 5 V and the regulator's heat with all cores busy.
6. Scope on the four motor signals, **cable to the ESC board off**: level and pulses while the board powers up and the FPGA loads (row M12). Planned is 10k to 3.3 V. An ESC that then does not start its program at power-on is a problem to solve: flashing and two-way DShot need the wire high.
7. Cable on, one motor soldered. Then the others, one by one. Order and direction (row M2), stop time (row M3).
8. 5 V on the scope while the motors speed up and brake (row M13).

## ESC firmware: Bluejay (owner, 2026-12-30)
Studio, A7Z and FPGA flash the ESCs through the motor wires, [SPEC-FLIGHT-28]. **Works in simulation; no real ESC was tried.**
The first real ESC is one of the owner's old ones: they have the BLHeli bootloader and worked with the Python ESC configurator (owner, 2026-12-31). Read only at first; the new board after that.
How the old ESC gets its battery voltage is open ([BOM.md](BOM.md)). `abstractx-fpga/tools/esc_server.py` gives the ESC
configurator a serial port. The FPGA needs the new design for it; the one in the Nano's flash (`9fdd750`) has no serial.
* The motor wire must rest high for the bootloader: **10k to 3.3 V, not to GND**.
* Read each of the four ESCs first and keep its settings and its layout name (the manual: `J-H-50`; shops also name `J-H-40`). Bluejay must be the one for the same layout.
* **A write that fails does no lasting harm**: the bootloader stays, and it is written again (owner, 2026-12-31). **The wrong layout does**: it can burn an ESC or a motor when the motor runs, and on this board one burnt ESC ends all four.
* One of the four first, and test it with its motor before the others.
* Two-way DShot (motor speed) needs Bluejay. The FPGA has it, in simulation only; the E902's program does not use it yet. First motor tests with normal DShot.
