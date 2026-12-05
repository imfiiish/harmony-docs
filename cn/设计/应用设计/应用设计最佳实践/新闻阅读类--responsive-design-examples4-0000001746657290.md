---
title: "新闻阅读类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples4-0000001746657290
fileName: responsive-design-examples4-0000001746657290
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-08-14 09:41:23"
---
# 新闻阅读类

新闻阅读类应用，本质是信息的聚合。首页、详情页、阅读小说类页面是此类应用的典型核心场景。在宽屏设备中，首页需要进行延伸布局、重复布局等适配，以确保浏览效率更高；详情页使用左右布局往往能获得更舒适的阅读方式，达到边看边评的效果。阅读小说类页面适配时， 页面布局能够根据屏幕尺寸自动调整，保证用户在不同设备的阅读体验。

#### 新闻类

#### 首页

**首页的响应式布局**

新闻信息流页面，应充分利用宽屏的优势，显示更多内容。可通过延伸布局、重复布局、瀑布插卡流布局等达到更好的宽屏浏览体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/--524aQaRae3iYYiJOdkRg/zh-cn_image_0000002330924842.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=18268CEDC4C3A85AD841717C2B90C0037AB4F5AFDFDEF8004A6734467524CBF7)

本场景的开发指南，请查阅[一多开发实例（新闻阅读类）- 首页推荐](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-news-read#section14315171817575)。

**顶部文字要闻：**采用挪移布局，将下方的新闻挪到右侧，在折叠屏、平板上依次递增一列 (折叠屏 2 列，平板 3 列)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/bMCJrcKYT8675MwjIZhkLA/zh-cn_image_0000002364843209.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDC43C36F879C548FC6E9A9760A55F5D03B8427894868F953E1AA8A441B818A9)

挪移布局的开发指南，请参阅[典型布局场景。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout)

**新闻大图卡片：**

范式 1：采用延伸布局，图片比例可跟随屏幕尺寸自适应变化，同时显示更多卡片数量。

范式 2：折叠屏采用杂志化卡片样式，直接露出新闻标题和摘要，平板可显示更多的宽卡片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/U22CwyVWSY-4H7QcQVFkFw/zh-cn_image_0000002364803325.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=107C27095794E8C0BFFC85259CC963720053E8B76AAE24826F883D6BE60698A0)

延伸布局的开发指南，请参阅[自适应布局。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout)

**上文下图：**在折叠屏上保持原有布局，在平板及更宽的设备上重复布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/wUYHVizfQhCGBqHJGwMYqw/zh-cn_image_0000002330765058.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA935E73504784C2C45E64DB7D2A784386C38E81470B67A41965F19F748F9812)

**左文右图：**手机上的单列信息，在折叠屏和平板上重复布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/PQJvvC-DTFKSx2rYjII0bg/zh-cn_image_0000002330765034.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A2FCFF33C266A0D8396735B72FF867246FC1E54C4D832F64DB9E7765DBD9F5C)

重复布局的开发指南，请参阅[典型布局场景](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout)。

**竖向视频卡片：**手机上的左图右文卡片，在折叠屏和平板上显示更多列该卡片内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/wp1-0a7OSzWupNZh3Mdeng/zh-cn_image_0000002330765046.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=755D9DA617D43510397C0D161451DF8D447354B84E51C5EC20EFA15AE508C596)

**大视频类新闻：**

范式 1：在折叠屏、平板上依次递增一列 (折叠屏 2 列，平板 3 列)，保证屏幕空间利用率。

范式 2：通过在大屏上通过挪移布局和添加摘要的方式，从上下布局自动切换为左右布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/A5fscGOHQ82-IJlYcvmZPw/zh-cn_image_0000002330924874.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=414CD5D7AC54A0F2DA0C87405A09BE299830C4B6B6C172D23C6FC19A55A7378B)

**横向滑动小视频：**该结构支持横向滑动，建议采用延伸布局，随着屏幕面积的增加，一屏显示更多小视频数量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Qs1TV8lnTA29FQ81THARkA/zh-cn_image_0000002330765018.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=681638F3FDB994937D1D90E3EFD7CFA9C53E48E8625459815716A311595B450A)

**首页的创新布局**

**列表变瀑布流**

手机上的图文列表布局，无论是上文下图还是左文右图，在折叠屏和平板上切换为瀑布流布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/kQtRaNByQ62hNE-8esIsjA/zh-cn_image_0000002330924894.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FE81A6A7A9AF063161038C3CE0EF25E9154D539222AF14B6965B57AEED9386F)

本场景的开发指南，请查阅[一多开发实例（新闻阅读类）- 精选发现](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-news-read#section195858247711)。

**列表变宫格**

手机上的列表结构的新闻，在宽屏设备上切换为宫格布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/9Mn_dKpTTki8h0qVU95vtw/zh-cn_image_0000002330924826.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B847216A41E27A2D90C7E693B3221959ECF80F6E6BE42079CA2480C425E97E)

**全屏新闻变瀑布流**

刷新闻是近年来出现一种新型新闻阅读模式，可以让用户沉浸地阅读新闻，但在宽屏设备上图片直接放大会导致图片过高，一屏幕内信息量太少的问题。建议针对本场景，可采用手机上的全屏新闻，在宽屏设备上自动切换为瀑布流布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/CbY-5T4yQQ-YRoSiG0GW7Q/zh-cn_image_0000002330924846.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DCE4F0DD95BCB62A761FD31A930AC87904EF65959E93D3AD1F45853092B4944)

本场景的开发指南，请参阅[一多开发实例 (新闻阅读)-刷新闻](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-news-read#section16811756205811)。

#### 新闻详情页

**边看边评**

当用户阅读新闻详情时，为确保沉浸式阅读体验，默认全屏图文显示，保持两侧边距适中，避免图文内容左右留白。同时，为确保更高的屏幕空间利用率建议采用挪移布局，将评论区挪移到新闻右侧，实现边看边评的效果。建议允许用户手动切换布局，提供更自由的新闻阅读体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/YTOo3P9HQ1K9Vc83PH6b8w/zh-cn_image_0000002330924830.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CB43E6054DEDB18391247E5E92A184978C9E214EF3F64FFE880C9D4772022F1)

折叠屏上建议按照约 6:4 的正文与评论的宽度比例，平板和更大尺寸的屏幕设备上建议右侧评论区固定 480vp 的宽度。

通过按钮切换布局的示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/P6CGoerfT5KmE5FUUc1MhA/zh-cn_image_0000002330765070.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=24CC4CA9E481DC6346F82EA710910B83541D08502E2BF3FFEA93198910D5797D)

当评论内容少时，评论下方可露出更多相关内容的示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/3ctpSveuTse_lkD8bQfYAA/zh-cn_image_0000002330765022.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9D0AEE000C3EF35C9659997686AFEFE701179A4BA8767615C95FACF5EA2BF9B)

在折叠屏和平板上，竖向或者方形图片经常出现图片过高导致一屏显示不完整的情况，严重影响浏览效率。针对本情况，建议竖向图片高度约 0.6 倍屏幕高 ( 超长图除外) 。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/UFu5_vtcRHC3ztYfFSiNvQ/zh-cn_image_0000002364843153.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E04EB9D778B3EB93FBDDB1179BEF544742B5F80B306850184D8C8010B9382165)

本场景的开发指南，请参阅[一多开发实例（新闻阅读类）- 新闻详情](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-news-read#section14945393581)。

**沉浸浏览**

在新闻详情页，建议通过上滑时隐藏标题栏、工具栏，下滑或停留超过一定时长恢复显示标题栏、工具栏的方式，提供更沉浸的浏览体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/2CZHzsntSWeNoOXV7PSdGA/zh-cn_image_0000002623531939.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=705D4CE556F5B3533BDC6A16C7A8F7E6930F732E30A32EC60EB55987E9873A5E)

**文字大小调节**

在阅读新闻时，为满足不同用户群体对于文字大小和浏览效率的诉求，建议支持通过双指缩放调整文字大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/Iedm6XToQMyyeDMYLE3_Xw/zh-cn_image_0000002623691877.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=45412E9E7291FE6F427D7CA81E4E8348D19B89952532A1AFB051AC26013E306A)

#### 阅读类

在该场景下，需充分考虑多设备兼容性和舒适便捷的阅读体验。针对不同页面场景，我们要找到合适的页面布局，以提升在不同设备上的用户体验。

#### 书架

**重复布局**

书架是阅读场景的常用页面，根据不同设备的屏幕尺寸，调整书架的布局和元素大小。在折叠屏及平板上，建议采用重复布局，增加一屏书籍显示数量，以容纳更多的书籍信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/J1USeo6tRWeuucUwf9gH4g/zh-cn_image_0000002593092722.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFA4CAC0AF501E31DD4C4F8455F0930C6FF24D8AEABCDCABE57D3A8AC3EB2673)

**沉浸浏览**

在浏览书籍列表时，建议采用沉浸浏览的方式：上滑时隐藏标题栏、工具栏，下滑或停留超过一定时长恢复显示标题栏、工具栏的方式，提供更沉浸的浏览体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/wNwiiNYITp6cT31AOeZ09A/zh-cn_image_0000002624854917.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F0A44D8BA4EBD38E527C566DFF2DF3E92C1DE68A7A6F7658A821998234989DB)

#### 书籍简介

简介提供了书籍的主要内容概述，帮助读者快速了解书籍的主题、风格和故事梗概。在折叠屏和平板上，可以考虑双页显示，即左右两块阅读区域，提高阅读效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/0IljXg7HQLmevmTvWwdVSQ/zh-cn_image_0000002330924838.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC9E33396646F9065D7573EDFBDB1474285B18135701613AA3C433BAB2FBBEA9)

#### 阅读器

**默认布局**

随着屏幕变宽，阅读内容可以考虑采用双页布局的方式，避免 1 行文本字数过多导致阅读困难。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/lXCEjdzaTc6Ek81d4Zy8LQ/zh-cn_image_0000002591913922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A9EC16D7B086F9EEB33C88FDF0F25CEFEBB82734A37B368ACCE8098DCA3379B)

屏幕双边宽度小于 840vp 的设备，建议在竖屏、横屏下统一默认单页布局。

屏幕任意一边宽度大于 840vp 的设备，建议在竖屏下保持单页布局，横屏下默认双页布局，支持手动切换为单页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/hAFRB2x2TmWZ10_PdrOngA/zh-cn_image_0000002622433489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AABBD701CBC7929CFEFC4398DD88680AC208B9A5D65CBD7CF7B9C4275D7A293)

**默认字号**

阅读页提供合理的初始默认字号大小以保障舒适的阅读体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/eKyxMF4XQ9SUKIsGPLSeBA/zh-cn_image_0000002622387561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=631ADA1805B18D38D93D33D35B16343F8B1EF18E5B3BA606F0057532C04FEFAB)

屏幕双边宽度小于 1140vp 的设备，默认字号 S 级推荐值为 22fp，建议范围 18fp~24fp。

屏幕任意一边宽度大于 1140vp 的设备，默认字号 S 级推荐值为 24fp，建议范围为 20fp~28fp。

**文字大小调节**

在阅读页中，文字大小舒适度至关重要，建议可以通过双指缩放的交互方式，来达到快速切换文字大小档位的目的，提高操作效率。

**对比度**

较高的颜色对比度可以使内容更容易阅读。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/V97cdx-MRzO0ugBn3tjK4A/zh-cn_image_0000002591867978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=03E72621702B4BB8B067DF718734671115754EA797E80DF605657377F6DCE17F)

文字与背景的颜色对比度建议：

浅色背景时对比度大于 3:1，S 级推荐值为 4.5:1。

深色背景时对比度大于 5:1，但不超过 15:1。

**默认行高**

阅读内容时，行高和段间距进行适当留白可以稳定用户连续阅读的视线动向。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/lWoSp_uETFyX0I64DaWeYA/zh-cn_image_0000002591867976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E81B60D9A70B05EB7CC7DC8F4998267E89621DF3CD69F7D7AECF334F26A7624)

建议行高跟随字号大小线性变化，初始默认行高 S 级推荐值为 1.9 倍字号，建议范围为 1.5 倍字号~2.3 倍字号。

建议段间距跟随行高大小线性变化，取值为行高的一半。

#### 搜索

在不同设备上，搜索推荐应能自动调整展示形式。例如，手机和折叠屏上全屏显示推荐内容，平板上则可以考虑窗口化显示，即在搜索框下方以浅层窗口的样式出现。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/AX1CAPVaQN2fVZ7fyKP6uA/zh-cn_image_0000002593092812.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFCD7F307AD8633872694C5C0A426909A8AD14AB01310BC4EDCDC21EB62ABD4E)
