---
title: "如何查询后台任务中短时任务/长时任务/延迟任务/后台代理提醒相关的系统日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-background-tasks-9
fileName: faqs-background-tasks-9
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 后台任务开发（Background Tasks）"
updated: "2026-10-27 03:20:22"
---
# 如何查询后台任务中短时任务/长时任务/延迟任务/后台代理提醒相关的系统日志

以后台任务中短时任务为例。可以在日志中通过过滤关键字“C01711/TRANSIENT_TASK”来查询短时任务的状态情况，包括查询申请短时任务状态、查询对应短时任务的剩余时间和取消短时任务状态等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/PgzDgY-LRieg-mxDECBvRg/zh-cn_image_0000002654795247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=0602D21DA071D2070F5CE7C586FBD9981FDD997AAA7B7E66B81E19443D98AEEE)

- “request suspend success ...”：表示短时任务申请成功。
- “get remain time pkg ...”：表示对应短时任务的剩余时间。
- “cancel suspend delay ...”：表示短时任务取消成功。

后台任务中添加更多日志标识：

- 短时任务：TRANSIENT_TASK

- 长时任务：CONTINUOUS_TASK

- 延迟任务：WORK_SCHEDULER

- 后台代理提醒：ANS_REMINDER
