---
title: "折叠电脑应用开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-mate-book-fold
fileName: bpta-mate-book-fold
lang: cn
section: "最佳实践 > 多设备开发 > 多设备体验进阶 > 电脑"
updated: "2026-11-30 08:01:24"
---
# 折叠电脑应用开发

#### 概述

HarmonyOS折叠电脑凭借其独特的折叠设计、全屏触控和[虚拟键盘](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/foldable-pc-0000002322600098#虚拟键盘)的交互方式，融合了一体机、笔记本和平板三种设备的使用体验，在形态创新与交互体验方面有所提升。

除传统电脑的基础功能外，该设备还具备以下核心特性：

1. 设备形态：支持唤起全尺寸键盘和关闭全尺寸键盘两种半折叠态、横向展开态、以及竖向展开态和外接显示器五种使用形态。
2. 交互设计：在半折叠态下，上下两块屏幕均可独立操作。用户可点击桌面右下角键盘图标，或通过八指及以上多指触控屏幕唤起全尺寸虚拟键盘，获得传统电脑的操作体验。
3. 屏幕显示方向：半折叠态仅支持固定显示方向，不支持屏幕旋转；展开态支持三种屏幕显示方向（display.Orientation）：横屏（1-LANDSCAPE）、反向横屏（3-LANDSCAPE_INVERTED）和竖屏（0-PORTRAIT），且默认开启屏幕旋转，无法关闭。

- 当磁吸键盘贴附在下屏时，设备进入半折叠态（唤起全尺寸键盘），此时下屏无法使用。
- 部分折叠电脑产品（如MateBook Fold S）还配有一块背部外屏，可作为辅助信息看板，供用户浏览轻量化信息。

当前折叠电脑产品主要为MateBook Fold系列和MateBook Fold S系列。

| 产品名称 | 示意图 |
| --- | --- |
| **MateBook Fold系列** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ihVeq5oPTUKR3beR1h0ZbQ/zh-cn_image_0000002824258347.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC346BCF085AD1B2AC8181CBD8EF8F41658081B47D2E53A317009031EDB8369D) |
| **MateBook Fold S系列** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/_6UxAesmRBqJqiZ8wkIIgQ/zh-cn_image_0000002795858296.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=58C80E9D0EC366E2C87509CBA7FC3C8708B0273997AC7E069E6F8D558EB4EE2F) |

本文聚焦于折叠电脑应用体验提升的开发指导。如需多设备开发的基础通用能力指导，请参考“[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)”系列文章。

#### 产品硬件参数

本章将以MateBook Fold产品和MateBook Fold S产品为例，介绍折叠电脑的屏幕尺寸、相机、折叠能力等硬件参数信息。

#### 屏幕规格信息

折叠电脑在不同折叠状态下，分辨率、屏幕宽度等属性存在差异，具体说明如下：

- 折叠电脑使用时存在一个包含“启动”按钮的底部快捷栏，但在不同折叠电脑形态下，工具栏占用的宽度和位置不同，屏幕可用宽高（availableWidth/availableHeight）也会随之变化。
- 折叠电脑外接显示器时，会自动进入横向展开态布局，且屏幕方向为反向横屏，此时折叠电脑默认作为主显示器，外接屏幕作为副显示器。可使用getWindowProperties()方法获取当前窗口的属性WindowProperties，通过其中的displayId字段，判断窗口所在的显示器。
- MateBook Fold S拥有一块1:1的方形外屏。

**半折叠态屏幕规格信息**

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [屏幕旋转角度（rotation）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |  |  |  |
| 设备形态 | 半折叠态（唤起全尺寸键盘） | 半折叠态（关闭全尺寸键盘） | NA | NA | NA |  |  |
| 半折叠态效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/ARE_tbyNQVqYtT5EfrVXnQ/zh-cn_image_0000002795698380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AA8523337FF45D96C04789F7755C7AEF9FB9FBE84CFE14757A425D8E3C5756F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/C2BKKvqJRH2sRjosG4qUHg/zh-cn_image_0000002824378335.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=560F8E9AA87E8DBAA22741DF366360C19EA136311925717E14E1719F1FE7EB68) | NA | NA | NA |  |  |
| [屏幕方向（Orientation）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#orientation10) | 竖屏PORTRAIT | NA | NA | NA |  |  |  |
| MateBook Fold | 分辨率（px） | 2472*1608 | 2472*1608 | 2472*1606 | NA | NA | NA |
| 分辨率（vp）（向下取整） | 1373*893 | 1373*893 | 1373*892 | NA | NA | NA |  |
| 屏幕可用宽高（px） | 2472*1490（底部快捷栏高度118px） | 2472*1608 | 2472*1488（底部快捷栏高度118px） | NA | NA | NA |  |
| 屏幕可用宽高（vp）（向下取整） | 1373*827 | 1373*893 | 1373*826 | NA | NA | NA |  |
| [横纵断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) | 横向断点lg，纵向断点sm | 横向断点lg，纵向断点sm | 横向断点lg，纵向断点sm | NA | NA | NA |  |
| MateBook Fold S | 分辨率（px） | 2160*1574 | 2160*1574 | 2160*1572 | NA | NA | NA |
| 分辨率（vp）（向下取整） | 1107*807 | 1107*807 | 1107*806 | NA | NA | NA |  |
| 屏幕可用宽高（px） | 2160*1446（底部快捷栏高度128px） | 2160*1574 | 2160*1444（底部快捷栏高度128px） | NA | NA | NA |  |
| 屏幕可用宽高（vp）（向下取整） | 1107*741 | 1107*807 | 1107*740 | NA | NA | NA |  |
| 横纵断点 | 横向断点lg，纵向断点sm | 横向断点lg，纵向断点sm | 横向断点lg，纵向断点sm | NA | NA | NA |  |

**展开态屏幕规格信息**

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| [屏幕旋转角度（rotation）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |  |  |
| 设备形态 | 竖向展开态 | 横向展开态 | NA | 横向展开态 | 外接显示器 |  |
| 展开态效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/4Cs4SnU2RaOVIgYn-B54oQ/zh-cn_image_0000002824258349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5199FE0D895F2EB86A74B3BB7C6CD5D864916FEDEA24063D192F568CD86AFBD1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/ascq3pwyRI-Fl8UKM2P6AQ/zh-cn_image_0000002795858302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=446B13C1A5F50947395D7AC8CE3C985711EEF7D316032AB3B634026476A19488) | NA | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/3W0ZAzNbRwCeXNF4jtwbew/zh-cn_image_0000002795698382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=07E1DB9E585757CF580DE7DC5E127000D16E324CD816D58551445F687CDBE249) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/eGIh3v1VSB-gezt4iGpy4A/zh-cn_image_0000002824378339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3CCD2D2DCAD78373DFE03DF59C14AC50CF70C3C1E49C7CA84B89EC93C4FDAE9) |  |
| [屏幕方向（Orientation）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#orientation10) | 竖屏PORTRAIT | 横屏LANDSCAPE | NA | 反向横屏LANDSCAPE_INVERTED |  |  |
| MateBook Fold | 分辨率（px） | 2472*3296 | 3296*2472 | NA | 3296*2472 | 3296*2472 |
| 分辨率（vp）（向下取整） | 1373*1831 | 1831*1373 | NA | 1831*1373 | 1831*1373 |  |
| 屏幕可用宽高（px） | 2472*3178（底部快捷栏高度118px） | 3296*2354（底部快捷栏高度118px） | NA | 3296*2354（底部快捷栏高度118px） | 3296*2354（底部快捷栏高度118px） |  |
| 屏幕可用宽高（vp）（向下取整） | 1373*1765 | 1831*1307 | NA | 1831*1307 | 1831*1307 |  |
| [横纵断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) | 横向断点lg，纵向断点lg | 横向断点xl，纵向断点sm | NA | 横向断点xl，纵向断点sm | 横向断点xl，纵向断点sm |  |
| MateBook Fold S | 分辨率（px） | 2160*3240 | 3240*2160 | NA | 3240*2160 | 3240*2160 |
| 分辨率（vp）（向下取整） | 1107*1661 | 1661*1107 | NA | 1661*1107 | 1661*1107 |  |
| 屏幕可用宽高（px） | 2160*3112（底部快捷栏高度128px） | 3240*2032（底部快捷栏高度128px） | NA | 3240*2032（底部快捷栏高度128px） | 3240*2032（底部快捷栏高度128px） |  |
| 屏幕可用宽高（vp）（向下取整） | 1107*1595 | 1661*1042 | NA | 1661*1042 | 1661*1042 |  |
| 横纵断点 | 横向断点lg，纵向断点lg | 横向断点xl，纵向断点sm | NA | 横向断点xl，纵向断点sm | 横向断点xl，纵向断点sm |  |

**折叠态屏幕规格信息**

|  |  |  |  |
| --- | --- | --- | --- |
| 产品名称 | 屏幕规格信息 | 效果图 |  |
| MateBook Fold S | 分辨率（px） | 980*980 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/zrO6iuUQT1erZ6PJqB_Zdg/zh-cn_image_0000002824258351.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=650DF72A54D661D0542E33D75AECBC597BE5BD15D44D2C10AC99B3F83165241A) |
| 分辨率（vp）（向下取整） | 326*326 |  |  |
| 横纵断点（横向断点*纵向断点） | sm*md |  |  |

应用页面适配背部外屏的开发场景，请参考[小方形屏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section1395830175918)。

**获取屏幕对象常用接口**

[Display](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#display)对象中包含屏幕宽高，屏幕可用区域宽高等重要信息，对应的Display区域如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/Asp7IjmpSdCnAJDwc1mrZA/zh-cn_image_0000002795858304.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B9311A08E6961BC9A32EF8A7DC9A72E90B2D99B688EDE9E661859B29C28C659)

| API | 说明 |
| --- | --- |
| [display.getAllDisplays()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetalldisplays9) | 获取所有的Display对象。不同设备形态下对应的Display区域如上图所示。 |
| [display.getDisplayByIdSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetdisplaybyidsync12) | 根据displayId获取对应的Display对象。 |
| [display.on('add' \| 'remove' \| 'change')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displayonadd--remove--change) | 开启显示设备新增、移除、变化的监听。 |

display.on('add' | 'remove' | 'change')触发场景如下：

- display.on('add')：半折叠态（唤起全尺寸键盘）->半折叠态（关闭全尺寸键盘），展开态->半折叠态，外接显示器。
- display.on('change')：涉及Display变化，包括折叠状态、屏幕方向、可用区域变化等。
- display.on('remove')：半折叠态（关闭全尺寸键盘）->半折叠态（唤起全尺寸键盘），半折叠态->展开态，取消外接显示器。

#### 相机硬件信息

折叠电脑相机已预设默认的[镜头安装角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term#相机镜头安装角度)，使用时需结合镜头角度与设备旋转角度进行适配，具体定义可参考[预览旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term#预览旋转角度)。当屏幕方向一致时，镜头角度与需设置的预览流旋转角度如下，不同设备状态下的相机参数保持一致。

**前置镜头**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度（rotation） | 0(0度) | 1(90度) | 3(270度) |  |
| 示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/FTKCOQr7TiuFzsLhFu5qqQ/zh-cn_image_0000002795698386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A440D73BA3220D3FAB54858F2B4D790DB6EF23AE970D7E2404A55FCE36E03187) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/NT-9in7mTp6y-RdtQMZe0Q/zh-cn_image_0000002824378345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2617830A61DDC81A0474708EE13CE2FA9A506BD3A7D0BD19470FD676FFADEBBC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/PtaWColcQmSpyTLdfC9C_A/zh-cn_image_0000002824258357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7286DD6642D5E1E65A5E6AB866225724FE52FEEA3B7C14B33D5B0485025DE666) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/TxhuhIw0RZiTW6LM-LVhWg/zh-cn_image_0000002795858308.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=088306EEE383C7513E5EF93F22A7EC22C2569DB5E354B5D921D6EA11EA2064B3) |  |
| MateBook Fold | 前置相机镜头角度 | 270° | 270° | 270° |
| 预览旋转角度 | 270°+0°=270° | 270°+90°=0° | 270°+270°=180° |  |
| MateBook Fold S | 前置相机镜头角度 | 0° | 0° | 0° |
| 预览旋转角度 | 0°+0°=0° | 0°+90°=90° | 0°+270°=270° |  |

**后置镜头**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度（rotation） | 0(0度) | 1(90度) | 3(270度) |  |
| 示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/Ansdz2xOTPqrpfs8WLANvA/zh-cn_image_0000002795698388.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=54EC208AB9046654EC450448FEBAC5480855BF025C48A99640EAEE38E78AF4C5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/hoQL0PyGTaqfgCFuDGBtdQ/zh-cn_image_0000002824378347.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=92D101C2CA821C74C1141599A4E84C88A41D5EC3A3D05E9129FCB13461A13921) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/O7bMWXudSZqBsgLX5slccQ/zh-cn_image_0000002824258359.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F319915BCA2E803A5AC69E2A29486A2095F72C1FCC251C3BDB88AD19FE2E85D) |  |
| MateBook Fold | 后置相机镜头角度 | 无后置相机 |  |  |
| MateBook Fold S | 后置相机镜头角度 | 90° | 90° | 90° |
| 预览旋转角度 | 90°+0°=90° | 90°+90°=180° | 90°+270°=0° |  |

MateBook Fold S产品由展开态->折叠态后，后置相机镜头会变为前置相机镜头。

#### 设备折叠能力

折叠电脑具备独特的折叠功能，在不同折叠状态下展现出不同的特性。

通过[display.isFoldable()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displayisfoldable10)接口可判断设备是否支持折叠，若支持则返回true，否则返回false。通过[display.getFoldStatus()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10)接口可获取折叠设备当前的折叠状态，返回结果可参考[FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10)。下表以MateBook Fold产品为例，展示了折叠电脑的折叠状态和属性。

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 设备形态 | 半折叠态（唤起全尺寸键盘） | 半折叠态（关闭全尺寸键盘） | 横向展开态 | 竖向展开态 |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/gAcvtmZoRXmWs564k0Uszw/zh-cn_image_0000002795858310.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8347593F7F7AB101A19A0BB6514A9E185502C2DBDDCCBC735A7CBBBFE9F0914) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/nU-qLWhQSoi_VdIucS-diQ/zh-cn_image_0000002795698394.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A8013DEA9F2A886715B69850671F01859BD5A5A59BC6FC0BD49C35D2F732F87) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/nKePZ0TTR-S3Ndh9PVgU1A/zh-cn_image_0000002824378349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A399FC1B02F0BC537AEC7465E3AD98213E376165FE6781A6F28A11373F83B323) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/GfoNmv63QsOncEzHHk-GsQ/zh-cn_image_0000002824258363.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DC9EE588FCC8B42F52C3CAE32210131C60998A8AF743D25D51E59103F24802) |
| isFoldable | true |  |  |  |
| [FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10) | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |  |  |
| [FoldCreaseRegion](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldcreaseregion10) | {"left":0,"top":1608,"width":2472,"height":82} |  |  |  |

设备折叠能力常用接口如下：

- 获取设备折叠状态相关接口
  | API | 说明 |
  | --- | --- |
  | [display.getFoldStatus()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) | 主动获取可折叠设备的当前折叠状态。具体折叠状态可参考上表中的FoldStatus行。 |
  | [display.on('foldStatusChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displayonfoldstatuschange10) | 开启折叠设备折叠状态变化的监听。当前设备物理折叠状态FoldStatus变化时，触发回调函数，返回折叠设备当前折叠状态。 |
- 获取可用区域相关接口
  | API | 说明 |
  | --- | --- |
  | display.[getAvailableArea()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#getavailablearea12) | 获取当前设备屏幕的可用区域，使用Promise异步回调，仅支持电脑设备。 |
  | display.[on('availableAreaChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#onavailableareachange12) | 开启当前设备屏幕的可用区域监听。当前设备屏幕有可用区域变化时，触发回调函数，返回可用区域，仅支持电脑设备。 |
  | [display.getDisplayByIdSync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetdisplaybyidsync12) | 返回displayId对应的display对象。其中包含电脑设备上屏幕的可用区域宽度availableWidth和高度availableHeight。display对应的区域可参考[屏幕规格信息](#section05491630111312)中的常用接口部分。 |
- 获取折痕区域相关接口
  | API | 说明 |
  | --- | --- |
  | [display.getCurrentFoldCreaseRegion()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetcurrentfoldcreaseregion10) | 在当前显示模式下获取折叠折痕区域。返回[FoldCreaseRegion](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldcreaseregion10)对象，即设备在当前显示模式下的折叠折痕区域。具体返回数据可参考[设备折叠能力](#section19816172214286)表中的FoldCreaseRegion行。 |

#### 创新与体验提升

#### 悬停态适配

悬停态支持设备平稳放置于桌面，实现免手持体验，常用于视频通话、视频播放、拍照、听歌等不需要频繁交互的场景。这种状态下，应用需要对中间折痕区域进行避让，并对上下两个界面进行悬停态布局适配。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/C2chcStmSISyAQaVYTtbGg/zh-cn_image_0000002795858314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D22BE33ACD5346024195E9D4808E15A436FD699329472BFEFF108B60370EB372)

#### 开合适配

开合连续性指在屏幕形态与窗口状态切换时，保持页面内容连贯，延续任务进度与运行状态。支持用户快速接续切换前的操作，打造流畅的切换体验。例如折叠电脑在半折叠态和展开态之间切换时，应用页面内容保持不变、状态无缝接续，保障使用体验不受影响。具体实现方案，可参考[开合连续](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135)章节。

#### 焦点导航

折叠电脑支持唤起全尺寸键盘，也可外接磁吸键盘，应用应支持通过键盘实现焦点导航，并配置获焦视觉效果，清晰指示当前焦点位置，以保证交互体验。开发方案请参考[焦点事件](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction#section168661941154220)。

#### 音频焦点适配

折叠电脑上前后台应用需从以下四个方面处理音频焦点问题：[音频焦点抢占流程](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-audio-focus-management#section1747213761316)，[音频流类型正确配置](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-audio-focus-management#section2888185819153)，[自定义焦点策略设置](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-audio-focus-management#section048671914296)，[焦点中断事件正确处理](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-audio-focus-management#section1664171514332)。

音频焦点的管理机制与其他设备大体相同，主要区别在于系统默认策略不一样，开发者可参考[自定义焦点策略设置](https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-audio-focus-management#section048671914296)查看电脑与其他设备间的差异。

#### 手写笔适配

部分折叠电脑搭载手写笔（如MateBook Fold S），支持无感连接与低延迟传输，开盒即用，适用于全局批注、提笔速记及按键遥控等功能场景，实现流畅自然的书写与交互体验。通过系统提供的[Pen Kit简介](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pen-introduction)能力，开发者可灵活接入手写套件、全局取色、一笔成形等接口，提升书写交互的扩展性与创作效率。

#### 设备常见适配问题

#### 设备类型区分

**如何区分MateBook Pro和MateBook Fold**

- 页面布局类问题：页面布局由窗口形态、窗口宽高、宽高比决定，无需区分具体产品型号或设备类型。例如：MateBook Fold横向展开态布局应与MateBook Pro保持一致；MateBook Fold其余状态对应lg横向断点，布局需与平板保持一致。因此布局适配只需判断断点、实现响应式布局即可，详情可参考断点的使用。
- 非页面布局或功能类问题：MateBook Pro与MateBook Fold的设备类型deviceType均为2in1。因此，需要通过isFoldable()判断是否为可折叠设备，MateBook Fold返回true，MateBook Pro返回false。

#### 页面异常

**折叠状态变化导致页面异常**

问题描述：当折叠电脑的折叠状态发生变化时，应用的页面布局出现异常。

可能原因：设备折叠状态发生变化时，窗口尺寸会同步改变。若应用未针对不同窗口尺寸适配页面布局，可能出现布局异常的问题。

解决措施：折叠电脑不同窗口尺寸的页面布局适配思路如下：

1. 使用自适应布局或百分比大小实现页面布局，当窗口尺寸发生变化时，可自适应调整宽高；
2. 结合业务场景，通过constraintSize约束组件最小宽高，避免内容被截断；
3. 设置自由窗口的最小宽高，防止窗口过小导致界面异常。

#### 窗口适配

**如何实现跨屏幕移动窗口**

问题描述：折叠电脑在半折叠态（关闭全尺寸键盘）下，上下两块屏幕均可独立操作。如果想将位于下屏的应用跨屏移动到上屏，应该如何操作？

解决措施：使用[moveWindowToGlobal()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#movewindowtoglobal15)接口实现跨屏幕移动窗口，将窗口从下屏移动至上屏。

**窗口变化时，应用对可用区域变化感知不及时**

问题描述：应用无法感知可用区域变化或感知存在延迟，直接调用moveTo()、resize()调整窗口大小或位置，导致窗口大小或位置异常。

解决措施：使用以下三种方法均可解决该问题：

- 调用display.getDisplayByIdSync()，根据displayId主动获取对应可用区域的display对象。
- 调用display.getAvailableArea()，主动获取当前设备屏幕的可用区域。
- 注册on('availableAreaChange')监听，实时监听设备屏幕可用区域的变化。

#### 相机开发

**相机预览画面旋转异常**

问题描述：折叠电脑屏幕旋转后，相机预览画面显示异常。

可能原因：屏幕旋转后，相机预览流未适配旋转后的预览角度，导致预览画面未同步更新。

解决措施：折叠电脑在不同设备形态下，屏幕状态存在差异，因此相机预览输出的原始图像需调整对应旋转角度，保证画面方向正确。（预览旋转角度 = 镜头安装角度 + 屏幕显示补偿角度，其中屏幕显示补偿角度与屏幕旋转角度一致；如需获取镜头安装角度，可参考：[getSupportedCameras()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedcameras)）

- 相机预览旋转角度与屏幕显示旋转角度（Display.rotation）相关，适配步骤如下：
  1. 调用session.commitConfig()完成配流。
  2. 通过display.getDefaultDisplaySync()接口获取Display对象并读取其rotation属性值，获得显示设备的屏幕旋转角度。
  3. 并根据相机镜头安装角度+屏幕显示旋转角度的值计算预览旋转角度，可参考相机硬件信息确认对应数值。
  4. 再调用setPreviewRotation()接口，设置图像的预览旋转角度。
  具体开发指导可参考适配相机旋转角度-[预览](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#预览)。
- 若三方应用对接预览流进行二次处理，导致无法直接使用系统的现有能力，将镜头安装角度补充到预览旋转角度中，可通过如下两种方案解决：
  - 若应用不需要非镜像成像，建议应用在预览流二次处理后，直接套用系统现有的角度计算方法，自行补偿相机镜头安装角度进行适配。
  - 若应用需要非镜像成像，建议应用在预览流二次处理后，自主实现角度计算逻辑进行适配。（非镜像成像场景下，自主适配的性能大大优于补偿相机镜头安装角度的方法）
