---
title: "绑定模态页面概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-modal-overview
fileName: arkts-modal-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 使用弹窗 > 绑定模态页面"
updated: "2026-11-30 07:12:01"
---
# 绑定模态页面概述

模态页面是一种大面板交互式的弹窗，和其他弹窗组件一样，通常用于在保持当前的上下文环境时，临时展示用户需关注的信息或待处理的操作。相比于其他弹窗组件，模态页面的内容都需要开发者通过自定义组件来填充实现，可展示的视图往往也很大。默认需要用户进行交互才能够退出模态页面。ArkUI当前提供了**半模态**和**全模态**两类模态页面组件。

- **半模态：**开发者可以利用此模态页面实现多形态效果。支持不同宽度设备显示不同样式的半模态页面。允许用户通过侧滑，点击蒙层，点击关闭按钮，下拉关闭半模态页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/bxatxyNDRiOfDBYs58nGww/zh-cn_image_0000002797991478.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=13C45A7CF3609BAF4839BB28419A4E4C5905AF7723BABB77079CD7E429ADBD47)
- **全模态：**开发者可以利用此模态页面实现全屏的模态弹窗效果。默认需要侧滑才能关闭。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/HmCxU1G0T8OEoMCdd8M9kQ/zh-cn_image_0000002826631349.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5D5FD28BCA7ADE21F14D7549010EB00FB5C2600CC62EADC543441DB0A02527E)

#### 使用场景

| 接口 | 使用场景 |
| --- | --- |
| [bindContentCover](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-contentcover-page) | 用于自定义全屏的模态展示界面，结合转场动画和共享元素动画可实现复杂转场动画效果，如缩略图片点击后查看大图。 |
| [bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-sheet-page) | 用于半模态展示界面，如分享框。 |
| [openBindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#openbindsheet12)/ [updateBindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#updatebindsheet12)/ [closeBindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#closebindsheet12) | 用于不依赖UI组件的场景，如全局拉起、更新、关闭。 |

#### 规格约束

- 建议使用UIContext中的弹窗方法。其他规格约束可参考openBindSheet、updateBindSheet、closeBindSheet说明。
