---
title: "如何设置相机焦距"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-3
fileName: faqs-camera-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:35"
---
# 如何设置相机焦距

1. 判断当前摄像头是否为前置摄像头。前置摄像头不支持设置焦距。
2. 通过getZoomRatioRange接口获取设备焦距设置的最大和最小范围。
3. 判断目标焦距参数是否在步骤二获取的范围内，然后通过setZoomRatio接口设置相机焦距。

#### 参考链接

[getZoomRatioRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11)、[setZoomRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-zoom#setzoomratio11)
