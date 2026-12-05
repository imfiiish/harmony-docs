---
title: "How do I read data of a motion sensor such as an acceleration sensor?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-sensor-service-2
fileName: faqs-sensor-service-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Hardware > Sensor Service Kit"
updated: "2026-05-15 01:46:48"
---
# How do I read data of a motion sensor such as an acceleration sensor?

1. Import the **sensor** module.

```
import { sensor } from '@kit.SensorServiceKit';
```

2. Register a callback to listen for acceleration sensor data.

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

**Reference**

[Sensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor)
