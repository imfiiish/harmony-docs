---
title: "变更说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/ide-changelogs-610
fileName: ide-changelogs-610
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > DevEco Studio"
updated: "2026-11-30 09:44:08"
---
# 变更说明

#### DevEco Studio 6.1.0 Release引入的变更

#### 编辑器新版本暂不支持C API兼容性告警的Quick Fix功能

从DevEco Studio 6.1.0 Release（6.1.0.850）版本开始，DevEco Studio编辑器不再支持Quick Fix自动快速修复C API兼容性告警。

**变更影响**

如用户编写如下代码：

工程级build-profile.json5配置为："compatibleSdkVersion": "5.1.1(19)",

同时，用户使用API 20的接口。

```
#include <ohaudio/native_audio_stream_manager.h>

void test()
{
    OH_AudioStreamManager_IsFastPlaybackSupported(nullptr, nullptr, AUDIOSTREAM_USAGE_UNKNOWN);
}
```

此时，老版本存在C API兼容性告警和使用APIAVAILABLE的Quick Fix能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/WGsCx3jxT1WJ6slIMyveyg/zh-cn_image_0000002603735633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121110Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1C9EA3452CAAFA40022843F1A6B298F3D1C1B496C3BE813D041DC2717C63C49)

新版本保留C API告警，去掉自动修改代码的Quick Fix功能，并新增指导文档跳转链接。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/Kb0u3nq5SVyaU8ljbQI1OQ/zh-cn_image_0000002603737439.png?HW-CC-KV=V1&HW-CC-Date=20261205T121110Z&HW-CC-Expire=31536000000&HW-CC-Sign=39B1B606B4192249B4A9FC438640F5ABB25A3DC951D2D60ED08567BDD7F6A641)

**适配指导**

参考[CAPI兼容性保护高阶用法](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/c-api-compatibility-warning)手动进行告警修复。

#### Hvigor新版本修改为不支持自动传递compatibleSdkVersion参数给编译器

从DevEco Studio 6.1.0 Release（6.1.0.850）版本开始，DevEco Studio不自动将compatibleSdkVersion参数以"arguments": "-DOHOS_COMPATIBLE_SDK_VERSION=x.x.x"形式传递给Cmake编译器，默认不开启弱引用功能 。

**变更影响**

在DevEco Studio版本：6.1.0.830（API 23 Release）上使用了C API兼容性保护，如果在高版本需要继续使用，必须参考[CAPI兼容性保护高阶用法](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/c-api-compatibility-warning)的步骤重新配置。

**适配指导**

参考[CAPI兼容性保护高阶用法](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/c-api-compatibility-warning)步骤重新配置。
