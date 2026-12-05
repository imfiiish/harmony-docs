---
title: "QoS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-qos
fileName: capi-qos
lang: en
section: "Guides and API references > API references > System > Basic Functions > Kernel Enhance Kit > C API > Modules"
updated: "2026-12-02 12:02:17"
---
# QoS

#### Overview

This module provides QoS (Quality of Service) APIs for setting, canceling, and querying the QoS level of a thread, thereby affecting the system's scheduling priority and resource allocation for the thread. It also provides C APIs related to the Gewu Service (on-device AI inference acceleration service) for on-device inference session management. QoS is applicable to scenarios where critical tasks must be distinguished from ordinary tasks by priority and the response performance of critical tasks must be improved, such as real-time audio and video processing, game rendering, and user interaction response. QoS implements priority control by adjusting the thread scheduling policy. For details about the APIs, see [qos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-qos-h).

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [qos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-qos-h) | Declares the C APIs related to QoS and Gewu Service. |
