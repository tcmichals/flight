# Honest assessment: ours, INAV, Betaflight, ArduPilot
<!-- @impl [SPEC-FLIGHT-22] docs/SPECIFICATION.md: read from source; what is not measured says so. -->

2026-12-27, state lines updated the same evening. Read from the source of INAV 9.1.1 (`940b9281`), Betaflight 2026.12.2 (`f2dcc029`) and ArduPilot Copter 4.7.3 (`d9c5097c`). **Nothing was flown and ArduPilot was not run.** Written by the AI that also wrote much of our code, so it needs a second look like everything else.

## The verdict
**Today ours is behind all three.** It is INAV with better vibration notches on Linux, some faults handled, and good records. It flies in one simulator on one PC. It has never run on its own board, never turned a motor and has zero minutes in the air. Real people fly the other three every day.

**"Better than all three at everything" is not a goal that can be reached** by one person with AI help. Better at a few chosen things is.

## Where each stands

| | Ours today | INAV | Betaflight | ArduPilot |
| :--- | :--- | :--- | :--- | :--- |
| Flown | never | yes | yes | yes |
| Unit tests | few, against the originals | 47 cases, none for the gyro filters | 1,422 cases | not counted |
| Tests that fly in a simulator, in the project | 50 | none found; CI only builds the simulator | none found | about 300 for Copter, among them motor failure, GPS jumps, vibration |
| Position and attitude | INAV's | weighted filters, one instance | Mahony; new position estimator | Kalman filter with 24 states, several at once, switches when one goes bad |
| Second IMU | no | no (`MAX_GYRO_COUNT 1`) | yes | yes, three |
| Lost motor | nothing | nothing found | nothing found | detects it and gives the others more thrust |
| Automatic tuning of a multicopter | no | no (fixed wing only) | not looked for | yes |
| Default gyro low-pass, delay calculated | **3.3 ms, same as INAV** | 3.3 ms | 0.6 to 1.0 ms | 20 Hz second order: about 11 ms |
| Notches from motor speed | no | yes, off by default | yes | yes, also from throttle or FFT |
| Control rate, default | 2 kHz | 2 kHz | not compared | 400 Hz; a faster rate thread is optional |
| Linux as an aircraft, not a simulator | the aim | no | no | **yes, about 20 boards** |
| Linux: priority, locked memory | written, tested on a PC; not on the board | - | - | yes |
| Logging off the flight thread | yes, on a PC | writes on it (Linux) | not compared | yes |
| Program hangs | the FPGA should cut the motors after 20 ms; not shown on hardware | - | - | own watchdog cuts the motors after 2 s |

## What we said and what is true

| Said | True |
| :--- | :--- |
| "Unlike ArduPilot, ours is the same on Linux, small chips and parallel processors" | ArduPilot has one abstraction for Linux and small chips, and flies with it. Ours runs on a PC. Coroutines are a **cleaner way to write it**, not something nobody has |
| "The A76 outperforms any microcontroller" | In computing, yes. In flight that is worth little: INAV's step took 3.6 us typical on a PC, while its default filters delay the gyro by 3,300 us. **The filters decide, not the processor** |
| "Shared memory makes it fast" | 57 us instead of 146. Good and worth keeping, but 1.7 % of the filter delay |
| "Our notches are better than INAV's" | in 9 made-up signals. No real gyro data |
| "We found six faults in INAV" | true and useful. Four of our own were found on the same day |

## Where we can really win
1. **Knowing what is going on.** A guided checkout that judges by itself, lost packets and time on every link, one recording with everything. INAV Configurator and Betaflight's show values; the user must know what is right. ArduPilot has strong checks before arming and many logs, but its Linux boards read the IMU on a timer and nothing found there follows a packet through several processors.
2. **Less gyro delay.** Motor speed from our FPGA into the notches, then a lighter low-pass: from 3.3 ms towards Betaflight's 1 ms, with INAV's navigation. **This is the one change a pilot would feel.**
3. **Motors stopped by separate hardware** within 20 ms, whatever Linux does. Only when shown on hardware.
4. **Video and flight on one board**, if gate 2 row B12 shows that neither disturbs the other.
5. **Code that is easier to change.** Not measured. One part of INAV is moved so far.

## What can sink it
* **Complexity**: three processors, a Linux and an FPGA do what one cheap board does. Every link is a new way to fail, and we wrote all of them ourselves.
* **One of everything**: one IMU, one compass, one GPS, no barometer. If GPS and RC are lost there is no good answer.
* **Starting new things.** The old code died of this ([LESSONS.md](LESSONS.md)). This week added a checklist, a checkout tool, a Studio plugin, an ESC tool and a comparison to the list. **None of them moves the aircraft closer than running the program on the A7Z.**
* **Reviewed by the same kind of author**: AI wrote the code, tests and documents. Second looks by other AI sessions found the worst faults so far (motors starting on the ground, a landing cut off after 20 s); no person has looked.

## Should we use ArduPilot instead?
If the only aim were an A7Z in the air soon and safely, **ArduPilot would be the lower risk**: it flies on Linux boards already, and the A7Z would need a board description, an IMU connection and a motor output. Ours makes sense if the aim is what the owner stated: cleaner code with coroutines and several processors, giving something back to INAV, and a tool that shows what is wrong. That is worth doing, but it is the longer way.

**Check that keeps us honest**: fly ArduPilot's simulator through the same flights as ours (wind, return home, lost RC, lost GPS, lost compass) and write both results here.

## What to do, in this order
1. The program on the A7Z with real sensors, no motors: rows B1 and B4 to B8, with the packet counters from L1 to L7. The checkout tool grows only as far as these rows need it.
2. Motors, props off, then the first hover on plain INAV settings.
3. Motor speed into the notches and a lighter low-pass, compared by flight log.
4. Then the rest: more C++ parts, the full Studio plugin, ESC settings.
