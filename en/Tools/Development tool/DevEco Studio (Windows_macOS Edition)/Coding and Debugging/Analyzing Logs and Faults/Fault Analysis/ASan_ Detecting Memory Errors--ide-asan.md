---
title: "ASan: Detecting Memory Errors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan
fileName: ide-asan
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:34"
---
# ASan: Detecting Memory Errors

To achieve optimal performance of C/C++, the compiler and OS (Windows, Linux, and macOS) runtime framework do not perform security detection on memory operations. This is where Address Sanitizer (ASan) comes into the picture. ASan is integrated in DevEco Studio to detect C/C++ out-of-bounds addresses, and display error stack details and problematic code lines in **FaultLog**. For details about the ASan detection principles, see [ASan Detection Principles](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section159561141247).

#### Constraints

- Once enabled for any module in an app, ASan must also be enabled for the entry module. If ASan is not enabled for the entry module, the app exits unexpectedly during startup and a CPP crash error is thrown.
- ASan, TSan, UBSan, and HWASan cannot be enabled simultaneously; only one of these sanitizers can be enabled at a time.

#### Enabling ASan

You can enable ASan in either of the following ways.

#### Method 1

1. Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Address Sanitizer**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/FEUIgIUYQCebYsvjaYUFDg/en-us_image_0000002821823221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3200273823429D8FDE10FF2CD35A1534D734DAAF0C4967D2D0F38CB985C9DD1D)
2. If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_ASAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in ASan mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/FZiJ6pxnRnii5Iojll2qTA/en-us_image_0000002793023276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8C6B3BC71D9B0ED4081C2883392CD79D87E8569396E9FA68817B6F609E550A3)

#### Method 2

1. In the **AppScope/app.json5** file of the project, add the ASan configuration.
  ```
   "asanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/XMPOTFYBRzamzrHq0uOg9A/en-us_image_0000002792863318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D37897DAB12E7AD35100271614DEFC383B508062BF1A6A1577E0527EBD770C35)
2. Add build parameters to enable ASan instrumentation for the module.
  In the module where ASan needs to be enabled, add build parameters to enable ASan instrumentation. Specifically, in the **build-profile.json5** file of the module, add the following:
  ```
  "arguments": "-DOHOS_ENABLE_ASAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/AbOh2kWgQg2xlKZhBSvIaQ/en-us_image_0000002793023280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F729A32F70B965C047F437EAED5D4C4B24F55F1A8B37AAAE8F275C7037C5667)
  Leaving this parameter unspecified will not cause errors. However, in this case, aside from a few memory errors that include **malloc** and **free** functions, ASan will not be able to detect other memory errors that require instrumentation for detection.

#### (Optional) Configuring Parameters

Configure **ASAN_OPTIONS** to define behavior of ASan at runtime, including setting the detection level, output format, detail level of memory error reports, and more. **ASAN_OPTIONS** can be configured in the **app.json5** file or under **Run/Debug Configurations**. The configuration in **app.json5** takes precedence. If both methods are used, the settings in **app.json5** prevail. For details about how to configure **ASAN_OPTIONS** and common parameters, see [Configuring Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018).

#### Using ASan

1. Run or debug the app.
2. When a memory error occurs, the ASan log information will be displayed. You can click the link in the information to go to the code that causes the memory error. For details about the description of each field in the log, see [ASan Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#asan-log-specifications); for details about detectable error types, see [Detectable Error Types](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-asan-detection#section12508111110451).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/NBRdpTFvQMm50xiwoUyluw/en-us_image_0000002821743223.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC3FEFF231CC6AB1B561C7378FE380DA780AD3770B9DAD20560E85F7990083A0)
