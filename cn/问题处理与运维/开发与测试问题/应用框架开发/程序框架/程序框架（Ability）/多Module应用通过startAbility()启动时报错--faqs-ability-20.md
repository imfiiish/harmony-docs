---
title: "多Module应用通过startAbility()启动时报错"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-20
fileName: faqs-ability-20
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:24"
---
# 多Module应用通过startAbility()启动时报错

**原因**

在同一个工程和设备中存在多个模块，并且这些模块之间存在调用关系，但并非所有HAP包都已安装到设备中。

**解决措施**

单击Run > Edit Configurations，在Deploy Multi Hap/Hsp中，勾选Deploy Multi Hap/Hsp Packaqes，选择多个模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/FchVbTv7TP-aljJWcKjFMA/zh-cn_image_0000002654795245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7A369F350B6B2CD1C07A23DF2EC6182E640F9908C8ECFB95768E195EFF2ECC6)

**参考链接**

[设置HAP安装方式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-debug-configurations#section531811771410)

[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)
