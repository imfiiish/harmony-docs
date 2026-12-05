---
title: "Sensor Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-sensor-overview
fileName: atomic-sensor-overview
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Device Management > Sensor"
updated: "2026-11-19 02:50:24"
---
# Sensor Overview

#### Sensor Type

System sensors are device abstraction concepts that allow applications to access underlying hardware sensors. You can use the [Sensor APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor) to subscribe to sensor data and develop algorithms based on the data to create various types of applications, such as compass, sports and health, and games.

| Type | Sensor | Description | Usage |
| --- | --- | --- | --- |
| ACCELEROMETER | Acceleration sensor | Measures the acceleration (including the gravity acceleration) applied to a device on three physical axes (X, Y, and Z), in the unit of m/s2. | Measures the acceleration of device motion. |
| GYROSCOPE | Gyroscope sensor | Measures the rotation angular velocity of a device on three physical axes (X, Y, and Z), in the unit of rad/s. | Measures the rotation angular velocity. |
| ORIENTATION | Orientation sensor | Measures the orientation angle of the screen around three physical axes (z, x, and y), in rad. | Measures the three orientation angles of the screen. |

#### Working Principles

The following modules work cooperatively to implement HarmonyOS sensors: Sensor API, Sensor Framework, Sensor Service, and HDF.

**Figure 1** HarmonyOS sensors

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/yb8YduPUS1ipsGi8nnlmFw/en-us_image_0000002787187374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F9FCC7E18A1FD83D4002593B16113224F5C1D2D173A2DD8AA54F1741535F292)

1. Sensor API: provides APIs for performing basic operations on sensors, including querying the sensor list, subscribing to or unsubscribing from sensor data, and executing control commands. This module makes application development simpler.
2. Sensor Framework: manages sensor data subscription, creates and destroys data channels, subscribes to or unsubscribes from sensor data, and implements communication with the Sensor Service module.
3. Sensor Service: interacts with the HD_IDL module to receive, parse, and distribute data, manages foreground and background policies and sensors of a device, and controls sensor permissions.
4. HDF layer: selects proper policies based on the hardware first in first out (FIFO) and frequency, and adapts to different devices.

#### Constraints

1. To obtain data of the following sensors, you must request the required permissions.
  | Sensor | Permission | Sensitivity | Description |
  | --- | --- | --- | --- |
  | Acceleration sensor, uncalibrated acceleration sensor, and linear acceleration sensor | ohos.permission.ACCELEROMETER | system_grant | The permission allows an application to read data from acceleration sensors, uncalibrated acceleration sensors, and linear acceleration sensors. |
  | Gyroscope sensor and uncalibrated gyroscope sensor | ohos.permission.GYROSCOPE | system_grant | The permission allows an application to read data from gyroscope sensors and uncalibrated gyroscope sensors. |
2. The **on** and **off** APIs work in pairs. If listening for sensor data is no longer needed, call the **off** API to disable event listening.
