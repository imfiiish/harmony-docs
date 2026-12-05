---
title: "日历中的日程类型有什么区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-calendar-6
fileName: faq-calendar-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 日历服务（Calendar Kit）"
updated: "2026-10-27 03:02:22"
---
# 日历中的日程类型有什么区别

#### 问题现象

日历中的日程类型有什么区别？为什么添加日程时会在日历中显示纪念日？

#### 解决方案

在日历应用中点击右上角"+"按钮时，会显示"日程"和"重要日"两个页签选项：

- 日程：指普通日程（对应枚举类型：calendarManager.EventType.NORMAL），例如用于会议、提醒等日常事务。
- 重要日：指重要日程（对应枚举类型：calendarManager.EventType.IMPORTANT），例如结婚纪念日等具有纪念意义的日期。

当选择创建重要日类型时，系统会将其归类为纪念日相关日程。关于事件类型的完整定义，请参考：[EventType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-calendarmanager#eventtype)。
