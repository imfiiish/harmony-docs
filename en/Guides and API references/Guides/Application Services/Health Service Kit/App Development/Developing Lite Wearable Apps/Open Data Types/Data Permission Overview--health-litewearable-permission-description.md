---
title: "Data Permission Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-permission-description
fileName: health-litewearable-permission-description
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types"
updated: "2026-12-02 11:49:38"
---
# Data Permission Overview

Permissions are required for reading and writing health and fitness data and for managing workouts. For details about how to apply for the permissions, please refer to [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply). The following lists the permissions for each data type.

#### Lite Wearable

| Permission | Permission Field and Value | Description |
| --- | --- | --- |
| Workout | scopes: ['https://www.huawei.com/healthkit/workout'] | Enables workouts. Once granted, the app can manage workout-related switches. |
| Workout summary read permission | readDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY] | Allows the app to read workout summary data. |
| Workout summary write permission | writeDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY] | Allows the app to write workout summary data. |

- To read/write workout records, apply for the workout summary read/write permission.
- To read/write workout records and associate them with the corresponding details, apply for the workout record read/write permission.
- To start and manage workouts, apply for the workout permission.
