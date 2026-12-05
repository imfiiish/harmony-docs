---
title: "为什么vp2px、px2vp返回的结果不正确"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-259
fileName: faqs-arkui-259
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:39"
---
# 为什么vp2px、px2vp返回的结果不正确

1. vp2px、px2vp是ArkUI的全局接口，该接口已被标记为废弃，不推荐使用。在应用启动阶段或非UI线程调用时，UI实例不明确，使用默认屏幕的虚拟像素比进行转换，可能导致转换后结果与预期不一致的情况。
2. UIContext的vp2px、px2vp为推荐的替代接口，能保证调用时UI实例已经创建，并返回正确的结果。

**参考链接**

[像素单位](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-pixel-units)
