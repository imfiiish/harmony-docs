---
title: "HWASan: Detecting Memory Errors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection
fileName: bpta-stability-hwasan-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:54:01"
---
# HWASan: Detecting Memory Errors

HWASan is suitable for development-state debugging and stress testing scenarios. For an overview of its capabilities and detection principles, see [Out-of-Bounds Access Detection Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-overview) and [HWASan Detection Principles](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section187526511146).

#### Constraints

- The ROM version must be 5.0.0.107 or later
- ASan, TSan, UBSan, HWASan, and GWP-ASan cannot be enabled simultaneously; only one of these sanitizers can be active at a time.

#### Configuring Parameters

**HWASAN_OPTIONS**: defines behavior of HWASan at runtime. You can set the detection level, output format, and the detail level of memory error reports. For details about common parameters, see [Table 1](#table152415255816).

**HWASAN_OPTIONS** can be configured in the **app.json5** file.

#### Configuring Environment Variables in app.json5

Open the **AppScope** > **app.json5** file and add the configuration as shown below.

```
{
  "app": {
    "appEnvironments": [
      {
        "name": "HWASAN_OPTIONS",
        "value": "abort_on_error=0 heap_history_size_main_thread=102300" // The example is for reference only.
      },
    ],
    ...
  }
}
```

The common parameters are described in the table below.

| Parameter | Default Value | Mandatory | Description |
| --- | --- | --- | --- |
| log_exe_name | true | Yes | Whether the memory error log includes the name of the executable file. The value cannot be modified. |
| abort_on_error | 0 | Yes | Whether to call **abort()** or **_exit()** after printing the error report. **0** (false): Call **_exit()** to end the process after printing the error.**1** (true): Call **abort()** to end the process after printing the error and generate CPP crash logs. |
| strip_path_prefix | - | No | Whether to remove the configured prefix from the file path of the memory error log. For example, **/data/storage/el1**. |
| halt_on_error | 0 | No | Whether to continue execution after a memory error is detected. **0**: Continue execution.**1**: Terminate execution. |
| malloc_context_size | - | No | Number of call stack layers displayed when a memory error occurs. |
| heap_history_size | 1023 | No | RingBuffer capacity of each thread for storing its heap memory deallocation records. |
| heap_history_size_main_thread | 102300 | No | RingBuffer capacity of the main thread for storing its heap memory deallocation records. |
| print_uaf_stacks_with_same_tag | 1 | No | Whether to print all possible same-tag heap memory upon detecting a use-after-free (UAF) error in freed heap memory. **0** (false): Print all memory allocation/deallocation information associated with related addresses.**1** (true): Print only the memory allocation/deallocation information with identical tags. |
| freed_threads_history_size | 100 | No | Number of terminated threads for which heap memory deallocation records are still retained. |
| heap_record_min | 0 | No | Minimum size of heap memory allocations to be recorded. No filtering is applied if the value is **0**. |
| heap_record_max | 0 | No | Maximum size of heap memory allocations to be recorded. No filtering is applied if the value is **0**. |
| heap_quarantine_thread_max_count | 128 | No | Capacity of the quarantine area of each thread. When HWASan is not fully enabled, this is used to detect the UAF behavior for components without HWASan support. |
| heap_quarantine_min | 0 | No | Minimum size of heap memory eligible for the quarantine zone. This value must be configured; otherwise, the feature remains disabled. |
| heap_quarantine_max | 0 | No | Maximum size of heap memory eligible for the quarantine zone. No filtering is applied if the value is **0**. |
| memory_around_register_size | 128 | No | Range (±value of **memory_around_register_size**) around a memory address to print when HWASan detects a memory issue and the register value points to valid memory. |
| heap_quarantine_thread_max_count | 128 | No | Maximum number of memory blocks retained in the MemDebug quarantine zone after deallocation. When this limit is exceeded, the oldest quarantined block is removed and returned to the allocator after fill-value verification. |
| heap_quarantine_min | 0 | No | Minimum size (inclusive) of memory blocks allowed into the MemDebug quarantine zone after deallocation. Blocks smaller than this value are excluded. |
| heap_quarantine_max | 1025 | No | Maximum size (exclusive) of memory blocks allowed into the MemDebug quarantine zone after deallocation. Blocks equal to or larger than this value are excluded. |
| enable_heap_quarantine_debug | false | No | Whether to print the residence time of memory blocks in the quarantine zone when MemDebug is enabled, to assist in adjusting the quarantine zone size. |

For more configurable parameters, see [hwasan_flags](https://gitcode.com/openharmony/third_party_llvm-project/blob/master/compiler-rt/lib/hwasan/hwasan_flags.inc).

#### Configuring HWASan

The following describes two methods for enabling HWASan, each covering both DevEco Studio and pipeline scenarios. You can also enable HWASan for a single .so library using method 3.

#### Method 1: Enabling HWASan via the Debug Window

**DevEco Studio Scenario**

Click **Run** > **Edit Configurations** > **Diagnostics** and select **Hardware-Assisted Address Sanitizer** to enable C++ source code instrumentation. Since DevEco Studio 6.1.0 Beta1, you can also select **BinXO check** to enable HWASan instrumentation for .so files without source code. (Note: BinXO can only process .so files with a size of less than 128 MB.)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/73jgWXKHRsGG5hrHkNK1nQ/en-us_image_0000002823965337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E348719DCAB1FF3366CC7AE1CAA39E8390472BA8E06C2F7778469D7A9048560B)

**Pipeline Scenario**

1. In the AppScope/app.json5 file of the project, add the HWASan configuration.
  ```
  "hwasanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/0dgatQPFTFO8oAbwn6GmyA/en-us_image_0000002795405350.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=246AF8CC5F6AFD73338DBD2C233E8E864E05FA215CAB60B0F0E9ACC91E1FB5D2)
2. Add -p ohos-enable-hwasan=true to the end of the hvigorw command and run the command. For details about other options, see Using hvigorw.
  ```
  hvigorw [taskNames...] -p ohos-enable-hwasan=true  <options>
  ```

#### Method 2: Enabling HWASan via the Configuration File

**DevEco Studio Scenario**

1. In the AppScope/app.json5 file of the project, add the HWASan configuration.
  ```
  "hwasanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/ZQKKT0W4QzOiGZcJ-KmBEw/en-us_image_0000002795565284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=7284C701AE7CBE1177874E517544B4FE78C332AC0B1EA23934DFF3116BBBDE28)
2. In the module where HWASan needs to be enabled, add build parameters to enable HWASan instrumentation. Specifically, in the build-profile.json5 file of the module, add the following:
  ```
  // Versions earlier than DevEco Studio 6.1.0 Beta1
  "buildOption": {
    "externalNativeOptions": {
      "arguments": ["-DOHOS_ENABLE_HWASAN=ON"]
    }
  }
  // DevEco Studio 6.1.0 Beta1 or later, enabling HWASan instrumentation for C++ with and without source code.
  "buildOption": {
    "externalNativeOptions": {
      "arguments": ["-DOHOS_ENABLE_HWASAN=ON", "-DOHOS_ENABLE_BINXO=ON"]
    }
  }
  ```

**Pipeline Scenario**

After configuring the HWASan options in **AppScope/app.json5** and the module-level **build-profile.json5** file, directly execute the hvigorw command. For more options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] -p ohos-enable-hwasan=true  <options>
```

#### Method 3: Enabling HWASan for a Single Dynamic Library

**CMake Compilation**

To instrument a single .so file, add the following compilation options to the corresponding **CMakeLists.txt** file:

```
set(CMAKE_CXX_FLAGS "$CMAKE_CXX_FLAGS -shared-libasan -fsanitize=hwaddress -mllvm -hwasan-globals=0 -fno-emulated-tls -fno-omit-frame-pointer")
```

1. If Hardware-Assisted Address Sanitizer is selected in DevEco Studio (method 1), HWASan remains active even if hwasanEnabled is set to false in app.json5.
2. To enable MemDebug simultaneously, choose either method 1 or method 2.
  Method 1: Add the following parameters to **app.json5**: **memory_debug=1**, **heap_quarantine_max=1025**, and **enable_heap_quarantine_debug=1**.
  Method 2: Open the console and run the **hdc shell param set wrap.*bundleName* asan_wrapper** command, where *bundleName* is the full package name of the app you want to enable detection for. To disable MemDebug, run the **hdc shell param set wrap.bundleName 0** command in the console. After using the above commands to enable or disable MemDebug, you must restart the app for the changes to take effect. This method does not allow customizing parameters in **HWASAN_OPTIONS**.

#### Instrumentation Verification

When the app depends on third-party or fourth-party libraries that have not undergone HWASan instrumentation, HWASan cannot detect potential out-of-bounds errors within these libraries. Therefore, for third-party or fourth-party dynamic libraries referenced by the app, separate HWASan instrumentation adaptation must be performed to ensure memory errors can be fully captured. To verify if a dynamically linked library has been instrumented with HWASan, you can use the llvm-readelf tool to check the target dynamic library. Run the following command to query for successful instrumentation:

```
llvm-readelf -d libthird_party.so | grep 'libclang_rt.hwasan.so'
```

For statically linked libraries, run the following command to check for successful instrumentation:

```
llvm-readelf -s libthird_party.so | grep '__hwasan_init'
```

#### Running HWASan

1. Run or debug the app.
2. When a memory error occurs, the HWASan log information will be displayed. You can click the link in the information to go to the code that causes the memory error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/ac7kPRV7TECdV7sFu4LyUg/en-us_image_0000002823965331.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E17245D01BE6DD00DCE6C323411695A9A8660F04C42E06E6FFBD77674BEF399)

#### Detectable Error Types

#### stack tag-mismatch

**Background**

In HWASan, stack tag-mismatch refers to a stack memory tag mismatch error, which typically occurs during stack memory access, where the tag carried by the pointer does not match the tag stored in the corresponding stack memory region. The following exception types can trigger this detection: stack-buffer-overflow/underflow and stack-use-after-return.

**Sample Code**

```
// stack-buffer-overflow
int stackBufferOverflowEx() {
    int subscript = 43;
    char buffer[42];
    buffer[subscript] = 42;
    printf("address: %p", buffer);
    return 0;
}

// stack-buffer-underflow
int stackBufferUnderflowEX() {
    int subscript = -1;
    char buffer[42];
    buffer[subscript] = 42;
    printf("address: %p", buffer);
    return 0;
}

// stack-use-after-return
int *ptrEx;
__attribute__((noinline))
void FunctionThatEscapesLocalObjectEx()
{
    int local[100];
    ptrEx = &local[0];
    printf("address: %p", local);
}

int Run(int argc)
{
    FunctionThatEscapesLocalObjectEx();
    return ptrEx[argc];
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When HWASan is enabled, executing the demo function triggers an app crash and reports a HWASan error containing the fields:

**HWAddressSanitizer: tag-mismatch on address**

**Cause: stack tag-mismatch**

**Troubleshooting**

If the project code is available, enable HWASan and run in debug mode to reproduce the error. This triggers HWASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Bv4NZ5NnQl6FyKC9ViKpPA/en-us_image_0000002824005327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C8FFBFBA3F114CC53D01EBE75378A251E9242EFC1B587E774AA6A11841EFEA0)

**Suggestion**

stack-buffer-overflow/underflow: Ensure that the access index falls within the specified range.

stack-use-after-return: Use local variables only within the scope. If data needs to be used after the function returns, store it in static or global variables.

#### heap-buffer-overflow

**Background**

heap-buffer-overflow refers to out-of-bounds access (upper and lower bounds) to heap memory. The following exception types trigger this detection: heap-buffer-overflow and heap-buffer-underflow.

**Sample Code**

```
// heap-buffer-overflow
void HeapBufferOverflowEx()
{
    char *buffer;
    buffer = (char *)malloc(10);
    *(buffer + 11) = 'n';
    *(buffer + 12) = 'n';
    printf("address: %p", buffer);
    free(buffer);
}

// heap-buffer-underflow
void HeapBufferUnderflowEx()
{
    char *buffer;
    buffer = (char *)malloc(10);
    *(buffer - 11) = 'n';
    *(buffer - 12) = 'n';
    printf("address: %p", buffer);
    free(buffer);
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When HWASan is enabled, executing the demo function triggers an app crash and reports a HWASan error containing the fields:

**HWAddressSanitizer: tag-mismatch**

**Cause: heap-buffer-overflow**

**Troubleshooting**

If the project code is available, enable HWASan and run in debug mode to reproduce the error. This triggers HWASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/lwLYMhj7SrCVEw27fzTF9g/en-us_image_0000002795565290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C28EFE34ABCB5CE0C30E6E5382EA919964589C03E850E8B2B15FC855DAB67889)

**Solution**

Check the index against the array bounds before accessing to prevent out-of-bounds errors.

heap-buffer-overflow: Do not access array positions beyond the upper bound.

heap-buffer-underflow: Do not access array positions below the lower bound.

**Suggestion**

For arrays of a known size, check the index against the array bounds before access to prevent out-of-bounds errors.

#### Use-after-free

**Background**

The following error types can trigger this detection: heap-use-after-free and double-free.

heap-use-after-free: This error occurs when a pointer points to the memory that has been freed, yet the freed memory is still accessed through that pointer.

double-free: This error occurs when the memory is freed repeatedly.

**Sample Code**

```
// heap-use-after-free
int UseAfterFreeEx(int argc)
{
    int *array = new int[100];
    delete[] array;
    return array[argc];
}

// double free
void DoubleFreeEx()
{
    char *p = (char *)malloc(32 * sizeof(char));
    printf("address: %p", p);
    free(p);
    free(p);
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When HWASan is enabled, executing the demo function triggers an app crash and reports a HWASan error containing the fields:

**HWAddressSanitizer: tag-mismatch**

**Cause: use-after-free**

**Troubleshooting**

If the project code is available, enable HWASan and run in debug mode to reproduce the error. This triggers HWASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/E5w6Tf0MTi6uPtcg78Bi2Q/en-us_image_0000002824005321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3D0040DA7532BDFBF31F5CB2B62BC488E284F3B35785755B912BDEE1370183B)

**Solution**

heap-use-after-free: Do not use pointers that have already been freed. Set the pointer to **NULL** or **nullptr**.

double-free: Do not free a pointer that has already been freed.

**Suggestion**

heap-use-after-free: Use smart pointers or implement an alternative version of **free()** or a **delete** destructor to ensure pointer reset.

double-free: Initialize the variable to **NULL** when defining and declaring it, and immediately reset the variable to **NULL** after freeing the memory. This allows checking whether the variable is **NULL** before each deallocation to determine if it can be freed.

#### Log Specifications and Log Retrieval Methods

For details, see [How to Obtain Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#how-to-obtain-logs) and [HWASan Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#hwasan-log-specifications).
