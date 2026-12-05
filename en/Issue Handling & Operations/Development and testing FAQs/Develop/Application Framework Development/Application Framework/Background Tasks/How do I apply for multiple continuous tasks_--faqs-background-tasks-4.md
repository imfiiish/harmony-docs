---
title: "How do I apply for multiple continuous tasks?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-background-tasks-4
fileName: faqs-background-tasks-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Background Tasks"
updated: "2026-05-15 01:46:48"
---
# How do I apply for multiple continuous tasks?

**Question**

If multiple tasks are running in the background, you need to request the same number of continuous tasks.

**Answer**

At a time, a UIAbility can request only one continuous task. To request continuous tasks of different types, you must create multiple UIAbility instances. At different time, a UIAbility can request different types of continuous tasks.

**Reference**

[Continuous Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task)
