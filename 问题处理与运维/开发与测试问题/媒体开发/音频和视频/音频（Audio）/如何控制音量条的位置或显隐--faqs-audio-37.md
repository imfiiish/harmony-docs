---
title: "如何控制音量条的位置或显隐"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-37
fileName: faqs-audio-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:43"
---
# 如何控制音量条的位置或显隐

#### 问题现象

是否有控制系统音量进度条的位置或者显示隐藏的API？

#### 效果预览

正常显示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/5DE5k66TRiqsOCRCuORMjA/zh-cn_image_0000002658792009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121444Z&HW-CC-Expire=31536000000&HW-CC-Sign=B600C9E50EAAE35613C5CE235D1186D41FB7983C7F80E2507C6FC4361B985F1E)

使用Position属性隐藏后：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/hNznD7vMRiWh6HrNwaS5aQ/zh-cn_image_0000002628552632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121444Z&HW-CC-Expire=31536000000&HW-CC-Sign=47F46F1C97B28B2D4F156282C23023F2732760EB053B3BFCF9A19E2586758F45)

#### 背景知识

应用无法直接调节系统音量，可以通过[系统音量面板](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-multimedia-avvolumepanel)，让用户通过界面操作来调节音量。当用户通过应用内音量面板调节音量时，系统会展示音量提示界面，显性地提示用户系统音量发生改变。

#### 解决方案

目前没有控制系统音量进度条位置或显隐的API，可以给页面增加[音量面板组件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-multimedia-avvolumepanel)并使用[Position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#position)属性将面板移出屏幕外，以实现系统音量进度条和音量面板的隐藏效果。

```
import { AVVolumePanel } from '@kit.AudioKit';

@Entry
@Component
struct AVVolumePanelPage {
  @State volume: number = 0;

  build() {
    Row() {
      Column() {
        AVVolumePanel({
          volumeLevel: this.volume,
          volumeParameter: {
            position: {
              x: -100,
              y: -200
            }
          }
        })
      }
    }.width('50%').height('50%')
  }
}
```
