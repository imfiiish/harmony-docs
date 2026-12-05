---
title: "即时操作"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/component_snackbar-0000002340726169
fileName: component_snackbar-0000002340726169
lang: cn
section: "设计 > 应用设计 > 控件 > 展示类"
updated: "2026-06-12 10:17:44"
---
# 即时操作

即时操作组件位于屏幕底部或固定位置，用于提供操作结果反馈、状态变更提示或轻量级通知。该组件支持自动关闭或手动关闭功能，确保不影响页面其他操作。

开发文档请参阅 [HDS SnackBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdssnackbar) 文档。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/4OFvjg-ARKuMWFwhB4VSFw/zh-cn_image_0000002311113840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=60637F733887D6581EC245F6CACF1D90ED8F8C424CD39054DC432282568B9BFA)

#### 如何使用

**即时操作是一种轻量的弹出类组件。**用于向用户显示即时信息的同时，提供简单的操作，如“撤销”“重试”。它通常会在屏幕的底部，不随页面滚动，不影响用户对页面的操作。

**根据配置类型可分为两种模式：定时关闭模式和常驻模式。**定时关闭模式支持配置5~10秒自动消失，为了减少对用户的干扰，应做到滑动屏幕时自动关闭即时操作组件。常驻模式通常用于提示登录、获取权限等对用户操作体验更重要的信息，需要提供关闭按钮。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/A5Uf4dSCTwyH-LA_aP4FbQ/zh-cn_image_0000002345102805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=B13FA8DE51487F73377BCEAD9B289F780013355D3B97AEFDE53DD69E47EFBF06) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/xgTknq9zS0mJyzVzAk-KhQ/zh-cn_image_0000002345102933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE9EA3B346E422657B4F6B89C9CF9DE8442116F1F13211EF05E6E68E4E695888) |
| 定时关闭模式 | 常驻模式 |

#### 视觉规则

#### 沉浸光感

组件已支持[沉浸光感](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/immersivelight-0000002612101053)样式，建议使用沉浸光感材质提升页面的精致度和空间感。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Lih7XSclRz2y8VY_S8Q6aA/zh-cn_image_0000002343725165.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD20853624843D285E0AF30AC2ED1A0BBBBF026AFD51199A27125A27B4BCC3B6)

**跟随系统色彩模式**

即时操作元素颜色支持系统深浅模式配置，同时前景元素支持配置主题色。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/LhK-_gFgSq-CIl_jYYJGZw/zh-cn_image_0000002344921881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=093089722211704D5BFEA08D256480CAAF77CF42C2809802ED652C549E366763) 系统浅色模式 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/XBZIDgVzR3yS3hqp8ZUrkQ/zh-cn_image_0000002310882240.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC5315560A6696C3DF7AE7233B081E5448E08A9CF0A97FFB128E0088D52CEB41) 系统深色模式 |

**布局规则**

**手机****竖屏**

默认情况下，即时操作宽度为基于宽度设备差异适应窗口宽度，最大宽度按照“窗口或屏幕宽度 - 两侧 Margin”来计算，当控件最大拉伸到400vp 宽度时不再跟随放大。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/j2R0n7mwQYi_Fg94mRSJXQ/zh-cn_image_0000002344686661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=13D0081D537C020E298CD4ACD67921ACE1E44305519123DF0D1D67F025912DD1) 弹出位置距离底部导航条 92 vp | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/AK6tFolNTm-RmkgssgtPqQ/zh-cn_image_0000002310807548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=04A2DB6D0659CFA3554E2C41B5510BACC7A2B5182EBAACD47AED2336EE5F5506) 存在底部页签的场景建议弹出位置距离底部页签 16 vp |

**手机横屏**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/I9R6w1ORSGyJHgJTL4hmvA/zh-cn_image_0000002310887508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=185F6FC434BE9DAE25571F001E1C9E2420FC08BE904820552212BEB6515D0299)

手机横屏情况下，宽度默认最大400 vp

**平板**

平板场景下，底部避让高度与手机规则相同，默认宽度最大400vp。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/IKTmL41CRg6ERhyWOO-rMA/zh-cn_image_0000002345057853.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBBF6CE48BD4A1E63623924AE6978929596C0F32DA87FDE9D4C9A88EC55FE200) 平板横屏 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/l_CgqS11SriY0PDORaxOKQ/zh-cn_image_0000002311058866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5776278A69D5FCC4A473432AB439215DC898ED81EBDF7AD660E2DA51C2AEB88) 平板竖屏 |

**电脑****设备**

在电脑设备上圆角、投影规格与手机有差异，同时默认会提供一圈描边用于提升识别性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/BWvTUkD4SP6miwkwbErXvw/zh-cn_image_0000002377673537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF22462D0E0C3966DDE7E61E705CFF9CFFCD8E9E028DF47DDFE2018876DBB4F9)

#### 开发文档

[HdsSnackBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdssnackbar)
