---
title: "游戏调用UnityEngine.Application.Quit侧滑退出时出现黑屏现象，应该如何避免"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-launch-faq-4
fileName: graphics-accelerate-launch-faq-4
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏启动加速服务"
updated: "2026-11-30 07:05:09"
---
# 游戏调用UnityEngine.Application.Quit侧滑退出时出现黑屏现象，应该如何避免

需根据“退出后是否希望继续使用**秒级启动**能力”选择不同的退出策略：

1. **希望下次启动仍支持秒级启动**
  在侧滑退出场景下，应调用[terminateSelf](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateself)实现退出，确保进程状态可被系统正确保留，避免出现黑屏问题。
2. **不希望下次启动使用秒级启动**
  在侧滑退出场景下，应调用[killAllProcesses](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextkillallprocesses)实现强制退出，彻底清理进程，避免残留状态引发异常。
