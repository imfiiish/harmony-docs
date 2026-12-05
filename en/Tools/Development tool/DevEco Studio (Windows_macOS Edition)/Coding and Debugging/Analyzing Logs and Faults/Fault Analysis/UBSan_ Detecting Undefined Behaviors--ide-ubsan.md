---
title: "UBSan: Detecting Undefined Behaviors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan
fileName: ide-ubsan
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:35"
---
# UBSan: Detecting Undefined Behaviors

Undefined behavior in code might seem harmless at first, but it can lead to program crashes or errors as code complexity grows, making the root cause difficult to pinpoint. Undefined Behavior Sanitizer (UBSan) is a tool designed to identify such behavior and assist in resolving runtime errors stemming from undefined behavior.

Below are common instances of undefined behavior:

- Division by zero
- Use of unaligned pointers or references
- Overflow caused by floating-point conversions
- Accessing null pointers

This feature is supported since DevEco Studio 5.1.0 Release.

#### Constraints

ASan, TSan, UBSan, and HWASan cannot be enabled simultaneously; only one of these sanitizers can be enabled at a time.

#### Enabling UBSan

You can enable UBSan in either of the following ways.

#### Method 1

Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Undefined Behavior Sanitizer**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/l5PG0VAXQXeWLQUXPiwvPg/en-us_image_0000002793023242.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C650D745EA231FE27DC5A6CA2F2404907E6A2B3DF1FCCB7FD8BCDFE9D68D6BFE)

#### Method 2

In the module where UBSan needs to be enabled, add build parameters to enable UBSan instrumentation. Specifically, in the

build-profile.json5

file of the module, add the following:

```
"arguments": "-DOHOS_ENABLE_UBSAN=ON"
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/-YTIH1EVQBylYUtPvd-KfQ/en-us_image_0000002793023240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5E683AEDE051F767BE9CD6AD246AF61F4CF0C4B94517C5F7A788EC435682F55)

#### Using UBSan

1. Run or debug the app.
2. When UBSan detects undefined behavior, it displays log information. You can click the provided link in this information to directly navigate to the code causing the undefined behavior. For details about the error types detectable by UBSan, see Detectable Error Types.
  This direct link to the source code is available regardless of whether the [build mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section192461528194916) is debug or release.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/mfmya5aLSOW2BH0ZzDlcQQ/en-us_image_0000002821823189.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDD0E0CF93B0F16CDE5858D32BB20659F124D400BACD35852D70D2FD67EAFF48)
