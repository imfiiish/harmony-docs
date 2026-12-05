---
title: "设备竖立状态判断"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/sensor-service-kit-faq-0001
fileName: sensor-service-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 硬件 > 传感器（Sensor Service） > 常见问题"
updated: "2026-11-03 03:57:14"
---
# 设备竖立状态判断

**Q：在立体空间里如何判断设备是否是竖立的？**

**A**：[Sensor Service Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/sensorservice-kit-intro)提供了订阅重力传感器[GRAVITY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sensor#sensoronsensoridgravity9)的能力，当传感器数据y轴的值越接近当地的重力加速度值(单位:m/s²)则越竖直。
