---
title: "提交版本提示存在Beta版本API"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-36
fileName: faqs-project-management-36
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-11-19 01:48:42"
---
# 提交版本提示存在Beta版本API

#### 问题现象

DevEco Studio运行过程中SDK报错或者提交预审时提示使用Beta版本API。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/EU0AzvjfTLisjSBpXeqRrA/zh-cn_image_0000002628567978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=F66F6F71FEEE1940A4250A461500220819D1D7668DC3356076C05AA5C6A8470C)

#### 解决方案

1. 通过界面菜单选择“Help>About HarmonyOS SDK”查询当前SDK版本，若版本超期，请更新DevEco Studio提升SDK版本。
2. HarmonyOS应用需要将工程级build-profile.json5文件里的"runtimeOS"字段配置为"HarmonyOS"。
3. 点击Help=>Check for Updates查看IDE版本检查，确定版本不是Beta版本的IDE。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/tgNoJig3RjWrxWnGvSbAOw/zh-cn_image_0000002658927299.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=54DB7E289D1B7FB8E60CF9BB6FEB4700E66679F3A00A3E46C9245943A534702C)
4. 在手机的设置=>关于手机中检查SDK版本，保证SDK版本和手机版本统一，可以升级手机系统或使用手机系统对应版本的IDE。
5. 请确认当前使用的开发工具为Beta版本，需使用官网发布的Release版本。
