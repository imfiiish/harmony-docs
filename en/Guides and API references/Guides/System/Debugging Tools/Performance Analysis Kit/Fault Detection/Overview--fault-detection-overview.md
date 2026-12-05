---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fault-detection-overview
fileName: fault-detection-overview
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Fault Detection"
updated: "2026-12-02 11:53:00"
---
# Overview

Performance Analysis Kit provides comprehensive capabilities such as fault detection and exception handling. As faults vary in causes and symptoms, application stability deteriorates, affecting application development efficiency, delivery costs, and user experience. Therefore, you need to improve quality by designing a fault management system, which includes the detection, analysis, locating and rectification of faults, and quality measurement.

To help you quickly locate and rectify app faults, this topic describes the detection principles, log specifications, log obtaining methods, and constraints of faults such as process crash, address out-of-bounds, app freeze, resource leak, task execution timeout, and app termination.

The following faults cause unexpected application or system process exit:

1. Native code does not process crash exception signals, and C++ crash logs are generated. For details, see [Cpp Crash (Process Crash) Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines).
2. JS/ArkTS code does not process exceptions, and JS crash logs are generated. For details, see [JS Crash (Process Crash) Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines).
3. The application is freezing and AppFreeze logs are generated. For details, see [Application Freeze Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines).
4. The application process is terminated by the system, and the application exits unexpectedly. For details, see [Application Killed Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appkilled-guidelines).
