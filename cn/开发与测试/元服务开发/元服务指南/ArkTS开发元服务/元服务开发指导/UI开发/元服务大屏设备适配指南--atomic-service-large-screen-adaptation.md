---
title: "元服务大屏设备适配指南"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-large-screen-adaptation
fileName: atomic-service-large-screen-adaptation
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > UI开发"
updated: "2026-11-27 07:14:42"
---
# 元服务大屏设备适配指南

为保证用户在大尺寸屏幕设备（如折叠屏、平板、PC）使用元服务也有流畅友好的体验，本指南将提供大屏设备适配的相关建议，开发者可主动适配，也可采用默认方案适配，实现一次开发，覆盖多端设备。

#### 大屏设备主动适配

#### 为什么做主动适配

由于用户可在大屏设备上使用元服务，且有可能在不同尺寸视图下进行切换。为了保证元服务在不同尺寸屏幕下的体验流畅友好，建议开发者根据用户使用设备和场景，自行对元服务进行主动适配。

屏幕变大后，大屏可显示更多内容，提高显示和操作的效率，用户体验在某些方面有增值。

#### 如何适配布局

建议在产品设计的早期阶段就纳入多设备适配的考量，通过统一规划实现跨终端的功能布局与用户体验一致性。推荐采用响应式布局和自适应布局实现页面动态布局，如下图以手机设备为参照，体现在大屏设备适配后的布局效果。详细内容参考[多设备界面开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page)和[大屏应用UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561)中的关于布局的开发设计指南。

**图1 响应式布局示意图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/-Apla96dQl-aKDdTefRKgA/zh-cn_image_0000002797058308.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AA214A2E58BEF5D4B0EC73136F995E4E585C14E0F4196CA77E0C6583FB528AF)

**图2 自适应布局示意图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/MYvPPdUzTEaEKxFefHaUEg/zh-cn_image_0000002796898370.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=A41D0D0CFDA27DAF30FAFC5A624A8BFC53F5C1D195137F01007728EC6AB60773)

#### 未适配元服务在大屏设备上的默认体验

#### 不同设备默认体验效果

未进行适配的元服务，将采用如下默认体验效果在不同设备上展示运行元服务。简化开发者适配成本，保障多设备适配体验。如下图以手机为参照，体现不同大屏设备的默认体验效果。

| **直板机** | **大折叠-展开态** | **平板** | **PC** |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/VCLf_ep9Te-Z6GKJaq6SEw/zh-cn_image_0000002825418331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=434290022FC25D54180D338DE5BC966D3C667DAFE19AE80F23A5272E734F5B9B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/jVGAeZiuR2GHHvXVGLNOjA/zh-cn_image_0000002825338309.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=35ABCBA4007A362B58E87BCBB81C761FB884E140391DB5503B580F60630A7B6B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/uoqMxw42QdKuV1qH8Wx9pg/zh-cn_image_0000002797058310.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=594F89933D4192CCDC513FD52B7257EC1A721168C612DEE84C63B7D223A8D225) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/_KI_u3q2SbeacWZbDCVcbg/zh-cn_image_0000002796898372.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2CC029434E5E9FFD620C4EDB93E4E1D7FB4F6019E64CACC08779058D7E82FB8) |

#### 设置默认体验的操作指导

从API 20及以上版本支持，由开发者自主控制，通过3个字段管理元服务在不同设备的展示效果。

1. 设备类型**deviceType**：软件包声明平板、PC/2in1等设备类型，元服务才能在对应设备上发布上架。
2. 窗口大小自适应能力**resizable：**
  - 当值为true时，表示适配了如何适配布局章节的动态布局，支持在宽屏设备上全屏展示效果，如下图全屏动态布局；
  - 当值为false时，表示未适配宽屏设备，将以竖版默认兜底效果展示运行元服务，如下图悬浮窗和全屏兼容模式效果。
3. 支持悬浮窗**supportwindowmode**：
  - 当适配了悬浮窗，则以悬浮窗效果展示元服务；更推荐这种效果，体验出元服务的轻量极简体验；
  - 未适配悬浮窗时，则以全屏兼容模式展示元服务。
  | 全屏动态布局 | 悬浮窗 | 全屏兼容模式 |
  | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ODH-RW7lS3CbQ1zIGuCdew/zh-cn_image_0000002825418333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0869453AAEBC8904AAF25B20FC450F85F7947C411D7BA3E09B5FB8DB79E0B3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/44U8wmA7TDqnOtW3adIlIA/zh-cn_image_0000002825338311.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC1517B918CBAF5BA59EAD5C58AB36B56606EAD0D081FF47D3CAD4CA7029DBB1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/5kSB8E-bRO6WYdqYHBG0hA/zh-cn_image_0000002797058312.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=51049F6DD9BE6C857ECAE1CA166ED25A8E2C658CBEAA73BCE8FD54F3988CDEB9) |
