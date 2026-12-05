---
title: "内容动态变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-dynamic-content-change
fileName: scenario-dynamic-content-change
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Accessibility Kit（无障碍服务） > 提升应用的无障碍体验 > 提升屏幕朗读无障碍体验"
updated: "2026-11-30 07:11:56"
---
# 内容动态变化

#### 设计场景

界面上重要内容在动态变化后，需要实时发送变化后的朗读内容。具体地，当界面上内容发生动态变化且其内容对用户具有必要的提示/告知/指导作用，则其发生变化后需对其变化内容进行播报，可调用无障碍提供的主动播报接口进行播报。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/M4n2IXCVQYuYjUJU1raEWg/zh-cn_image_0000002826630709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=B53C8C6DBB8ECBAFC09C473226AF04CA6593E104738819C5E481906B0424D9A4)

主动播报接口相关参数说明：

**表1** [EventInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-accessibility#eventinfo) 说明

| 属性 | 类型 | 说明 | 例 |
| --- | --- | --- | --- |
| type | EventType | 主动播报事件类型 | announceForAccessibility |
| bundleName | string | 目标应用名 | 当前应用包名 |
| triggerAction | Action | 触发事件的Action | common |
| textAnnouncedForAccessibility | string | 主动播报的内容 | test123 text |

#### 开发流程

```
import { accessibility } from '@kit.AccessibilityKit'

@Entry
@Component
export struct Rule_2_1_7 {
  title: string = 'Rule 2.1.7';
  shortText: string = 'Button';
  longText: string = 'sendAccessibilityEvent';
  eventInfo: accessibility.EventInfo = ({
    type: 'announceForAccessibility',
    bundleName: 'com.samples.uiextensionandaccessibility',
    triggerAction: 'common',
    textAnnouncedForAccessibility: 'test123 text'
  });

  build() {
    NavDestination() {
      Column() {
        Blank()
        Button(this.shortText)
          .accessibilityText(this.longText)
          .align(Alignment.Center)
          .fontSize(20)
          .onClick(() => {
            accessibility.sendAccessibilityEvent(this.eventInfo).then(() => {
              console.info(`test123 Succeeded in send event, eventInfo is: ${JSON.stringify(this.eventInfo)}`);
            }).catch((error: BusinessError) => {
              // 捕获事件发送失败（rejected）的异常。
              console.error(`Failed to send event, code: ${error.code}, message: ${error.message}.`);
            });
          })
        Blank()
      }
      .width('100%')
      .height('100%')
    }
    .title(this.title)
  }
}
```
