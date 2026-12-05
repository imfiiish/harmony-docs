---
title: "Changelogs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/ide-changelogs-610
fileName: ide-changelogs-610
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > DevEco Studio"
updated: "2026-09-14 03:12:07"
---
# Changelogs

#### Changes Introduced in DevEco Studio 6.1.0 Release

#### Quick Fix Feature Unavailable for C API Compatibility Warnings

Since DevEco Studio 6.1.0 Release (6.1.0.850), DevEco Studio does not support the Quick Fix feature for automatically fixing C API compatibility warnings.

**Change impact**

For example, if you write the following code:

Add **"compatibleSdkVersion": "5.1.1(19)"** to the project-level **build.profile.json5**.

In addition, you use APIs of API version 20.

```
#include <ohaudio/native_audio_stream_manager.h>

void test()
{
    OH_AudioStreamManager_IsFastPlaybackSupported(nullptr, nullptr, AUDIOSTREAM_USAGE_UNKNOWN);
}
```

In this case, the old version reports C API compatibility warnings and provides the code automatically modified by the Quick Fix feature of APIAVAILABLE.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/UBGEJxi3TOWekCA9FnHFzQ/en-us_image_0000002603735633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD6D591CA910B2488D47FC7DE9DCA68379B052D1ECB816C18532F4CACC3F9427)

In the new version, the C API compatibility warnings are retained, but a link to the guide document, insead of the code automatically modified by the Quick Fix feature, is added.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/48tBzjWVTW67BABvodj3fQ/en-us_image_0000002603737439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130346Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC62D93EA44AD814982796B14062AEE667E963B6625DDE6CBBAA86F05FBCD1FE)

**Adaptation guide**

Manually fix the warnings by referring to [Advanced Usage of C API Compatibility Check](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/c-api-compatibility-warning).

#### COMPATIBLESDKVERSION Is Not Automatically Passed to the Compiler in the New Version of Hvigor

Since DevEco Studio 6.1.0 Release (6.1.0.850), DevEco Studio does not automatically pass **"arguments": "-DOHOS_COMPATIBLE_SDK_VERSION=x.x.x"** to CMake, and the weak reference feature is not enabled by default.

**Change impact**

If you have used C API compatibility protection in DevEco Studio 6.1.0.830 (API 23 Release) and want to continue using it in a later version, you must reconfigure it by referring to [Advanced Usage of C API Compatibility Check](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/c-api-compatibility-warning).

**Adaptation guide**

Make reconfiguration by referring to [Advanced Usage of C API Compatibility Check](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/c-api-compatibility-warning).
