---
title: "组件被隐藏后 onVisibleAreaChange 事件触发了两次"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-183
fileName: faqs-arkui-183
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:33"
---
# 组件被隐藏后 onVisibleAreaChange 事件触发了两次

**问题现象**

绑定ratios为[0, 1]时，组件突然消失会触发两次onVisibleAreaChange方法。

**解决措施**

如果希望仅触发一次，需要设置一个ratios。
