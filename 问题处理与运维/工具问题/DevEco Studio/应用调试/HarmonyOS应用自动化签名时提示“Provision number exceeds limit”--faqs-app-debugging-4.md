---
title: "HarmonyOS应用自动化签名时提示“Provision number exceeds limit”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-4
fileName: faqs-app-debugging-4
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-11-11 06:52:21"
---
# HarmonyOS应用自动化签名时提示“Provision number exceeds limit”

**问题现象**

使用自动化签名功能对HarmonyOS进行签名时，提示“Provision number exceeds limit”信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/UgZqccUkTLazICOQkYumfg/zh-cn_image_0000002654838095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFF37BB850E3E14C60EE9B4436E3D8940CAF55CF89F19DBB0593F465B501746D)

**解决措施**

HarmonyOS 开发者中心限制了自动化签名的使用次数。同一开发者账号在最近30天内使用自动化签名功能的次数不能超过150次。可使用手动签名方案，详情参考[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

如需继续使用自动签名，可通过如下几种方式进行解决：

- 方法1：建议相同BundleName的应用，如果设备无变化，请使用同一套签名文件信息，不要反复进行重签名操作。
- 方法2：更换其它开发者账号进行登录，然后进行签名。
- 方法3：HarmonyOS 开发者中心限制同一个账号在30天内使用自动化签名的次数不超过150次。HarmonyOS 开发者中心平台的次数限制是基于最近30天滚动计算的。您可以等待一段时间（例如几天），让部分早期的签名记录超出30天范围，从而使可用次数恢复，再重新使用原账号进行签名。
