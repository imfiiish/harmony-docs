---
title: "HarmonyOS应用自动化签名时提示“Unsupported restricted ACL permission exist in the configuration”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-5
fileName: faqs-app-debugging-5
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-11-11 06:52:21"
---
# HarmonyOS应用自动化签名时提示“Unsupported restricted ACL permission exist in the configuration”

**问题现象**

在对HarmonyOS应用工程中，勾选“Automatically generate signature”时，提示“Unsupported restricted ACL permission exist in the configuration”报错信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/sRGTYWYTSdaT9FtzoGQe7w/zh-cn_image_0000002624478778.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=99ECA4262A22EF44142FA4256B5AE2B109BDFC9826EDF849D0CC82B7502250BC)

**解决措施**

出现该问题的原因是当前DevEco Studio自动签名只支持部分的ACL权限，当前工程中使用了不在支持范围之内的ACL权限，建议尝试手动签名。

**参考链接**

[自动签名支持的ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto#section5301916183411)

[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)
