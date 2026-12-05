---
title: "Watch开发，ArcSwiper实现右滑退出"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-416
fileName: faqs-arkui-416
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Watch开发，ArcSwiper实现右滑退出

通过[onGestureRecognizerJudgeBegin()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin13)函数识别滑动位置，该函数通过比较触摸起始坐标与移动坐标的差值来判断滑动方向，示例代码参考：[示例](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arcswiper#示例)。
