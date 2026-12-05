---
title: "打开应用功能跳转第三方应用失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-faq-2
fileName: scenario-fusion-faq-2
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Scenario Fusion Kit（融合场景服务） > Scenario Fusion Kit常见问题"
updated: "2026-11-30 07:07:42"
---
# 打开应用功能跳转第三方应用失败

**现象描述**

日志报错示例：

```
startAbility failed, code is 16000018, message is The application is not allow jumping to other applications when api version is above 11.
```

**解决措施**

需要执行命令手动开启限制开关。

```
hdc shell param set persist.sys.abilityms.support.start_other_app true
```
