---
title: "HiCollie"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie
fileName: capi-hicollie
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Modules"
updated: "2026-12-02 12:02:20"
---
# HiCollie

#### Overview

Provides the capability to detect business thread stuck and jank events, and to report stuck events. The functions of this module support the following:

(1) Register a periodic detection task for application business thread stuck.

(2) Register a callback function for application business thread jank detection.

(3) Report application business thread stuck events.

Use scenarios: locating application jank issues, monitoring thread health status, diagnosing stuck issues during development and debugging, and collecting and analyzing jank data.

**Since**: 12

**System capability**: SystemCapability.HiviewDFX.HiCollie

#### Files

| Name | Description |
| --- | --- |
| [hicollie.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h) | The HiCollie module provides the capability to detect stuck and jank of business threads, and report stuck events. |
