---
title: "支持触控板输入事件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-interaction-development-guide-touchpad
fileName: arkts-interaction-development-guide-touchpad
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 添加交互响应 > 输入设备与事件"
updated: "2026-11-30 07:12:29"
---
# 支持触控板输入事件

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/aRE24q1ETFqkB8HAVTG8zg/zh-cn_image_0000002826511445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E6E8E774BFAF727DD662809AC4DD8D78988C6624257A901FF45D08C2C2DEC2)

当用户使用触控板时，会根据不同的操作方式生成相应的事件。单指点触会产生鼠标左键点击事件，单指轻触移动会产生不按键的鼠标移动事件；双指点触会产生鼠标右键点击事件，双指轻触移动会产生轴事件。

需要注意的是，与触屏不同，触控板上的多指操作并不会体现在上报的事件中，应用无法获取手指信息。

#### 单指操作

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/NeBKY3MrRLymVYAKsFypbA/zh-cn_image_0000002798151450.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC531582A4BEAF479F375FA39556594559E66937012CD75E1D2B55D7B2A17BE)

单指操作触控板与操作鼠标的方式相同。例如，轻触后滑动会产生鼠标移动事件，而重按则会产生鼠标左键按下事件。若需判断鼠标事件是来自触控板还是鼠标设备，可以通过[sourceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-gesture-settings#sourcetype枚举说明8)和[sourceTool](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-gesture-settings#sourcetool枚举说明9)信息进行区分。

对该种操作产生的事件的处理，请参考[处理鼠标移动](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-interaction-development-guide-mouse#处理鼠标移动)章节。

#### 双指滑动

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/tIIUUY87Quqc3gIdjY6DYw/zh-cn_image_0000002797991520.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=368DAB1D78262216BBFF030D96E6D800D8183FEFCA3230D9D5BE00AD346AF3AD)

与鼠标滚轮不同，触控板上双指滑动产生的轴事件上报的数值单位并非角度，而是位移像素，为了区分该点，在处理轴值之前，可以通过sourceType及sourceTool来区分。

当用户使用双指横滑时，可从[BaseEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-click#baseevent8)的axisHorizontal属性中获取横向轴值（位移像素），向右滑动时，上报数值为负，向左滑动时，上报数值为正。使用双指竖滑时，可从[BaseEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-click#baseevent8)的axisVertical属性中获取到纵向轴值（位移像素），向上滑动时，上报数值为正，向下滑动时，上报数值为负。

同滚轮一样，产生的轴事件可以驱动滑动手势的触发。向右滑动时，上报offsetX数值为正，向左滑动时，上报offsetX数值为负。向上滑动时，上报offsetY数值为负，向下滑动时，上报offsetY数值为正。

只有在开始滚动操作的那一刻光标所在位置下的组件上的手势会被收集。

#### 双指捏合

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/83d03827SjO1uFk2XWJNnA/zh-cn_image_0000002826631391.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=E900A55CFEA8728666505F75592B7B3CE6010C1445FB4E3C75B74C391AB72B6A)

在触控板上通过双指捏合，可以产生捏合缩放值上报。该值表示一个相对缩放比例，可用于实现UI缩放效果。系统上报的数值为一个scale比例，其以双指开始捏合的那一刻（此时为1.0）为基准参考。当双指往外扩张时，scale逐渐从1.0增大；当双指往内合并时，scale逐渐减小。
