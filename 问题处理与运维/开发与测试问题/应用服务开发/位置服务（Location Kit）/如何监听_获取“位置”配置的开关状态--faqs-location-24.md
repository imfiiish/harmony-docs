---
title: "如何监听/获取“位置”配置的开关状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-location-24
fileName: faqs-location-24
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 位置服务（Location Kit）"
updated: "2026-10-27 03:02:29"
---
# 如何监听/获取“位置”配置的开关状态

#### 问题现象

应用使用位置服务时，需要判断用户是否开启了“位置”配置，进一步实现相关业务，如何监听和获取“位置”配置的开关状态？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/LwvoNEFoSRWgGOX_jcDjoA/zh-cn_image_0000002628554432.png?HW-CC-KV=V1&HW-CC-Date=20261205T121448Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C2E900EEC398D7587A39B6A3194705C0E6AD341B3A7317D057E2639FB07DBE5)

#### 背景知识

- geoLocationManager.on('locationEnabledChange')：订阅位置服务状态变化。
- geoLocationManager.isLocationEnabled：判断位置服务是否已经开启。

#### 解决方案

- 监听“位置”配置的开关状态。
  通过geoLocationManager.on('locationEnabledChange')接口订阅“位置”配置的开关状态，在“设置-隐私和安全-位置-访问我的位置”或者手机右上角下拉的“位置”配置发生变化时，可以实时监听到变化并返回开关状态。
- 获取“位置”配置的开关状态。
  通过geoLocationManager.isLocationEnabled接口查询当前“位置”配置的开关状态。

完整示例参考如下：

```
import { geoLocationManager } from '@kit.LocationKit';

@Entry
@Component
struct CheckLocationEnable {
  @State getLocationEnableState: string = '未知';
  @State monitorEnableState: string = '未知';

  async aboutToAppear() {
    let locationEnabledChange = (state: boolean): void => {
      if (state) {
        this.monitorEnableState = '开';
      } else {
        this.monitorEnableState = '关';
      }
      console.info('locationEnabledChange: ' + JSON.stringify(state));
    };
    try {
      geoLocationManager.on('locationEnabledChange', locationEnabledChange);
    } catch (err) {
      console.error('errCode:' + err.code + ', message:' + err.message);
    }
  }

  build() {
    Column({ space: 20 }) {
      Button('获取当前位置开关状态')
        .onClick(() => {
          try {
            let locationEnabled = geoLocationManager.isLocationEnabled();
            if (locationEnabled) {
              this.getLocationEnableState = '开';
            } else {
              this.getLocationEnableState = '关';
            }
          } catch (err) {
            console.error('errCode:' + err.code + ', message:' + err.message);
          }
        });
      Text(`获取的位置开关状态为: ${this.getLocationEnableState}`);
      Text(`监听的位置开关状态为: ${this.monitorEnableState}`);
    }
    .height('100%')
    .width('100%')
    .padding(20);
  }
}
```
