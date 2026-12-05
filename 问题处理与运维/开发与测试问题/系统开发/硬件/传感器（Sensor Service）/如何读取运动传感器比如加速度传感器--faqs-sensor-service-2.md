---
title: "如何读取运动传感器比如加速度传感器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-sensor-service-2
fileName: faqs-sensor-service-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 硬件 > 传感器（Sensor Service）"
updated: "2026-10-27 03:22:18"
---
# 如何读取运动传感器比如加速度传感器

1. 导入sensor（传感器）模块：

```
import { sensor } from '@kit.SensorServiceKit';
```

2. 设置加速度传感器的数据回调监听：

```
try {
  sensor.on(sensor.SensorId.ACCELEROMETER, (data) => {
    console.info('X-coordinate component: ' + data.x);
    console.info('Y-coordinate component: ' + data.y);
    console.info('Z-coordinate component: ' + data.z);
  }, { interval: 10000000 });
} catch (err) {
  console.error('On fail, errCode: ' + err.code + ' ,msg: ' + err.message);
}
```

**参考链接**

[传感器](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sensor)
