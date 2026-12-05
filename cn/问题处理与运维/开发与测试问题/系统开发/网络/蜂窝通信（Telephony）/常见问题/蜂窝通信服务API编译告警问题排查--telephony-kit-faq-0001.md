---
title: "蜂窝通信服务API编译告警问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/telephony-kit-faq-0001
fileName: telephony-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 蜂窝通信（Telephony） > 常见问题"
updated: "2026-10-27 03:22:32"
---
# 蜂窝通信服务API编译告警问题排查

**Q：调用Telephony Kit（蜂窝通信服务）的[call.makeCall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-call#callmakecall7)方法会有编译告警：> The API is not supported on all devices. Use the canIUse condition to determine whether the API is supported.**

**A**：当设备不支持具体的系统能力时就会提示The API is not supported on all devices，该提示不会影响在具备系统能力的设备上运行结果。针对该提示，有两种处理方案：

- 方案一：调用系统API之前可以先判断是否具备系统能力，可以防止运行时报错；
  ```
  import { call } from '@kit.TelephonyKit';
  
  @Entry
  @Component
  struct CallPhoneTest {
  
    build() {
      Row() {
        Column() {
          Button('Call Phone')
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              let result: boolean = call.hasVoiceCapability();
              if (result) {
                call.makeCall('135****1234', () => {
                });
              }
            });
        }
        .width('100%');
      }
      .height('100%');
    }
  }
  ```

- 方案二：在module.json5可以移除未使用的设备类型：
  由于DevEco Studio默认创建的项目会包含phone，tablet，2in1三种设备类型：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/6cy6HzeuTfmHGeNZd1SZyQ/zh-cn_image_0000002801599181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121440Z&HW-CC-Expire=31536000000&HW-CC-Sign=3690ABD74A8B4A3F4B3500A2FEA87D9694FBBDD42BC4E744DACDFEED06C2D644)
  tablet和2in1不具备SystemCapability.Applications.Contacts能力。所以默认没有修改设备类型时，会提示编译告警。移除下例代码中tablet，2in1后则不会再出现告警：
  ```
  "deviceTypes": [
        "phone",
        "tablet",
        "2in1",
        "car",
        "wearable",
        "tv"
      ],
  ```

**Q：为什么平板没有SIM卡槽，使用canIUse("SystemCapability.Telephony.CallManager")判断系统能力返回为true？**

**A**：由于分布式通信特性，通信相关部件需要在平板上保留，应用开发不能保证都会使用canIUse，为了避免应用因为不调用canIUse，直接使用API导致应用crash，设备需要预置所有的部件，所以当前对于平板设备，不建议使用canIUse机制。

**Q：如何实现拉起拨号盘，直接拨打号码和发送短信？**

**A**：目前可以参照[Telephony Kit（蜂窝通信服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/telephony-kit)实现拨打电话和发送短信。
