---
title: "元服务SKILL设计规范"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/skill-design
fileName: skill-design
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > 元服务SKILL开发指南"
updated: "2026-11-27 07:14:25"
---
# 元服务SKILL设计规范

#### 规范概述

本规范定义元服务SKILL卡片视觉、布局、多端适配与基础交互标准，用于指导元服务SKILL卡片的设计与开发。规范目标：在支持业务灵活自定义的前提下，保障在手机、大屏、折叠屏等不同终端，浅色/深色系统主题下界面风格统一、交互体验一致。所有尺寸单位为vp，为鸿蒙自适应像素单位。

#### 卡片尺寸布局规范

SKILL卡片高度可根据业务内容实际情况自定义，**最大高度不超过476vp**。

大屏设备卡片宽度支持加宽适配，**最大宽度不超过392vp**；高度默认采用wrap-content自适应布局，跟随内部内容自动撑开，同时受全局高度约束，**最大高度不超过476vp**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/lCORMUsIRtel-tY_UtlsrA/zh-cn_image_0000002811993079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=023EAA78D929EE28BE76A5C9B8A792E795E2D976112C10A79EEF5302BA26DD13)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/HGiP-6_XSo6UDW8GnsG7og/zh-cn_image_0000002812072975.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE45248C692CEE1E9D222A3D3709937E5087C3B3898A99F22F65E182D469C888)

业务可在上限范围内自由设计卡片内容；内容过多时，开发者需自行做内容截断、滚动或折叠处理，禁止卡片渲染后突破476vp高度限制。

#### 卡片基础视觉样式规范

卡片内边距固定**12vp**，卡片圆角固定**20vp**。

背景色跟随系统主题自动切换：

- Light（浅色）模式：卡片背景色 #FFFFFF。
- Dark（深色）模式：卡片默认背景色 #2E3033。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/ySoZUV_aSHG2JC8XrSd9dw/zh-cn_image_0000002782793452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=F346A2F2E711ECFB2071732BA4DDCE6A4D44115E4D44672C5E2BF788A126C840)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/vubn5JsbQG6QtImZYiorqg/zh-cn_image_0000002782633516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C63C16275A981AAD5B374B35D73715686D2C166B936FF09AA7E79C0776FC675)

内边距、圆角为平台统一基础样式，无特殊评审通过场景不可修改；背景色建议直接使用规范色值，如需自定义背景，需保证深浅模式下可读性与对比度达标。

#### 页面跳转交互规范

调用 openDetailPage 接口，可以**半屏打开元服务详情页面**。半屏弹窗保留底层卡片上下文，适合查看详情、次级操作场景，在手机、大屏、折叠屏设备均可生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/F-XjfgZVTvOGBClP6qGt2w/zh-cn_image_0000002811993081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=08CE36B0DFC9BA6803E25F742009C4DDF91F1BCC3916403F8BC9A9FAA99EA2AE)

#### 折叠屏设备适配

SKILL卡片支持折叠屏多形态自动适配，在折叠态与展开态下自动调整布局，保证卡片完整展示、无拉伸、布局不乱。开发需验证两种形态下卡片尺寸适配性、内容排版一致性和点击区域的交互性。

折叠屏显示效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/fooDCx7ARhemWPoSaBCKWQ/zh-cn_image_0000002812072977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=45C2F272663AB7024C9AD1D850E8191B0BC6000E21E8B25ACD388284F6F11E91)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/rwnMdCs2S_WGOtkNZPWmsw/zh-cn_image_0000002782793454.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=116FE99C27D78774ED2B4125ADD6EA8FD75CF2BE6B5CF4FB12DF6AAA3DE95D7F)

#### 约束与校验规则

1. 尺寸上限为强制约束：卡片高度上限476vp、大屏宽度上限392vp，开发自测必须校验。
2. 深浅主题切换需实时响应，卡片背景色自动切换，不缓存静态主题样式。
3. 折叠屏场景需同时验证折叠/展开双状态，保证卡片不跨折痕异常裁切。
