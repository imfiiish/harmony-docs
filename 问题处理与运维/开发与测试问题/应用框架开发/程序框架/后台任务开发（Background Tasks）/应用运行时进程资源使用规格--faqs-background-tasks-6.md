---
title: "应用运行时进程资源使用规格"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-background-tasks-6
fileName: faqs-background-tasks-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 后台任务开发（Background Tasks）"
updated: "2026-10-27 03:20:21"
---
# 应用运行时进程资源使用规格

内存资源配额为2GB。当内存使用量连续1分钟超过2GB时，前台触发告警，后台终止进程。

- 后台10分钟单核平均使用率超过10%时，结束进程。
- 后台20分钟单核平均使用率超过7.5%时，结束进程。
- 后台单核平均使用率在60分钟内高于2.5%时，结束进程。
- 后台120分钟内单核平均使用率超过1.3%，结束进程。
  IO：资源配额1GB，进程重启后配额清零。

**参考链接**

[Stage模型开发概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/stage-model-development-overview)

[Background Tasks Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/background-tasks-api)
