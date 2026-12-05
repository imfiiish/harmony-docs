---
title: "Out-of-Bounds Address Issue Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-illegal-way
fileName: bpta-stability-address-illegal-way
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Crash Issue Analysis"
updated: "2026-11-23 13:53:59"
---
# Out-of-Bounds Address Issue Analysis

#### Introduction

An out-of-bounds address issue refers to the access to an invalid address. As a result, the program runs abnormally and the app may crash. Common causes include use after free, double-free, stack-overflow, and heap-overflow. As app crash logs are limited and not the first crash site, it is difficult to locate out-of-bounds address issues. Typically, you can use detection tools such as ASan, HWASan, and GWP-ASan to obtain more memory operation information. Since API version 13, HWASan is recommended for analyzing out-of-bounds address issues. For details, see [HWASan: Detecting Memory Errors](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection).

This document describes the detection capability for out-of-bounds address issues and the approach to locating and analyzing such issues.

#### Detection Capability

Currently, the system provides detection tools such as ASan, HWASan, and GWP-ASan to help apps resolve out-of-bounds address issues. For details about these tools and the types of issues they can detect, see [ASan: Detecting Memory Errors](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-asan-detection) and *Using GWP-ASan to Detect Memory Errors*.

#### Troubleshooting

#### Out-of-Bounds Address Issue Locating Process

As shown below, the symptom of an out-of-bounds address issue in an app is usually a crash, and the crash stack may not be the first site of the fault, but the stack of the victim. Therefore, analyzing this type of issue is challenging and often relies on reproducing the issue in the skynet version.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/8m9EaufaRjymmTHUPxW7_w/en-us_image_0000002824005259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC53D9871CC5080374C33C5307532B870E206D748435CC8039090BF9CE39644E)

The following is a general analysis process for memory corruption issues, aiming to improve the efficiency of detecting and locating such issues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/LbPWnBVmTLuG8HKghpFEwA/en-us_image_0000002795565224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=38A28F7D08148245D94FD66839A633B6701DFD371B0284AC1305598FF36DFBD4)

**Step 1: Analyze the issue type.**

Identify the type of the C++ cash issue and check whether it is caused by an out-of-bounds address issue. Generally, you need to provide the assembly code (it is recommended to check the assembly code because C++ hides too many details), memory analysis, and the lifecycle of the memory in the code. For details, see [Out-of-Bounds Address Cases](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-scenario-stability-address-sanitizer).

**Step 2: Analyze the scenario.**

1. User scenario: Based on the logs, crash stack (error cause), and app processing logic, analyze the scenario where the user or tester triggers the problem (which pages, controls, and functions are involved). For example, the user taps to switch from page 1 to page 2 of the app, or a process crashes during startup in the preceding case. Analyze the scenario where the code enters this process. It is recommended that you extract commonalities based on multiple logs. Understanding the scenario helps you determine which parts of the code are used in this process, perform targeted tests, and add maintenance and debugging and skynet instrumentation to the code.
2. Abnormal thread analysis: Most memory allocators (such as jemalloc and scudo) are thread-affinity. The memory released by the previous thread is preferentially allocated to the next thread. Therefore, if the thread that crashes is highly focused, the cause is also related to the services running on the thread. This also helps you find the scenario.

**Step 3: Analyze memory features.**

The analysis includes the memory size, offset of the memory corruption point in the memory block, and characteristics of the memory corruption value. It is best to extract common features from multiple logs.

**Identify the faulty memory.**

There may be two types of incorrect memory usage:

1. The address is directly obtained from a memory block, but the address is incorrect. For example, a value is dereferenced from this and stored in x0, and then dereferenced again. If the second line fails, the value in this is incorrect.
  ```
  LDR       X0, [this] // ARM64 architecture example. The X0 register stores the value of the this pointer.
  LDR       X8, [X0]   // ARM64 architecture example. The X8 register stores the value pointed to by the X0 register.
  ```
  Possible causes:
  - Out-of-bounds address: The memory of this has been released by the current module and filled with new content by a new allocation. (It is common.)
  - Out-of-bounds address: The memory of this is still held by the current module, but the content is modified by other code. (It is common.)
  - Compatibility: The data structure definitions are inconsistent. (It is rare but inevitable.)
  - Component issues: DDR and SOC issues (It is rare.)
2. The address is calculated. During the calculation, some parameters are obtained from a certain memory. If the calculation result is incorrect, the parameters must be incorrect.
  As shown in the following figure, IDA (disassembly tool) displays a typical function pointer array operation. **w8** is an array subscript, starting from 1. x9 is dereferenced by **reference**. If **blr x8** is faulty, the value of **x9[x8]** is incorrect. If **ldr x8, [x9,x8,LSL#3]** is faulty, the address of **x9[x8]** is invalid.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/exWmuELSQK6Gm0-5j7LVng/en-us_image_0000002824005261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD33C057740E874CDB492BF88123DA7F599E6D5AA04F3BF2F3B16C04FAA7FAD7)

**Find the size of the faulty memory:**

In the sizeclass allocator, the size is important information. Filtering the stack of the memory size helps quickly filter and improve the locating efficiency.

The following uses the native memory allocator jemalloc as an example. The memory statistics layout is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/ocvIbCftSvOtexQTcwiZfA/en-us_image_0000002795565226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7DF2E87CC5A3FF3547C001831F8154454DFFFC4A8447517C4DC776BD886283A)

Assume that the memory corruption size is 32 bytes. The red box on the right of the preceding figure indicates that 128 32-byte memory blocks are squeezed on one page, which is exactly 32 × 128 = 4096 bytes. Similarly, every 256 80-byte memory blocks are squeezed onto five pages, that is, 80 × 256 = 20480 = 4096 × 5. Memory blocks of 17 to 32 bytes are allocated from the memory page of the 32-byte size class. That is, if an overflow occurs, the memory blocks before and after the overflow are most likely 32 bytes. Therefore, the victim is 32 bytes. If a use-after-free (UAF) occurs, the freed memory will be taken by another applicant of 17 to 32 bytes, and this applicant becomes the victim.

**Step 4: Deploy test cases.**

Provide suggestions on test scenarios and predict the test deployment scale based on scenario analysis.

1. Goal: Tests for complex issues often need to be classified and segmented. There are several types:
  1. Reproduce the issue to find the scenario and check whether the test case is valid.
  2. After more locating information is added, reproduce the issue to prove or exclude a suspected direction.
  When a goal is attained, develop a strategy as soon as possible to achieve the next goal. For example, if the added logs have proved that the input parameters are incorrect, you need to find the parameter transfer module to analyze the process and provide maintenance, debugging, and test solutions.
2. Case: The out-of-bounds address access issue is related to specific code. Therefore, the fault code needs to be executed in the app case.
  The most common case is the UI random-based test. However, the random-based test is inefficient, and cases need to be customized based on the scenario and memory features. In addition, app issues are often related to memory destruction. Therefore, focus on scenarios such as page exit and resource closure.
3. Scale: Developers should understand the crash occurrence frequency to estimate the required test resources.
  For example, if the APR of a crash issue is 10 (10 occurrences per 1,000 hours), it means that the issue recurs once every 100 hours. In comprehensive scenarios such as lab tests and beta tests, this issue can be reproduced once every 24 hours on about four phones. If a similar crash does not occur after 24 to 48 hours of testing on four phones in a targeted reproduction test, it indicates that the test scenario is incorrect. Analyze the efficient scenario based on onsite logs such as HiLog logs.

**Step 5: Deploy the app on the Skynet.**

Determine which .so files have been instrumented in the app process. Instrumentation should be deployed for all .so files on the app side that meet the conditions. The crash call stack generated due to memory corruption is highly random, and repeated reproduction and compilation are time-consuming. Therefore, it is recommended that instrumentation be as comprehensive as possible. The .so files loaded by the process can be determined based on the maps data segment of the crash file. It is recommended that HWASan be used for compilation whenever possible. If there is a static library during the .so file linking, it is recommended that the static library itself also be compiled using HWASan. For details about the instrumentation method, see [Configuring HWASan](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section10791454125320). Then, perform a pressure test based on the deployed cases.

Skynet version of the app: version compiled after the out-of-bounds address detection capability is enabled for the app. For details, see [Out-of-Bounds Access Detection Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-overview).

**Step 6: Analyze logs.**

For out-of-bounds address issues found in the stability test, analyze the root cause based on the issue logs and resolve the issue. Similarly, you can perform reverse analysis based on the out-of-bounds address logs and information such as memory features and scenarios to determine whether the issue is similar to the suspected memory corruption crash.

#### Out-of-Bounds Address Issue Types

For details about common address issue types, see [Address Sanitizer Event Overview-type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events#type).

#### Log Analysis for Out-of-Bounds Address Issues

For log analysis of out-of-bounds address issues, the log flushing process is similar to that of C++ crash logs. For details, see [C++ Crash Issue Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-cpp-way). The detailed steps are as follows:

1. Obtain HWASan to detect and obtain out-of-bounds address issue logs.
2. Obtain the symbol table and locate the line number (use stack and free stack).
3. Analyze the memory operations of the code based on the app code logic.

Example code for out-of-bounds address issues:

Take the stack-buffer-overflow issue as an example. This type indicates that the stack memory read and written by the program exceeds the expected range, causing the program to run abnormally or crash. The specific impacts are as follows:

1. In the out-of-bounds read scenario, when invalid data is read and used, the program runs abnormally.
2. In the out-of-bounds write scenario, valid data is overwritten, and even information (such as stack frame information) that supports fault locating is overwritten.

The sample code for out-of-bounds address issue types is as follows:

```
int AddressOverflowCode(int argc)
{
    int stack_array[99];
    stack_array[1] = 0;
    return stack_array[argc + 100]; // BOOM
}
```

- Log analysis for out-of-bounds address issues

After HWASan is enabled, the reported out-of-bounds address issue log is as follows:

```
==27137==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007fdfd21014 at pc 0x005578a3dad0
READ of size 4 at 0x007fdfd21014 tags: c6/00 (ptr/mem) in thread T0
    #0 0x5578a3dad0  (/data/local/tmp/test.out+0x1ad0)
    #1 0x7fbd30c574  (/lib/ld-musl-aarch64.so.1+0xa0574) (BuildId: 8504e35ee1068ac2f54be5cafe869af6)
    #2 0x5578a3d8b4  (/data/local/tmp/test.out+0x18b4)
Cause: stack tag-mismatch
Address 0x007fdfd21014 is located in stack of thread T0
Thread: T0 0x007600002000 stack: [0x007fdf522000,0x007fdfd22000) sz: 8388608 tls: [0x007fbd45c200,0x007fbd45c8f8)
Previously allocated frames:
  record_addr:0x7fbd21c630 record:0x2102005578a3da1c  (/data/local/tmp/test.out+0x1a1c)
Memory tags around the buggy address (one tag corresponds to 16 bytes):
  0x007efdfd2080: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2090: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd20a0: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd20b0: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd20c0: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd20d0: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd20e0: 00  00  00  00  00  00  00  00  c6  c6  c6  c6  c6  c6  c6  c6
  0x007efdfd20f0: c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6  c6
=>0x007efdfd2100: 0c [00] 00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2110: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2120: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2130: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2140: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2150: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2160: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2170: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
  0x007efdfd2180: 00  00  00  00  00  00  00  00  00  00  00  00  00  00  00  00
Tags for short granules around the buggy address (one tag corresponds to 16 bytes):
  0x007efdfd20f0: ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..
=>0x007efdfd2100: c6 [..] ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..
  0x007efdfd2110: ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..  ..
See https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html#short-granules for a description of short granule tags
Registers where the failure occurred (pc 0x005578a3dad0):
    x0  c600007fdfd21014  x1  c600007fdfd20e84  x2  0000007fdfd21010  x3  0000000000006000
    x4  0000007fdfd20fdc  x5  0000007fdfd20fdc  x6  0000000033313732  x7  3a6b636174735f6c
    x8  0000000000000000  x9  0200007efdfd20e8  x10 c600007fdfd20e80  x11 0000000000000065
    x12 000000000000000c  x13 0101010101010101  x14 0000000000000002  x15 0000000000000000
    x16 0000007fbc3a74ac  x17 0000000000000007  x18 0000000000000000  x19 0000007fdfd210a8
    x20 0200007700000000  x21 0000005578a3d9f4  x22 0000007fdfd210b8  x23 00000000000000f0
    x24 0000007fbd45c060  x25 0000007fbd459140  x26 0000007fbd45c988  x27 0000000000000001
    x28 0000007fbd45c0b0  x29 0000007fdfd21020  x30 0000005578a3dad4   sp 0000007fdfd20e70
SUMMARY: HWAddressSanitizer: tag-mismatch (/data/local/tmp/test.out+0x1ad0)
==27137==End Hwasan report
```

The corresponding log structure is as follows. Take stack **#0** as an example. You can use the decompilation tool [llvm-addr2line](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-cpp-way#section14952241528) and enter the offset **0x1ad0** of the address to parse the corresponding source code line number.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/fiJCmvjJQoiHlVGylerpew/en-us_image_0000002795565222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A770E08C3069CF5405EB65352DA338E481A41C7B9F11FB681D9D82D0550992FC)
