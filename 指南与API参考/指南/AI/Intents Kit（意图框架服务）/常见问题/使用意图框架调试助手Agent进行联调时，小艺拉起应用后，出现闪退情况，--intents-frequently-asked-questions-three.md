---
title: "使用意图框架调试助手Agent进行联调时，小艺拉起应用后，出现闪退情况，应该如何处理？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/intents-frequently-asked-questions-three
fileName: intents-frequently-asked-questions-three
lang: cn
section: "指南与API参考 > 指南 > AI > Intents Kit（意图框架服务） > 常见问题"
updated: "2026-11-30 07:04:06"
---
# 使用意图框架调试助手Agent进行联调时，小艺拉起应用后，出现闪退情况，应该如何处理？

出现此现象时，优先排查接入意图框架的代码是否被混淆。接入意图框架的代码文件不可被混淆。关于混淆的详细内容请参考[ArkGuard混淆实践指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/source-obfuscation-apply-code)。若排查后问题依然存在，请检查应用的业务代码是否有其他异常引发应用闪退。
