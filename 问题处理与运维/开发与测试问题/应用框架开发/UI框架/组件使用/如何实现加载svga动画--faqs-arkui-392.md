---
title: "如何实现加载svga动画"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-392
fileName: faqs-arkui-392
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# 如何实现加载svga动画

**问题描述**

在应用中存在多个页面会使用svga播放图片、动效、动画等。请问HarmonyOS怎么加载svga动画？

**解决措施**

当前HarmonyOS原生API尚未支持svga格式动画的解析，实现加载svga动画可以参考以下方案：

- 先将svga格式转换成lottie和@tencent/libpag支持的格式，再通过对应库加载。
- 使用web组件提供网页显示的方式来接入，在h5页面中使用相关播放器加载svga动画。

推荐使用svga2lottie等转换工具执行格式转换。
