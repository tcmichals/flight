# Where our code comes from

Made by `tools/upstream.py table`. Do not edit.

| Function | From | State | Requirement | Why | Ours |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `pt1FilterInit` | inav `common/filter.c` | same | SPEC-IR-07 | main low pass | `src/gyro_filters.hpp` |
| `pt1FilterApply` | inav `common/filter.c` | same | SPEC-IR-07 | main low pass | `src/gyro_filters.hpp` |
| `pt1FilterUpdateCutoff` | inav `common/filter.c` | same | SPEC-IR-07 | main low pass | `src/gyro_filters.hpp` |
| `biquadFilterInit` | inav `common/filter.c` | same | SPEC-IR-07 | notch filters; only the notch type is used here | `src/gyro_filters.hpp` |
| `biquadFilterUpdate` | inav `common/filter.c` | same | SPEC-IR-07 | notch filters; only the notch type is used here | `src/gyro_filters.hpp` |
| `biquadFilterApplyDF1` | inav `common/filter.c` | same | SPEC-IR-07 | notch filters; only the notch type is used here | `src/gyro_filters.hpp` |
| `luluFilterInit` | inav `common/lulu.c` | same | SPEC-IR-07 | removes single spikes; off by default | `src/gyro_filters.hpp` |
| `luluFilterApply` | inav `common/lulu.c` | same | SPEC-IR-07 | removes single spikes; off by default | `src/gyro_filters.hpp` |
| `luluFilterPartialApply` | inav `common/lulu.c` | same | SPEC-IR-07 | removes single spikes; off by default | `src/gyro_filters.hpp` |
| `fixRoad` | inav `common/lulu.c` | same | SPEC-IR-07 | removes single spikes; off by default | `src/gyro_filters.hpp` |
| `gyroDataAnalyseStateInit` | inav `flight/gyroanalyse.c` | same | SPEC-IR-07 | finds the vibration frequencies; our own FFT, because INAV's is for ARM microcontrollers | `src/gyro_filters.hpp` |
| `gyroDataAnalysePush` | inav `flight/gyroanalyse.c` | same | SPEC-IR-07 | finds the vibration frequencies; our own FFT, because INAV's is for ARM microcontrollers | `src/gyro_filters.hpp` |
| `gyroDataAnalyse` | inav `flight/gyroanalyse.c` | same | SPEC-IR-07 | finds the vibration frequencies; our own FFT, because INAV's is for ARM microcontrollers | `src/gyro_filters.hpp` |
| `gyroDataAnalyseUpdate` | inav `flight/gyroanalyse.c` | same | SPEC-IR-07 | finds the vibration frequencies; our own FFT, because INAV's is for ARM microcontrollers | `src/gyro_filters.hpp` |
| `computeParabolaMean` | inav `flight/gyroanalyse.c` | same | SPEC-IR-07 | finds the vibration frequencies; our own FFT, because INAV's is for ARM microcontrollers | `src/gyro_filters.hpp` |
| `dynamicGyroNotchFiltersInit` | inav `flight/dynamic_gyro_notch.c` | same | SPEC-IR-07 | notches that follow the vibration | `src/gyro_filters.hpp` |
| `dynamicGyroNotchFiltersUpdate` | inav `flight/dynamic_gyro_notch.c` | same | SPEC-IR-07 | notches that follow the vibration | `src/gyro_filters.hpp` |
| `dynamicGyroNotchFiltersApply` | inav `flight/dynamic_gyro_notch.c` | same | SPEC-IR-07 | notches that follow the vibration | `src/gyro_filters.hpp` |
| `secondaryDynamicGyroNotchFiltersInit` | inav `flight/secondary_dynamic_gyro_notch.c` | same | SPEC-IR-07 | second pass on the strongest frequency, "3D" mode | `src/gyro_filters.hpp` |
| `secondaryDynamicGyroNotchFiltersUpdate` | inav `flight/secondary_dynamic_gyro_notch.c` | same | SPEC-IR-07 | second pass on the strongest frequency, "3D" mode | `src/gyro_filters.hpp` |
| `secondaryDynamicGyroNotchFiltersApply` | inav `flight/secondary_dynamic_gyro_notch.c` | same | SPEC-IR-07 | second pass on the strongest frequency, "3D" mode | `src/gyro_filters.hpp` |
| `gyroFilter` | inav `sensors/gyro.c` | different | SPEC-IR-07 | same calculation; no DEBUG_LULU output; the first low pass (gyro_anti_aliasing_lpf_hz) stays in INAV | `src/gyro_filters.hpp` |
| `gyroInitFilters` | inav `sensors/gyro.c` | different | SPEC-IR-07 | same calculation; no DEBUG_LULU output; the first low pass (gyro_anti_aliasing_lpf_hz) stays in INAV | `src/gyro_filters.hpp` |
| `gyroUpdateDynamicLpf` | inav `sensors/gyro.c` | different | SPEC-IR-07 | same calculation; no DEBUG_LULU output; the first low pass (gyro_anti_aliasing_lpf_hz) stays in INAV | `src/gyro_filters.hpp` |
| `gyroKalmanInitAxis` | inav `flight/kalman.c` | different | SPEC-IR-10 | same numbers, but it can not get stuck on "not a number" | `src/gyro_filters.hpp` |
| `kalman_process` | inav `flight/kalman.c` | different | SPEC-IR-10 | same numbers, but it can not get stuck on "not a number" | `src/gyro_filters.hpp` |
| `updateAxisVariance` | inav `flight/kalman.c` | different | SPEC-IR-10 | same numbers, but it can not get stuck on "not a number" | `src/gyro_filters.hpp` |
| `targetConfiguration` | inav `target/SITL/config.c` | different | SPEC-IR-02 | our settings | `src/inav_glue.c` |
| `fakeGyroDetect` | inav `drivers/accgyro/accgyro_fake.c` | different | SPEC-IR-02 | values come from IMU packets | `src/inav_glue.c` |
| `fakeAccDetect` | inav `drivers/accgyro/accgyro_fake.c` | different | SPEC-IR-02 | values come from IMU packets | `src/inav_glue.c` |
| `fakeMagDetect` | inav `drivers/compass/compass_fake.c` | different | SPEC-IR-02 | values come from compass packets | `src/inav_glue.c` |
| `gpsFakeHandle` | inav `io/gps_fake.c` | different | SPEC-IR-02 | values come from GPS packets | `src/inav_glue.c` |
| `writeMotors` | inav `flight/mixer.c` | different | SPEC-IR-02 | scales motor[] to DShot and sends a packet; INAV's Linux version is empty | `src/inav_glue.c` |
| `lockMainPID` | inav `target/SITL/target.c` | different | SPEC-IR-02 | always true, one thread runs everything | `src/inav_glue.c` |
| `tcpWritBuf` | inav `drivers/serial_tcp.c` | same | SPEC-IR-12 | INAV's function runs, only the send() inside it never waits | `src/inav_glue.c` |
| `getCheckFuncInfo` | inav `scheduler/scheduler.c` | same | SPEC-IR-03 | INAV's CLI, Configurator and tasks call them | `src/scheduler_abx.c` |
| `getTaskInfo` | inav `scheduler/scheduler.c` | same | SPEC-IR-03 | INAV's CLI, Configurator and tasks call them | `src/scheduler_abx.c` |
| `rescheduleTask` | inav `scheduler/scheduler.c` | same | SPEC-IR-03 | INAV's CLI, Configurator and tasks call them | `src/scheduler_abx.c` |
| `getTaskDeltaTime` | inav `scheduler/scheduler.c` | same | SPEC-IR-03 | INAV's CLI, Configurator and tasks call them | `src/scheduler_abx.c` |
| `schedulerResetTaskStatistics` | inav `scheduler/scheduler.c` | same | SPEC-IR-03 | INAV's CLI, Configurator and tasks call them | `src/scheduler_abx.c` |
| `setTaskEnabled` | inav `scheduler/scheduler.c` | different | SPEC-IR-03 | an on/off mark per task, no queue | `src/scheduler_abx.c` |
| `schedulerInit` | inav `scheduler/scheduler.c` | different | SPEC-IR-03 | an on/off mark per task, no queue | `src/scheduler_abx.c` |
| `taskSystem` | inav `scheduler/scheduler.c` | different | SPEC-IR-03 | load is run time over elapsed time, not waiting tasks | `src/scheduler_abx.c` |
| `scheduler` | inav `scheduler/scheduler.c` | different | SPEC-IR-03 | AbstractX decides what runs; port_run_task() keeps its bookkeeping | `src/scheduler_abx.c` |
| `queueClear` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueSize` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueContains` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueAdd` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueRemove` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueFirst` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `queueNext` | inav `scheduler/scheduler.c` | dropped | SPEC-IR-03 | no queue | `src/scheduler_abx.c` |
| `svfNotchInit` | betaflight `common/filter.c` | same | SPEC-IR-09 | a notch that stays exact while its frequency moves; the sine comes from the C library, Betaflight's is an approximation | `src/steady_notch.hpp` |
| `svfNotchUpdate` | betaflight `common/filter.c` | same | SPEC-IR-09 | a notch that stays exact while its frequency moves; the sine comes from the C library, Betaflight's is an approximation | `src/steady_notch.hpp` |
| `svfNotchApply` | betaflight `common/filter.c` | same | SPEC-IR-09 | a notch that stays exact while its frequency moves; the sine comes from the C library, Betaflight's is an approximation | `src/steady_notch.hpp` |
| `pt1FilterGain` | betaflight `common/filter.c` | same | SPEC-IR-09 | a notch that stays exact while its frequency moves; the sine comes from the C library, Betaflight's is an approximation | `src/steady_notch.hpp` |
| `sdftInit` | betaflight `common/sdft.c` | same | SPEC-IR-09 | spectrum updated with every sample | `src/steady_notch.hpp` |
| `sdftPushBatch` | betaflight `common/sdft.c` | same | SPEC-IR-09 | spectrum updated with every sample | `src/steady_notch.hpp` |
| `sdftWinSq` | betaflight `common/sdft.c` | same | SPEC-IR-09 | spectrum updated with every sample | `src/steady_notch.hpp` |
| `updateEdges` | betaflight `common/sdft.c` | same | SPEC-IR-09 | spectrum updated with every sample | `src/steady_notch.hpp` |
| `dynNotchInit` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `resetState` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `dynNotchPush` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `dynNotchUpdate` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `dynNotchProcess` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `dynNotchFilter` | betaflight `flight/dyn_notch_filter.c` | same | SPEC-IR-09 | ignores peaks that are only noise, finds the frequency between two steps, moves fast to strong peaks | `src/steady_notch.hpp` |
| `getMaxFFT` | betaflight `flight/dyn_notch_filter.c` | dropped | SPEC-IR-09 | for the on-screen display, and for loops slower than 2 kHz | `src/steady_notch.hpp` |
| `resetMaxFFT` | betaflight `flight/dyn_notch_filter.c` | dropped | SPEC-IR-09 | for the on-screen display, and for loops slower than 2 kHz | `src/steady_notch.hpp` |
| `isDynNotchActive` | betaflight `flight/dyn_notch_filter.c` | dropped | SPEC-IR-09 | for the on-screen display, and for loops slower than 2 kHz | `src/steady_notch.hpp` |
| `dynNotchUpdateRateSupported` | betaflight `flight/dyn_notch_filter.c` | dropped | SPEC-IR-09 | for the on-screen display, and for loops slower than 2 kHz | `src/steady_notch.hpp` |
| `gpsConfigure` | inav `io/gps_ublox.c` | unchecked | SPEC-DRV-02 | receiver set-up and restart after silence | `drivers/gps/ublox_gps.hpp` |
| `gpsProtocolStateThread` | inav `io/gps_ublox.c` | unchecked | SPEC-DRV-02 | receiver set-up and restart after silence | `drivers/gps/ublox_gps.hpp` |
| `gpsNewFrameUBLOX` | inav `io/gps_ublox.c` | unchecked | SPEC-DRV-02 | reads the receiver's messages | `drivers/gps/ubx_parser.hpp` |
| `gpsParseFrameUBLOX` | inav `io/gps_ublox.c` | unchecked | SPEC-DRV-02 | reads the receiver's messages | `drivers/gps/ubx_parser.hpp` |
| `gpsMapFixType` | inav `io/gps_ublox.c` | unchecked | SPEC-DRV-02 | reads the receiver's messages | `drivers/gps/ubx_parser.hpp` |
| `icm42605AccAndGyroInit` | inav `drivers/accgyro/accgyro_icm42605.c` | different | SPEC-DRV-01 | same registers, order, values and delays; a soft reset comes first | `drivers/imu/icm42688p.hpp` |
| `icm42605AccRead` | inav `drivers/accgyro/accgyro_icm42605.c` | different | SPEC-DRV-01 | one read for temperature, acc and gyro, so they belong to the same moment | `drivers/imu/icm42688p.hpp` |
| `icm42605GyroRead` | inav `drivers/accgyro/accgyro_icm42605.c` | different | SPEC-DRV-01 | one read for temperature, acc and gyro, so they belong to the same moment | `drivers/imu/icm42688p.hpp` |
| `icm42605DeviceDetect` | inav `drivers/accgyro/accgyro_icm42605.c` | unchecked | SPEC-DRV-01 | finds the chip; ours asks once | `drivers/imu/icm42688p.hpp` |
| `deviceDetect` | inav `drivers/compass/compass_hmc5883l.c` | same | SPEC-DRV-03 | the compass on the A7Z; waits do not block | `drivers/mag/hmc5883l.hpp` |
| `hmc5883lInit` | inav `drivers/compass/compass_hmc5883l.c` | same | SPEC-DRV-03 | the compass on the A7Z; waits do not block | `drivers/mag/hmc5883l.hpp` |
| `hmc5883lRead` | inav `drivers/compass/compass_hmc5883l.c` | same | SPEC-DRV-03 | the compass on the A7Z; waits do not block | `drivers/mag/hmc5883l.hpp` |
