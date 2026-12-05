---
title: "当前ArkTS是否采用类Node.js的异步I/O机制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-132
fileName: faqs-arkts-132
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:40"
---
# 当前ArkTS是否采用类Node.js的异步I/O机制

Node.js使用事件循环机制处理异步操作，支持回调函数和Promise。ArkTS使用基于协程的异步I/O机制，I/O事件分发到I/O线程，不阻塞JS线程，支持回调函数、Promise和async/await。
