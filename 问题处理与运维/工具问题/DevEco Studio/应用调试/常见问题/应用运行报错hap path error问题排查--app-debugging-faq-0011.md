---
title: "应用运行报错hap path error问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0011
fileName: app-debugging-faq-0011
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试 > 常见问题"
updated: "2026-10-27 03:15:23"
---
# 应用运行报错hap path error问题排查

**Q：启动调试或运行应用/服务时，应用运行崩溃，提示错误信息“errorMsg: hap path error”。**

**A**：如果依赖的应用包未安装，建议进入Run/Debug Configurations > Deploy Multi Hap/Hsp页签，勾选Deploy Multi Hap/Hsp Packages，选择所需依赖的应用包，然后重新运行应用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/b8XEuZhiTrOME4qvyNeq4w/zh-cn_image_0000002772903624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E20590079F1CA953B0B2F1C81AC646D1150C4D1134A847B97F17CC36F85B23AC)
