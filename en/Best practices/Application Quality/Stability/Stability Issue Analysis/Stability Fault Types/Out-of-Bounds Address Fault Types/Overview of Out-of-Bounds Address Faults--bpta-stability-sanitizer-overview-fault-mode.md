---
title: "Overview of Out-of-Bounds Address Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-sanitizer-overview-fault-mode
fileName: bpta-stability-sanitizer-overview-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:53:41"
---
# Overview of Out-of-Bounds Address Faults

#### Introduction

During app running, problems such as incorrect memory boundary calculation, improper object lifecycle management, disordered resource ownership, and multi-thread concurrency conflicts may cause serious risks. As a result, the program may access invalid addresses, damage memory data, or incorrectly use system resources. Such problems are often intermittent, difficult to reproduce, and not the first onsite fault. In severe cases, data exceptions, function failures, or even app crashes may occur.

This topic systematically describes common fault scenarios, log characteristics, analysis procedures, and solutions, helping you quickly identify fault types and locate abnormal code based on fault logs. This topic covers fault detection capabilities such as Hardware-assisted AddressSanitizer (HWASan), AddressSanitizer (ASan), GWP-ASan Will Provide Allocation SANity (GWP-ASan), ThreadSanitizer (TSan), Undefined Behavior Sanitizer (UBSan), and file descriptor sanitizer (fdsan), and focuses on the following seven fault modes:

- Out-of-bounds memory access faults: Both heap and stack memory objects have a specific valid address range. An index calculation error may cause the program to read or write an address outside the object boundary, resulting in out-of-bounds memory access, data exceptions, or app crashes. After HWASan, ASan, or GWP-ASan is enabled, information such as the abnormal address, access size, and call stack can be recorded during out-of-bounds access. This topic describes the log characteristics and locating methods of such faults based on typical cases of HWASan, ASan, and GWP-ASan.
- Access faults after memory release: After heap memory release or the end of the stack variable lifecycle, the original pointer becomes invalid. If the program continues to read or write memory using the invalid pointer, access after memory release occurs. Such problems may result in reading incorrect data, causing service exceptions. They may also damage other valid memory, causing the app to crash at other locations later, making it difficult to locate the problem. After HWASan, ASan, or GWP-ASan is enabled, the system can detect the exception when accessing invalid memory and record the abnormal access, memory allocation, and memory release call stacks. This topic describes the log characteristics and locating methods of such faults based on typical cases of HWASan, ASan, and GWP-ASan.
- Repeated memory release faults: After a block of memory is released, if the program releases the memory again through the original pointer or another alias pointer, the heap memory will be repeatedly released. Such problems may corrupt the heap memory management structure, causing an immediate app crash or random exceptions elsewhere in subsequent program locations, making it difficult to trace the fault at the scene. After HWASan, ASan, or GWP-ASan is enabled, the system can detect the exception when repeated release occurs and record the call stacks for memory allocation, first release, and repeated release. This topic describes the log characteristics and locating methods of such faults based on typical cases of HWASan, ASan, and GWP-ASan.

- Abnormal memory release faults: The start address of a valid heap memory object must be passed for memory release. If the passed address is an offset address, an uninitialized pointer, a wild pointer, or a non-heap memory address, the memory will be illegally released. Such problems may directly trigger a crash in the release API, or may corrupt the heap memory management structure. Subsequently, the problem is exposed during memory allocation or release in other modules, making it difficult to trace the fault at the scene. After ASan or GWP-ASan is enabled, the system can detect exceptions during invalid release and record the call stack at the scene. This topic describes the log characteristics and locating methods of such faults based on typical cases of ASan and GWP-ASan.
- Invalid file handle closing faults: An invalid file handle closing occurs when an incorrect object closes a file handle, a file handle is repeatedly closed, or a file descriptor is mixed up with the FILE* API. Such problems may cause file read/write failures, incorrect release of other resources, or app crashes. After fdsan is enabled, the system can verify the actual owner and expected owner of a file descriptor and record related information. This topic describes the log characteristics and locating methods of such problems based on typical cases such as repeated handle release.
- Undefined abnormal access faults: If a program violates the C/C++ language specifications during execution, such as division by zero, use of unaligned addresses, or value conversion overflow, undefined behavior may be triggered. The execution result of such problems is unpredictable, which may cause data exceptions, function exceptions, or app crashes. After UBSan is enabled, undefined behavior can be detected during the running phase, and information such as the exception type and code location can be recorded. This topic describes the log characteristics and locating methods of such problems based on typical cases.
- Abnormal data access faults due to data race: When multiple threads do not correctly synchronize and concurrently access the shared memory, or when the thread synchronization and signal processing mechanisms are incorrectly used, data race and concurrent access exceptions may occur. Such problems may cause data errors or app crashes, and are difficult to reproduce stably due to the impact of the thread execution sequence. After TSan is enabled, the conflicting threads and their call stacks can be recorded. This topic describes the log characteristics and locating methods of such problems based on cases such as multi-thread read/write conflicts, use-after-free, signal processing exceptions, and illegal unlocking.

#### Fault Detection Mechanisms

HarmonyOS provides fault detection capabilities such as HWASan, ASan, GWP-ASan, TSan, UBSan, and fdsan, covering the entire lifecycle from development, testing, to O&M. These capabilities can be used to detect memory access exceptions, data race between multiple threads, undefined behavior, and file descriptor exceptions. The following table describes the fault detection capabilities.

| Capability | Overview | Failure Type | Usage Scenario |
| --- | --- | --- | --- |
| **HWASan** | The ARM64 Top Byte Ignore (TBI) feature is used to set tags for pointers and memory based on compilation instrumentation and memory tagging mechanisms, and check whether the tags match during access. | Heap/Stack memory overwriting, access after heap/stack memory release, repeated heap memory release, and illegal heap memory release. | Development |
| **ASan** | Based on compilation instrumentation and shadow memory mechanisms, a red zone is set around the memory object boundary, and the memory status is recorded using shadow memory. During memory read/write, once the red zone or released memory is accessed, an exception is immediately triggered and a fault log is generated. | Heap/Stack memory overwriting, access after heap/stack memory release, repeated heap memory release, and illegal heap memory release. | Development |
| **GWP-ASan** | Heap allocations are intercepted through probabilistic sampling, placed into a protected memory pool, and the heap allocation and release information is recorded. | Heap memory overwriting, access after heap memory release, repeated heap memory release, and illegal heap memory release. | O&M |
| **TSan** | Based on compilation instrumentation and runtime access tracing, it records multi-thread memory access and synchronization relationships to detect concurrency exceptions. | Multi-thread data race, lock error detection, and condition variable error detection. | Development |
| **UBSan** | Instrumentation is performed during compilation to check for undefined behavior that violates C/C++ language specifications during program execution. | Integer overflow, unaligned access, abnormal type conversion, and division by zero. | Development |
| **fdsan** | Based on the file descriptor ownership flag mechanism, when a file descriptor is closed, it checks whether the closing party matches the expected owner. | Repeated closing of handles. | O&M |

#### Log Specifications

After detecting an out-of-bounds address, HarmonyOS generates the corresponding fault log. Logs typically contain basic process information, exception descriptions, and call stacks. Some logs also record information such as register snapshots and memory mappings. You can locate issues based on the key log fields of different detection capabilities.

For details about out-of-bounds address logs, see [Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#log-specifications).

#### How to Obtain Logs

HarmonyOS provides multiple methods for obtaining fault logs, including those in the development and O&M states. You can select a method based on the current development phase.

For details about how to obtain out-of-bounds address logs, see [How to Obtain Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#how-to-obtain-logs).

#### Out-of-bounds Address Events

HarmonyOS provides the out-of-bounds address event subscription capability through HiAppEvent. The app calls the [addWatcher()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher) API of HiAppEvent to subscribe to out-of-bounds address events. When the system detects an exception, it generates the corresponding event information and fault logs, and calls back the event to the app through HiAppEvent. You can obtain fault logs based on information such as the fault type and log path in the event and analyze the problem.

For details about the fields in the out-of-bounds address event, see [Event Fields](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events#event-fields).

For details about the event subscription mechanism, see [Event Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent).

For details about how to subscribe to out-of-bounds address events (ArkTS), see [Subscribing to Address Sanitizer Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-arkts).

For details about how to subscribe to out-of-bounds address events (C/C++), see [Subscribing to Address Sanitizer Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-ndk).
