---
title: "What are the possible causes of long dlopen:libace_compatible.z.so duration during cold start of an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-380
fileName: faqs-arkui-380
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# What are the possible causes of long dlopen:libace_compatible.z.so duration during cold start of an application?

**libace_compatible.z.so** is the core dynamic library of the ArkUI engine. It is abnormal if the loading of this .so file takes a long time.

In common scenarios, this issue occurs at a low probability. However, it may occur frequently when system resources are insufficient. The main causes are as follows: CPU resources are preempted (for example, the CPU is occupied by other high-priority processes in the system), lock conflicts occur (for example, resource competition exists between the loading module and other modules), and the system memory is insufficient (causing frequent page swapping during dynamic link library loading).
