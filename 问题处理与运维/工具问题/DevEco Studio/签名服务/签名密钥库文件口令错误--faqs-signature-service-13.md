---
title: "签名密钥库文件口令错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-signature-service-13
fileName: faqs-signature-service-13
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 签名服务"
updated: "2026-10-27 03:14:44"
---
# 签名密钥库文件口令错误

**问题现象**

打包签名提示“**Init keystore failed: keystore password was incorrect**”错误。

**可能原因**

签名密钥库文件口令错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/9cHPq9gWRFqjDJ5Xm2qrnw/zh-cn_image_0000002624638648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1DC34FB7ABD29439F1E8D85EAACA87570A4ED7C6C2A55E31E2B30B2BABED7CA)

**解决措施**

使用正确的密钥库文件口令，密钥库文件口令验证方式如下：

打开DevEco Studio Terminal窗口，使用keytool命令行工具验证密钥库文件口令，示例：keytool -list -keystore ${Store file} -storepass ${Store password}。

- 口令正确示例

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/K8kymzo3QICQqJHc0Mm8Zg/zh-cn_image_0000002654838049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=195AE8C119C82D108BA4E8EEFFDABEEF9FE5C4C47AD57AC0A5CB0EF2615BBE65)

- 口令错误示例

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/48h_s6mvTceOPU2S0qDSkA/zh-cn_image_0000002624478740.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=306508FEBFE471A87A93E2B93AA49C3A1F553DEEAF5D4B8ACFDAA6D3C7A362A9)
