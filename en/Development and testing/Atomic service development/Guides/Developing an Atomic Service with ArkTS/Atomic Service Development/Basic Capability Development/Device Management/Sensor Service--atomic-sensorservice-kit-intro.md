---
title: "Sensor Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-sensorservice-kit-intro
fileName: atomic-sensorservice-kit-intro
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Device Management"
updated: "2026-11-19 02:50:17"
---
# Sensor Service

#### When to Use

Sensor Service Kit enables applications to obtain raw data from sensors and provides haptic control capabilities.

- The sensor module provides an abstraction for applications to access underlying hardware sensors. You can subscribe to sensor data through the relevant APIs provided by the sensors and develop various types of applications based on the sensor data, such as compass, sports and health, and games.
- The vibration module maximizes the capabilities of motor hardware and enables integrated vibration and interaction design by extending motor services. It delivers a refined and integrated vibration experience as well as differentiated experiences, improving interaction efficiency and ease of use, enhancing user experience, and strengthening brand competitiveness.

#### Constraints

#### Sensor

- To use sensor functions, ensure that the device where your application runs has the required sensor components.
- To obtain data of certain sensors, you need to request the required permissions.
- The APIs for subscribing to and unsubscribing from sensor data work in pairs. If you do not need sensor data, call the unsubscription API to stop data reporting.

#### Vibrator

- To use vibrator functions, ensure that the device where your application runs has the required components.
- To use vibrators, you need to request the required permissions.
