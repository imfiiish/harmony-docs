---
title: "ASan: Detecting Memory Errors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-asan-detection
fileName: bpta-stability-asan-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:53:58"
---
# ASan: Detecting Memory Errors

ASan is suitable for development-state debugging and stress testing scenarios. For an overview of its capabilities and detection principles, see [Out-of-Bounds Access Detection Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-overview) and [ASan Detection Principles](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section159561141247).

#### Constraints

- Once enabled for any module in an app, ASan must also be enabled for the entry module. If ASan is not enabled for the entry module, the app exits unexpectedly during startup and a CPP crash error is thrown.
- ASan is mutually exclusive with other memory detection tools and cannot be enabled simultaneously. Only one of the five tools—ASan, TSan, UBSan, HWASan, GWP-ASan—can be enabled at a time.

#### Configuring Parameters

**ASAN_OPTIONS**: defines behavior of ASan at runtime. You can set the detection level, output format, and the detail level of memory error reports. For details about common parameters, see [#EN-US_TOPIC_0000002823963685/table103859310379](#table103859310379).

**ASAN_OPTIONS** can be configured in **app.json5** or in **Run/Debug Configurations**. The configuration in **app.json5** takes precedence. If both methods are used, the settings in **app.json5** prevail.

#### Configuring Environment Variables in app.json5

Open the **AppScope** > **app.json5** file and add the configuration as shown below.

```
{
  "app": {
    "appEnvironments": [
      {
        "name": "ASAN_OPTIONS",
        "value": "log_exe_name=true abort_on_error=0 print_cmdline=true" // The example is for reference only.
      },
    ],
    ...
  }
}
```

When configuring ASan parameters, you are advised to include the following items with their default values, and modify them as needed.

```
allow_user_segv_handler=1
detect_odr_violation=0
alloc_dealloc_mismatch=0
allocator_may_return_null=1
detect_container_overflow=0
abort_on_error=0
halt_on_error=0
report_globals=0
handle_abort=0
allow_user_poisoning=1
log_exe_name=true
handle_segv=0
detect_stack_use_after_return=0
print_module_map=2
handle_sigbus=0
```

#### Configuring Environment Variables in Run/Debug Configurations

For details, see [Setting Environment Variables](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-debug-configurations#section9413113717532).

Table 1 Common parameters

| Parameter | Default Value | Mandatory | Description |
| --- | --- | --- | --- |
| log_exe_name | true | Yes | Whether the memory error log includes the name of the executable file. The value cannot be modified. |
| log_path | /dev/hwasan/hwasan.log | No | For ROM versions earlier than NEXT.0.0.68, this parameter is mandatory, and its value cannot be modified. For NEXT.0.0.68 and later versions, this parameter is no longer needed. |
| abort_on_error | 0 | Yes | Whether to call **abort()** or **_exit()** after printing the error report. **0** (false): Call **_exit()** to end the process after printing the error report.**1** (true): Call **abort()** to end the process after printing the error report and generate CPP crash logs. |
| strip_path_prefix | - | No | Whether to remove the configured prefix from the file path of the memory error log. For example, **/data/storage/el1**. |
| detect_stack_use_after_return | 0 | No | Whether to check for accesses pointing to freed stack space. **0** (false): Do not detect stack-use-after-return issues. **1** (true): Detect stack-use-after-return issues. |
| halt_on_error | 0 | No | Whether to continue execution after a memory error is detected. **0**: Continue execution.**1**: Terminate execution. |
| malloc_context_size | - | No | Number of call stack layers displayed when a memory error occurs. |
| suppressions | "" | No | Names of files to be suppressed. |
| handle_segv | - | No | Whether to handle segmentation fault signals. |
| handle_sigill | - | No | Whether to handle illegal instruction signals (SIGILL). |
| quarantine_size_mb | 256 | No | Size of the quarantine zone for detecting use-after-free errors. |

For more configurable parameters, see [asan_flags](https://gitcode.com/openharmony/third_party_llvm-project/blob/master/compiler-rt/lib/asan/asan_flags.inc).

#### Enabling ASan

The following describes two methods for enabling ASan, each covering both DevEco Studio and pipeline scenarios.

#### Method 1: Enabling ASan via the Debug Window

**DevEco Studio Scenario**

1. In the run/debug window, click Diagnostics and select Address Sanitizer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/6BUwv4bSQIaBKMR-3Db5bA/en-us_image_0000002824004019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE8C74C3294277BA60E5645E9AD0EB8DE126FE28365410C74408519C0A3F371F)
2. If a local library is referenced, set arguments to -DOHOS_ENABLE_ASAN=ON in the build-profile.json5 file of the library module. This allows the .so file to be compiled in ASan mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/ZnPoS4bER9ylaId6J6cLkA/en-us_image_0000002795563982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2ECA976B40C0AA3A1D3D076688EE1BC18C81D46DD08E4972C27522444B8A194)

**Pipeline Scenario**

Add **ohos-debug-asan=true** to the end of the hvigorw command and run the command. For details about other options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] ohos-debug-asan=true  <options>
```

If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_ASAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in ASan mode.

#### Method 2: Enabling ASan via the Configuration File

**DevEco Studio Scenario**

1. In the AppScope/app.json5 file of the project, add the ASan configuration.
  ```
   "asanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UeU9A50ARpus99agFmiDrg/en-us_image_0000002824004017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD4396C84A1CF91B704201232DF125A80ABA91DED9E4DCEABB397F811293E7EA)
2. Add build parameters to enable ASan instrumentation for the module.
  In the module where ASan needs to be enabled, add build parameters to enable ASan instrumentation. Specifically, in the **build-profile.json5** file of the module, add the following:
  ```
   "arguments": "-DOHOS_ENABLE_ASAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/yggKlkp7TQmonV_S7F4mIw/en-us_image_0000002795563978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=12FA396DB5D73F515F7DCB037128C9CAE0DEA4552A569121A921C215AC8A17A2)

If this parameter is not configured, no error will be reported. However, ASan cannot detect errors for most memory errors requiring instrumentation, except for a few like those involving **malloc** and **free** functions.

**Pipeline Scenario**

After configuring the ASan options in **AppScope/app.json5** and the module-level **build-profile.json5** file, directly execute the hvigorw command. For more options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] ohos-debug-asan=true  <options>
```

Enabling ASan via the **Diagnostics** tab takes precedence. Once enabled there, it remains active even if **asanEnabled** is set to **false** in **app.json5**.

#### ASan Instrumentation Verification

When the app depends on third-party or fourth-party libraries that have not undergone ASan instrumentation, ASan cannot detect potential out-of-bounds errors within these libraries. Therefore, for third-party or fourth-party dynamic libraries referenced by the app, separate ASan instrumentation adaptation must be performed to ensure memory errors can be fully captured. To verify if a dynamically linked library has been instrumented with ASan, you can use the llvm-readelf tool to check the target dynamic library. Run the following command to query for successful instrumentation:

```
llvm-readelf -d libthird_party.so | grep 'libclang_rt.asan.so'
```

For statically linked libraries, run the following command to check for successful instrumentation:

```
llvm-readelf -s libthird_party.so | grep '__asan_init'
```

The tool's path depends on your installation: **${*DevEco Studio installation directory*}/sdk/default/openharmony/native/llvm/bin** or **${*command-line-tools installation directory*}/sdk/default/openharmony/native/llvm/bin/llvm-readelf**.

#### Running ASan

1. Run or debug the app.
2. When a memory error occurs, the ASan log information will be displayed. For non-release apps, you can click the link in the information to go to the code that causes the memory error. For release apps where the local project source code is unavailable, you can use the AnalyzeStackTrace feature. Provide the .so file for which you want to analyze the stack trace; the analysis result will give you the source code addresses.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/jk8cvng9QWemIsxaq2cyNw/en-us_image_0000002824004013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C88EDCF473B3CCC2E752BC2A3AFCB2FF48BB28904D94E570A4AF3C6EBBEE073F)

#### Detectable Error Types

The provided code samples are designed to trigger ASan errors in [applications of the debug version](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-debug-version). In [applications of the release version](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version), where code optimization occurs during compilation, these errors may not be exhibited consistently.

If it is a [release application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version) and there is no source code available locally, you can use the AnalyzeStackTrace feature. Provide the .so file for which you want to analyze the stack trace; the analysis result will give you the source code addresses.

| ASan Error Code | Description | Possible Crash Signal |
| --- | --- | --- |
| heap-buffer-overflow | Access beyond the bounds of a heap-allocated buffer | SIGSEGV (segmentation fault), SIGABRT (abort), SIGILL (illegal instruction), SIGFPE (floating point exception), and SIGTRAP (trap). |
| stack-buffer-overflow/underflow | Access beyond the bounds of a stack-allocated buffer | SIGSEGV (segmentation fault), SIGABRT (abort), SIGILL (illegal instruction), SIGFPE (floating point exception), and SIGTRAP (trap). |
| heap-use-after-free | Use of the freed heap memory | SIGSEGV (segmentation fault) and SIGABRT (abort). |
| stack-use-after-scope | Use of a stack variable outside its scope | SIGSEGV (segmentation fault) and SIGABRT (abort). |
| attempt-free-nonallocated-memory | Attempt to free a non-heap object or the unallocated memory | SIGSEGV (segmentation fault) and SIGABRT (abort). |
| double-free | Repeated freeing of memory | SIGSEGV (segmentation fault) and SIGABRT (abort). |

#### heap-buffer-overflow

**Background**

Access out-of-bounds (upper or lower) on heap memory.

**Sample Code**

```
int HeapBufferOverflow()
{
    char* buffer;
    buffer = (char *)malloc(100);
    *(buffer + 101) = 'n';
    *(buffer + 102) = 'n';
    free(buffer);
    printf("address: %p", buffer);
    return buffer[1];
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: heap-buffer-overflow**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/G-Mwm88DQ7yYfKg50rsucw/en-us_image_0000002824004011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CC4DAC6FA388A7C251446AA047BFB6401CBCDE53BDFCE7C0EA5FD8362BCAC0B)

**Solution**

Pay attention to the array length to avoid out-of-bounds access.

**Suggestion**

For arrays of a known size, check the index against the array bounds before access to prevent out-of-bounds errors.

#### stack-buffer-overflow

**Background**

Access beyond the upper bound of the stack memory.

**Sample Code**

```
int StackBufferOverflow() {
    int subscript = 43;
    char buffer[42];
    buffer[subscript] = 42;
    printf("address: %p", buffer);
    return 0;
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: stack-buffer-overflow**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/WWDya2C4QHaXw9wEsNDtaA/en-us_image_0000002795563980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CE26D068CF650D3437041414EF374B6DD0B042D05F12ED5B954215AF2B28016)

**Suggestion**

The access index should not exceed the upper bound.

#### stack-buffer-underflow

**Background**

Access beyond the lower bound of the stack memory.

Sample Code

```
int StackBufferUnderflow() {
    int subscript = -1;
    char buffer[42];
    buffer[subscript] = 42;
    printf("address: %p", buffer);
    return 0;
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: stack-buffer-underflow**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/xnupEb0oSXqPYU-JxXMtqg/en-us_image_0000002795563984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=962CD22AEF1B8C0F413909E8A3F06EC119B8B3818B0BBA92B27362E04AFAFEC7)

**Suggestion**

The access index should not be less than the lower bound.

#### heap-use-after-free

**Background**

When a pointer points to the memory that has been freed, and you still access the freed memory through that pointer, a heap-use-after-free error occurs.

**Sample Code**

```
int HeapUseAfterFree()
{
    int *array = new int[100];
    delete[] array;
    return array[5];
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: heap-use-after-free**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/MSbK6QWPQIGOGd51Q_lYLQ/en-us_image_0000002823964031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=220742A1A35D6D69C2E76C71622F3E520D5F3247F44AD8F65F76FACC031AAE9B)

**Solution**

Do not use pointers that have already been freed. Set the pointer to **NULL** or **nullptr**.

**Suggestion**

Use smart pointers or implement an alternative version of **free()** or a **delete** destructor to ensure pointer reset.

#### stack-use-after-scope

**Background**

A stack variable is used outside its scope.

**Sample Code**

```
int *gp;
bool b = true;
int StackUseAfterScope() {
    if (b) {
        int x[5];
        gp = x + 1;
        printf("address: %p", gp);
    }
    return *gp;
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: stack-use-after-scope**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/DgiAPxd9QG6JmdTDd5fy_g/en-us_image_0000002824004015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6A0ABA15FF4717711DCBB13AD7B45F4B3967003AFC28EF3C314E59BD202142B)

**Suggestion**

Use the variable only within its scope.

#### attempt-free-nonallocated-memory

**Background**

Attempt to free a non-heap object or the unallocated memory.

**Sample Code**

```
int AttempFreeNonAllocatedMem() {
    int value = 42;
    printf("address: %p", &value);
    free(&value);
    return 0;
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field:

**AddressSanitizer: attempting free on address which was not malloc()-ed**

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/6i5qgTNaRii3y8jVaJi9XA/en-us_image_0000002795563976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=71177D2FDE8ECE174484804D7D5828CDFC02A90C0119F7780B6BDF38CBF04A06)

**Suggestion**

Do not use the **free()** function on non-heap objects or the unallocated memory.

#### double-free

**Background**

The memory is freed repeatedly.

**Sample Code**

```
int DoubleFree() {
    int *x = new int[42];
    printf("address: %p", &x);
    delete [] x;
    delete [] x;
    return 0;
}
```

**Impact**

This can lead to security vulnerabilities in the app and risks of crashes.

When ASan is enabled, executing the demo function triggers an app crash and reports an ASan error containing the field **AddressSanitizer: attempting double-free**.

**Troubleshooting**

If the project code is available, enable ASan and run in debug mode to reproduce the error. This triggers ASan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/hfct-oh-QFWPGDTR1zK9Lg/en-us_image_0000002824004009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6822C71A4AD1783BE0129F3282F93040499B36494E54DB56D010394633698DA)

**Solution**

Do not free a pointer that has already been freed.

**Suggestion**

Initialize the variable to **NULL** when defining and declaring it, and immediately reset the variable to **NULL** after freeing the memory. This allows checking whether the variable is **NULL** before each deallocation to determine if it can be freed.

#### Other-categories

Unknown error types (continuously updated).

#### Log Specifications and Log Retrieval Methods

For details, see [How to Obtain Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#how-to-obtain-logs) and [ASan Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#asan-log-specifications).
