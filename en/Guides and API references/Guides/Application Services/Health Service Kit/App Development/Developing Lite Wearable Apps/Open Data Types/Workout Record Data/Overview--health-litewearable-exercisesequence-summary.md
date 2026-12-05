---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-exercisesequence-summary
fileName: health-litewearable-exercisesequence-summary
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Overview

A workout record represents a continuous exercise session and consists of the workout type, app information, time range, associated detailed data, and associated statistical data. Examples include outdoor running and cycling sessions.

You can call the API for [querying workout record data](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstorereaddata) to obtain workout record data from the HUAWEI Health app.

For details about the workout record data model, please refer to [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#exercisesequence).

Workout record type constant: [exerciseSequenceHelper.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant)

#### OAuth Scope

Apply for the following scopes on the Console of HUAWEI Developers:

**Activity records** > **Activity record**

**Activity records** > **Activity**

- To read/write workout records, apply for the workout summary read/write permission.
- To read/write workout records and associate them with the corresponding details, apply for both the workout summary read/write permission and the workout details read/write permission.

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstorereaddata) | Minute-level | Lite wearables (sports watches) |
