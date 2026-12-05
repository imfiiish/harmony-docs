---
title: "DevEco Studio自动签名时间过期问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/development-environment-faq-0007
fileName: development-environment-faq-0007
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 环境准备 > 常见问题"
updated: "2026-10-27 03:15:21"
---
# DevEco Studio自动签名时间过期问题排查

**Q：自动签名时提示“The signature does not take effect or has expired. It May be the current system time is inaccurate, please calibrate the system time and sign again”错误，自动生成签名失败。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/TIXo8UkzSt-7zuj-yv9_0Q/zh-cn_image_0000002773151448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=94D416089A5458A560EC34E41C178F4B472CAE0AACC60B8780A7B7612D29C276)

**A**：报错原因：本地PC和服务器时间不一致。请将本地PC时间与北京时间进行对比，精确到秒。

DevEco Studio签名提示系统时间不正确，请在设置中选择“时间和语言”>“日期和时间”，开启自动设置时间功能，确保时间精确到1-2秒。
