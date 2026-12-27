# Known issues of the Pi Pico boards (RP2350)

Boards: Raspberry Pi Pico 2 W (on the bench) and Pimoroni Pico Plus 2 W (chosen 2026-12-26, not tested).

Every line says how we know it. **Measured**: on our board. **Source**: read in the code or the maker's SDK. **Inferred**: follows from a
source, not tried. **Open**: not known. Nothing else belongs in this file.

## Why the Pico is not the main flight computer
| Issue | How we know | What we do |
| :--- | :--- | :--- |
| Wi-Fi keeps a core busy: the network code took 84.7 % of core 0's samples, 12.8 % of that core idle | Measured 2026-11-03, `AbstractX/engineering_log.md` "Pico 2 W core split" | Wi-Fi off, or a core for Wi-Fi alone |
| The Wi-Fi driver waits for every transfer instead of giving way, so coroutines can not help on that core | Source: `cyw43_bus_pio_spi.c`, `dma_channel_wait_for_finish_blocking` | same |
| Wi-Fi also slows the other core: 2878 IMU reads/s on a core of its own, 3933 without Wi-Fi | Measured 2026-11-03. The reads were polled, so this compares speed; it is not a sensor rate. Cause open | not solved |
| No camera input or video encoder is used or planned on it | Owner, 2026-12-26 | Cubie A7Z |

## Flash
The RP2350B on the Pimoroni board has no flash inside. The board has **one** 16 MB flash chip outside the processor, and the program runs from it.

| Issue | How we know | What we do |
| :--- | :--- | :--- |
| Code in flash can not run while that flash is erased or written. On either core it is fatal | Source: pico-sdk 2.2.0, `hardware/flash.h` lines 17 to 23 and 137 | no flash writes while armed |
| Erase and write do not give way: the core that calls them is held until they end | Source: `flash_range_erase()` in `hardware_flash/flash.c` is one ROM call | disarmed only |
| How long an erase takes on this board | Open | measure |
| The 8 MB PSRAM is on the same bus (chip select on GPIO 47). The erase resets its bus settings and puts them back at the end | Source: `pimoroni_pico_plus2_w_rp2350.h`, `flash.c` | see next line |
| The PSRAM can not be used during an erase or a write | Inferred from the line above | treat it as unreachable |
| The PSRAM loses its content without power, so a crash that cuts the battery loses the log | General property of RAM | not a crash log by itself |
| `Pico2Target::flash_write()` in `inav` says "saved" and writes nothing | Source: `inav/src/target/pico2_rp2350/pico2_target.cpp` | fix before the Pico is used |

### Ways to log on the Pico
| Way | For | Against |
| :--- | :--- | :--- |
| **Second flash chip or SD card on its own SPI bus** | DMA moves the data, the coroutine gives way, the log survives a crash | extra part; needs a driver |
| PSRAM in flight, flash after landing | no extra part | about 2 minutes at 64 kB/s; lost with the battery |
| All flight code in the 520 KB RAM, the other core writes the program flash | no extra part, survives a crash | the logging core is held during each erase; every interrupt and constant must be in RAM too; whether INAV fits is open |

Recommended: the first. The owner has not decided.

Open-source flight controllers with an RP2350 (looked up 2026-12-27, neither tried): [madflight FC3](https://www.tindie.com/products/madflight/flight-controller-raspberry-pi-rp2350b) on Tindie
(gyro, compass, barometer, power sensors; the page does not say what storage it has) and [Incutec OpenFC](https://hub.allspice.io/AllSpiceMirrors/incutec-OpenFC) (BY25Q128 flash chip for the log, so the first way above).

## Found on the bench or in reviews, and fixed
| Issue | How we know | State |
| :--- | :--- | :--- |
| All float calculations ran in software: a compiler flag was missing | Measured 2026-11-03: 2991 to 3933 reads/s after the fix | fixed, `test_arm_float_abi` |
| The console printed into the GPS receiver's line (both on GP0/GP1) | Measured 2026-11-03 | fixed; GPIO table still has no check for double use |
| Wi-Fi joined on 1 of 3 starts and never tried again | Measured 2026-11-03 | fixed; 4 of 4 starts after it |
| Two SPI drivers took each other's completions, so no IMU data arrived by DMA | Measured 2026-11-03 | fixed |
| The LED code drove GPIO 25, the Wi-Fi chip's select line | Source, 2026-12-22 | fixed; not run on a board |
| The GPS port received nothing, and setting its speed did nothing | Source, 2026-12-22 | fixed; not run on a board |
| Core 1 could sleep through a wake from core 0 | Inferred, 2026-11-04 | fixed; not run on a board |

## Open, to be answered on a board
- [ ] The IMU's data-ready signal never arrived on GP20: wiring or chip setting? Until then there is no true IMU rate for the Pico.
- [ ] Does it start from power-on without a debugger, with Wi-Fi on?
- [ ] Erase time, and the longest gap in the flight code while the other core erases.
- [ ] Why the flight core is slower with Wi-Fi on the other core.
- [ ] INAV's size on the Pico: flash and RAM.
- [ ] The RP2350 errata list has not been checked against our pins and drivers.
