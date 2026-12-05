---
title: "UI Stability Issue Analysis Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-stability-guide
fileName: arkts-stability-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Stability Issue Debugging"
updated: "2026-12-02 11:50:13"
---
# UI Stability Issue Analysis Overview

This topic explains the concepts and classification of stability issues, and provides guidance for locating stability issues using system debugging capabilities and tools.

Application stability issues include application crashes, application freezes, and application resource leaks. Performance issues are not classified as stability issues. For details about performance issues, see [High-Performance UI Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-performance-overview).

#### Application Crash

Application crashes, also referred to as unexpected application exits, occur when an application terminates unexpectedly during runtime. They are typically caused by the following factors:

- Unhandled JavaScript exceptions, such as TypeError and ReferenceError.
- Unhandled native exceptions, such as SIGSEGV and SIGABRT.
- System resource limitations, such as insufficient memory and exhausted file handles or thread handles.
- Application UI freezes.

This document focuses on the first two categories: JavaScript crashes and C++ crashes. Other types are covered under application resource leaks and freezes.

#### JavaScript Crash (jscrash)

When a JavaScript crash occurs, the FaultLogger module collects fault information. For details about how to obtain logs, see [Obtaining Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines#obtaining-logs).

Reference materials:

- JS Crash (Process Crash) Detection

#### C++ Crashes (cppcrash)

When a C++ crash occurs, the FaultLogger module collects fault information. For details about how to obtain logs, see [Obtaining Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#obtaining-logs).

Reference materials:

- C++ Crash (Process Crash) Detection
- Address Sanitizer Detection

#### Application Freeze

Application freezes, also known as application unresponsiveness, occur when an application becomes unresponsive to user interactions. The following materials provide guidance for analyzing application freeze issues:

- Application Freeze Detection
- Task Timeout Detection

#### Application Resource Leak

The following materials provide guidance for analyzing application resource leak issues:

- Resource Leak Event Overview
- Subscribing to Resource Leak Events (ArkTS)
- Subscribing to Resource Leak Events (C/C++)
