---
title: "Detecting App Crash Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-runtime-crash-detection
fileName: bpta-stability-runtime-crash-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Runtime-State Stability Detection > Detecting Application Abnormal Exit Issues"
updated: "2026-11-23 13:53:41"
---
# Detecting App Crash Issues

An app crash refers to an unrecoverable exception that occurs during the running of an app process, causing the process to exit unexpectedly. Currently, app crashes occur in the following scenarios:

1. Native code does not process crash exception signals, and C++ crash logs are generated. For details about the detection method, see C++ Crash (Process Crash) Detection. For details about crash exception signals, see Crash Signals.
2. ArkTS/JavaScript code does not process exceptions, and JavaScript crash logs are generated. For details about the detection method, see JS Crash (Process Crash) Detection.
