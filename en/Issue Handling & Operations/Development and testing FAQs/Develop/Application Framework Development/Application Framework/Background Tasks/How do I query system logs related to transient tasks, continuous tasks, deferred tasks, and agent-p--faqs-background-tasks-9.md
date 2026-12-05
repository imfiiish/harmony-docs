---
title: "How do I query system logs related to transient tasks, continuous tasks, deferred tasks, and agent-powered reminders in background tasks?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-background-tasks-9
fileName: faqs-background-tasks-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Background Tasks"
updated: "2026-05-15 01:46:50"
---
# How do I query system logs related to transient tasks, continuous tasks, deferred tasks, and agent-powered reminders in background tasks?

The following uses a transient task as an example. You can use the keyword **C01711/TRANSIENT_TASK** in the log to query the status of a transient task, including the request status, remaining time, and cancellation status.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Ur-_1EVxRSuTUl-H2alx8w/en-us_image_0000002194318356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130704Z&HW-CC-Expire=31536000000&HW-CC-Sign=92A9002AA6458372444AC25A1C0754D62E6A610C7B56AB5D45E0E81B749BDBD7)

- request suspend success...: The transient task is successfully requested.
- get remain time pkg...: remaining time of the transient task.
- cancel suspend delay...: The transient task is successfully canceled.

Add more log flags to background tasks:

- Transient task: TRANSIENT_TASK

- Continuous task: CONTINUOUS_TASK

- Deferred task: WORK_SCHEDULER

- Agent-powered reminder: ANS_REMINDER
