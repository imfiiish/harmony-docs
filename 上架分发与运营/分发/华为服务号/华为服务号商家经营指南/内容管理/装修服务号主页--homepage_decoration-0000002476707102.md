---
title: "装修服务号主页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/homepage_decoration-0000002476707102
fileName: homepage_decoration-0000002476707102
lang: cn
section: "上架分发与运营 > 分发 > 华为服务号 > 华为服务号商家经营指南 > 内容管理"
updated: "2026-11-11 01:50:36"
---
# 装修服务号主页

服务号主页是用户与服务号交互的重要入口，通过装修服务号主页，可以提升用户体验和服务效率，装修完成的服务号主页可以通过链接、二维码等方式用于推广。

**负一屏探索页面的发现与关注**：完成服务号主页画廊模式装修，服务号卡片会出现在负一屏探索页面中。平台基于主页素材自动生成服务号卡片，并推送到负一屏探索页面，提升服务号的曝光和关注。

**用户体验路径**：用户在桌面右滑至负一屏，上滑到最底部进入探索页面，系统会根据用户的使用习惯等算法策略推荐服务号卡片内容。

#### 装修画廊模式（推荐）

**一、概述**

本文档将详细介绍主页装修中3个核心装修模块的配置方法，帮助您打造一个引人注目、高效转化的服务号主页。

| 服务号主页（未装修效果） | 服务号主页（已装修效果） |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/nnTRyx_IQaWuLwZ39C0HPA/zh-cn_image_0000002589159023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=E474F01E0AB25C3154AE4109C65CF689DB3032D974A1F6D70F54E742FC0D5EB3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/VZTRGlgtTr2Z5zpMU_TIIg/zh-cn_image_0000002558679208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=761170F972009EF39150D909A8EEBF7E140B73638D522505AFCD213CD6639A4F) |

**二、 核心模块配置指南**

主页装修主要由三个区域构成：视觉沉浸区（头图）、转化引导区（商品组件） 和 转化引导区（热门活动）。

**视觉沉浸区（头图）**

功能简介：视觉沉浸区是用户进入服务号主页时首屏最醒目的区域。通过精心设计的头图，您可以快速传递品牌调性，营造第一印象，是提升品牌形象的关键。

配置路径：“[服务号管理](https://developer.huawei.com/consumer/cn/hdc-console/#/home/101653523124949886?iframeCtx=https%253A%252F%252Fdeveloper.huawei.com%252Fconsumer%252Fservice%252Fhbt%252FA2PMerchantPortalUI%252F%2523%252F)”> “内容管理”> “主页装修” > 点击左侧头图区域

配置步骤：

1. 上传图片
  - 直板机图片：点击“+”上传直板机背景图，选择一张适配主流直板机屏幕的图片。
  - 折叠屏图片：点击“+”上传折叠屏背景图，为折叠屏手机用户上传视野更广的专属图片。
2. 设置跳转目标
  - 在图片下方的配置区域，点击 “选择跳转目标”按钮。
  - 在弹出的窗口中，设置用户点击头图后跳转的落地页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/6e0bHs5TQV6djqDx2YDhlw/zh-cn_image_0000002558519568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=32DA971799AC47D461AB5EAF38F53204B38876F33F355A5A8FE9BED1FF2417D3)

**转化引导区（商品组件）**

功能简介：商品组件是一个结构化的商品展示货架，支持通过 Tab(标签页), 对商品进行分类管理。您可以在此展示核心产品、热门活动或专属服务。通过精美的图片、吸睛的标题和营销标签，引导用户点击。

配置路径：“[我的华为服务号](https://developer.huawei.com/consumer/cn/hdc-console#/home/101653523124949886?iframeCtx=https%253A%252F%252Fdeveloper.huawei.com%252Fconsumer%252Fservice%252Fhbt%252FA2PMerchantPortalUI%252F%2523%252F)” -“服务号管理”> “内容管理” > “主页装修” > 点击左侧商品组件区域

配置步骤：

第一步：管理 Tab（标签页）

Tab 是对商品进行分类的顶层结构，用户可以通过点击不同 Tab 查看不同类别的商品。

1. 添加 Tab：在配置界面顶部，点击 “+新增Tab”按钮，为您的商品创建一个分类。
2. 命名 Tab：
  - 当存在 2个或以上 Tab 时，必须为每个 Tab输入一个简短、清晰的名称,该名称将显示在用户端的标签栏上
  - 当仅有1个 Tab 时，无需填写名称，用户端将不显示Tab 栏，直接展示商品列表。
3. 删除 Tab：将鼠标悬停在已创建的 Tab 上，点击出现的“删除“”图标即可移除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/zzA4lEuSTpezQDQrvU8lMg/zh-cn_image_0000002589079085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5AB544D125E37A0D99DB09AFE88D55B3E439F68B3E4C16889E082CD729CC1E1)

规则说明：

- 最少配置：至少需要创建 1个 Tab，并在其下添加 4个商品组，该组件才能正常显示。
- 最多配置：最多支持创建 3个 Tab，每个 Tab 下最多可添加 6个商品组，总计最多 18个商品组。

- Tab 显示逻辑：
  - 1个 Tab：用户端不显示 Tab 栏，直接展示该 Tab 下的商品。
  - 2个及以上 Tab：用户端显示 Tab 栏，用户可以点击切换。

第二步：在 Tab 下添加商品组

1. 上传商品图片
  - 点击 “+上传图片” ，选择一张高清、能突出商品卖点或活动氛围的图片。
2. 填写商品信息
  - 商品名称：输入一个简短、有吸引力的名称（不超过6个字符），该名称将直接覆盖在图片上方。
  - 营销标签：输入一个标签名称（不超过10个字符），用于突出活动亮点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/Di36ms_NTQmwSktof1V5Jw/zh-cn_image_0000002589159025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=44FFC173D5F0B4CA528CDEB3763BC27355B8E4A1F00223E24D3E0BD1F21C28A5)
3. 设置跳转目标
  - 点击 “选择跳转目标” 按钮，设置用户点击该商品后跳转的落地页。
4. 添加更多商品
  - 若需展示多个商品，请重复以上步骤，继续添加新的商品组。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/EmO7q_4ZQk6EsUBE32qoQQ/zh-cn_image_0000002558679210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=699EBBE09DDD6A138BC2C90A2AE67AFC60D2CBAC5F99F1FE4F18F2B55593FFEF)

**转化引导区（热门活动）**

功能简介：热门活动位于商品组件下方，是一个横幅式的补充推广位。它适合承载与主推商品相关的次要活动、品牌宣传信息或长期的引导内容，作为主页转化的有益补充。

配置路径：“[我的华为服务号](https://developer.huawei.com/consumer/cn/hdc-console#/home/101653523124949886?iframeCtx=https%253A%252F%252Fdeveloper.huawei.com%252Fconsumer%252Fservice%252Fhbt%252FA2PMerchantPortalUI%252F%2523%252F)” ->“服务号管理”> 内容管理 -> 主页装修” -> 点击左侧热门活动区域

配置步骤：

1. 上传活动图片
  - 点击“+上传图片 ”，选择一张最能代表本次活动的精美图片。
2. 设置跳转目标
  - 点击 “选择跳转目标 ”按钮，将图片链接至活动的落地页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/DBxH4AyZSF-_vHnzrEDaxA/zh-cn_image_0000002558519570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=A11CE8765B3B7DA163C3D399DCBA80A95D131C64BA387211FD81B8A15D6C1DE4)

**三、 实时预览与发布**

为确保装修效果符合预期，我们提供了实时预览功能，支持在华为HarmonyOS5.0及以上版本系统设备上查看真实效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/kEEVUlVGQzyRT5FGWW9l2w/zh-cn_image_0000002589079087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E3AAF8341AF07ACB6723FD74D220A37DCD59FEE37D0FA6F87FA984152C1A554)

预览功能：

功能介绍：预览功能允许商家在正式发布前，通过手机扫码实时查看主页在不同设备（直板机、折叠屏、平板）上的显示效果和交互逻辑，以实现所有用户都能获得最佳的浏览体验。

操作步骤：

1. 进入预览：在主页装修配置页面的右上角，点击 “ 预览 ”按钮。
2. 扫码体验：屏幕上将弹出一个二维码。
3. 使用设备扫描：使用您的设备（HarmonyOS5.0及以上版本系统）扫描该二维码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/orbLwx9WShqVfTA57gELuw/zh-cn_image_0000002589159027.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=92E6174A8A50B80C550344521E95146B359C5E16F0E6DD0665A4455D52D5716A)

建议：

- 多设备验证：建议您在所有支持的设备视图下进行预览，特别是当您为“视觉沉浸区”上传了折叠屏专用背景图时，务必检查其显示效果。
- 交互测试：在预览模式下，点击所有可点击的元素（如头图、商品、活动横幅），测试跳转链接是否正确无误。
- 迭代优化：在预览中发现任何问题，可随时返回后台修改，然后刷新预览页面即可看到最新效果，直至满意为止。

当您通过预览确认所有配置无误后，点击页面右上角的 “提交” 按钮进行机审。

审核通过后，可点击“立即启用”即可将装修效果正式上线，所有访问服务号主页的用户将看到更新后的页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/GJmKpL31Tw-44cBJlg5WtA/zh-cn_image_0000002558679212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2052402CF13944320AB28FC021EB8FDAF63E6177563752400378102CBA035FD)

#### 装修名片模式

平台根据服务号基本信息自动生成名片模式（服务号主页默认样式），无需商家装修。效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/JtdjyMuiSN2xYtuVEJfeig/zh-cn_image_0000002651989006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=91DB3D75284DAA4C01AD52F34911EF7CA82CEA89EE2FD75E7D288173500149CE)
