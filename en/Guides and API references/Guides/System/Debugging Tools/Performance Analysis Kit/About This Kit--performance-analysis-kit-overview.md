---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-overview
fileName: performance-analysis-kit-overview
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit"
updated: "2026-12-02 11:52:41"
---
# About This Kit

Performance Analysis Kit provides the event, log, and tracing analysis tools to help you check the running status of your application for further behavior, fault, security, and statistical analysis.

Performance Analysis Kit provides a collection of capabilities for improving application quality. For details, see [Application Quality Overview](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-quality-overview).

#### When to Use

- Application debugging: provides the HiLog functionality to help you record and obtain log information for fault analysis.
- Fault locating: provides log, event, and tracing information related to reliability, performance, power consumption, and distributed faults.
- Online monitoring: provides log, event, and tracing APIs to help you record and analyze the running status of your application.
- Grayscale collection: works with the cloud side to enable full fault log collection on a small number of selected devices and upload the logs to the cloud, providing more detailed fault information to help you better locate faults.

#### Available Capabilities

- [Fault detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fault-detection-overview): provides the capability of detecting application stability faults, including the crash, address sanitizer, application freeze, resource leak, and task timeout events.
- [Power consumption detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-detection): provides the capability of detecting abnormal application power consumption, such as high CPU load.
- [Performance detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perf-detection): provides the capability of detecting application performance exceptions, such as time-consuming application launches and scrolling frame loss.
- [HiLog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-guidelines-arkts): provides the capability of recording and obtaining logs.
- [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-intro): provides the capability of recording fault, behavior, security, and statistical events, subscribing to system events, and setting data processors for data upload.
- [HiTraceMeter](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hitracemeter-intro) and [HiTraceChain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hitracechain-intro): provide the capabilities of performance tracing and cross-thread and cross-process distributed tracing.
- [HiChecker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hichecker-guidelines-arkts): provides the capability of detecting time-consuming application thread calls and ability resource leaks.
- [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidebug-guidelines): provides the capability of obtaining application and system resource usage.
- [HiCollie](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hicollie-guidelines-ndk): provides the capability of detecting service thread task execution timeout and reporting timeout events.
- [ErrorManager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/errormanager-guidelines) and [AppRecovery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apprecovery-guidelines): provide the capability of capturing application runtime exceptions and restoring the startup status and data after an application exits unexpectedly.
- [App grayscale collection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiretrieval-intro): provides the app grayscale collection capability, allowing you to enable full log collection on a small number of selected devices to obtain more detailed fault logs and better locate faults.
- Command line tools for debugging the system and applications: [hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc), [HiLog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog), [HiDumper](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper), [HiTrace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hitrace), [HiPerf](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiperf), and [hiprofiler](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiprofiler).

#### Features

**Hassle-free APM System Setup**

- Provides [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidebug-guidelines), [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-intro) and [HiLog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-guidelines-arkts) APIs to build an Application Performance Management (APM) SDK on the device for interconnection with the APM developed by vendors.
- Provides [HiAppEvent system events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/event-subscription-overview#system-events) and [application events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/event-subscription-overview#application-events) for subscribing to events (such as crash and application freeze events) triggered during application running, and quickly records and collects event information required for O&M.

**Powerful Exception Detection and Handling Mechanism**

- Provides a comprehensive application quality detection mechanism, including [fault detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fault-detection-overview), [performance detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perf-detection) and [power consumption detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-detection).
- Provides simplified, standard, and complete exception logs to accurately record exception propagation paths.
- Provides a comprehensive exception detection mechanism to detect exceptions in real time, notify the application of exceptions, and automatically restart the application.
- Provides the grayscale collection capability, which selects a small number of devices to precisely collect full fault logs for specific faults, balancing app performance and fault locating requirements.

**Comprehensive Basic Maintenance and Debugging Capabilities**

- Classifies logs by level and category and supports multiple languages, privacy processing, and traffic control.
- Provides a complete event framework and mechanisms for event logging, recording, and reporting.
- Traces process tracks for performance analysis.

#### Emulator Support

Some capabilities of this Kit are supported on the Emulator, with the following differences from physical devices:

- For Cpp Crash (process crash) detection in fault detection, log specifications differ. The x86 Emulator does not support collecting mixed JS stacks, and the logs do not contain the submitter thread stack field.
- Resource Leak detection and AddrSanitizer (out-of-bounds memory access) detection in fault detection are not supported.
- Power consumption detection and performance detection are not supported.
- Event subscription does not support time-consuming launch events, scrolling frame loss events, high CPU load events, battery usage statistics events, or audio jank events.
- The hdc command-line tool does not support USB debugging or wireless debugging.
- The hilogtool command-line tool is not supported.
- The hiperf command-line tool supports performance data collection only for certain event types. Run the hiperf list sw and hiperf list tp commands to query the supported event types.
- The hiprofiler command line tool is not supported.
- For details, please refer to Differences Between the Emulator and the Real Device.
