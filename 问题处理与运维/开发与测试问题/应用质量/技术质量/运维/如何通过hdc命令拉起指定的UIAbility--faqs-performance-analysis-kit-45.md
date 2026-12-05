---
title: "如何通过hdc命令拉起指定的UIAbility"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-45
fileName: faqs-performance-analysis-kit-45
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:59"
---
# 如何通过hdc命令拉起指定的UIAbility

使用命令拉起指定UIAbility：

```
hdc shell aa start -a <UIAbility Name> -b <Bundle Name>
```

启动成功时，返回"start ability successfully."，启动失败时，返回"error: failed to start ability"，同时会包含相应的失败信息。

示例如下：

```
hdc shell aa start -a EntryAbility -b com.example.myapplication
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/WayBDQbmT5ynNPAUFDJS6Q/zh-cn_image_0000002624636362.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDB8C745942186C9B844A7B762417948A3FD469FF61CD86E269D0261F1240335)

**参考链接**

[aa工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)
