---
title: "影音娱乐类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849
fileName: responsive-design-examples1-0000001957369849
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-12-02 11:22:30"
---
# 影音娱乐类

长视频、短视频、直播、音乐等类型的应用或业务场景很常见。这类场景的核心都是沉浸式的视频播放和互动，围绕此核心场景，此类应用有如下特点：

- 海量视频内容资源 (一应俱全)
- 沉浸式视频播放状态 (持续粘性)
- 简单的信息架构，层级扁平 (适合做特殊设计优化)
- 快捷的手势交互，易学，沉浸感强 (操作流)
- 注重作者与观赏者的互动 (社交因素)
- 探索延展相关业务：多方同台直播、视频内商品推广 (商业机会)

#### 长视频

#### 沉浸式广告

在视频应用中，首页顶部往往会有广告内容。针对影音场景，使用沉浸式广告图可以达到更好的沉浸式体验效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/YM-y8oDuSomGHmGykpJbMg/zh-cn_image_0000002330765322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6FD672F5045A5E448EF1CD4D2132B3DAD8C69420C85D15909BE3CB60D344C41)

#### 自适应广告卡片

也可以使用卡片样式的广告图，在宽屏设备上广告卡片延伸布局，同时结合设备的物理尺寸适当进行广告卡片的形变，广告图内容自适应裁剪。需要确保卡片样式的广告图在多端都有较好的显示效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/ctpVC8mpTSu7Em5AIIwmVg/zh-cn_image_0000002594850172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C2B30E97411F87FBE72313605DD0379B70911E955AE70FCD11C387A9D0D436F)

除了广告卡片的自适应形变外，还可以基于设备物理尺寸进行广告卡片的布局创新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/JwezRfEJQzm69n192-sqbA/zh-cn_image_0000002594831342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=57386FC6C2B0B56DFA6CEFD5D8F1A87FBA2582376F3AAC9F55E190151E59C390)

本场景的开发指南，请参阅[一多开发实例(长视频)-首页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section109591922155720)。

#### 可缩放宫格卡片

视频应用首页通常会有宫格卡片，通常折叠屏和平板竖屏最佳 3 列卡片，平板横屏最佳 5 列卡片。为满足不同用户群体对于卡片大小和浏览效率的诉求，宫格或瀑布流的布局建议支持通过双指缩放进行卡片列数的调整。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/LdHPCFFpSlCuCrpJlopFRg/zh-cn_image_0000002594671474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C907F624221107E9D6228A2325D451B7EB3EB961558B9D264BD93FE16BE4862B)

本场景的开发指南，请参阅[一多开发实例(长视频)-首页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section109591922155720)。

#### 长按播放预览

长按视频卡片后，可进行视频内容的播放预览，并针对该视频内容提供一些快捷操作菜单。应用根据业务诉求自定义长按后的菜单项内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/JJBYozF6TTuG2anam_Eyuw/zh-cn_image_0000002625110995.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B3802FF509C84F75771DB796798A3E798E71B683667B0A6A3A9B3E971920335)

本场景的开发指南，请参阅[一多开发实例(长视频)-首页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section109591922155720)。

#### 浅层级搜索

在应用内进行搜索时，建议原页面内容和搜索页面的层级不切换，搜索框一镜到底的变化，提供更轻的搜索体验。同时充分利用搜索推荐页、搜索结果页在宽屏设备上显示面积大的优势，提升搜索效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/l9cGRSeTTYGtIRxX5hdDnA/zh-cn_image_0000002625110999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFC877C2184B4AC768CFB187989117176798A52E7C894B16890CECA3F8C84CAE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/22ONkeMgTyWA_WKpFznhAg/zh-cn_image_0000002625190843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A52EE4318D871ED0461228EAFBAE5BC04E59393163FC6B7AF5E7322CE6ED146)

本场景的开发指南，请参阅[一多开发实例(长视频)-搜索页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section1932711221013)。

#### 边看边评

看视频时，经常会有同时看评论的诉求。在折叠屏上，可向上拖动调整评论区高度，提供更大的评论区域；在平板横屏时默认右侧显示评论区域，可向左拖动调整评论区宽度，提供更大的评论区域；在电脑设备上可自由调节视频应用窗口尺寸，视频和评论区域的布局跟随窗口尺寸自适应调整。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/WTz7ptJiTKCIeDOE5Dzfvw/zh-cn_image_0000002594671482.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBAECA92D1223B1986B19B33D478FDD91936ED1F293909CDBF85FB44B36D65F2)

本场景的开发指南，请参阅[一多开发实例(长视频)-视频详情页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section9259381113)。

#### 沉浸全屏播放

全屏播放视频，上下有黑边时，弹幕仅在上方黑边区域内显示；上下没有黑边时，建议在视频画面内显示的弹幕不要太多。电脑设备上播放视频时，建议支持沉浸式窗口样式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Ndx17owsQnuK_wT3SCbMTg/zh-cn_image_0000002330925170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8F2DA599B83EADDA2F69272CA1339EB09F9C8D84EA2BCEA331259D263AE034E)

全屏播放视频时，点击选集、倍数等操作，通过侧边或底部面板的方式来呈现临时的操作内容。

在手机横屏、折叠屏折叠态横屏、平板和电脑上，从屏幕右侧触发侧边面板；在折叠屏展开态从屏幕底部触发底部面板，展开态和悬停态的体验一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Loszv4W6TRSqufyhfBQs8w/zh-cn_image_0000002594671490.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0B0AE083FD9DEC676602FC9FAD815992602B370D1C254D4A5A9A943521DEB8D)

在类似折叠屏展开态这种方形尺寸屏幕的设备上，点击“全屏播放”按钮，视频画面不旋转。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/c7eFnhqZQpWWJ8s7_3Qicg/zh-cn_image_0000002594831480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ACC4F58806807CF114A41ED41EF0C64AF70441947979C8D6AE162530445947A)

#### 视频悬停播放

在折叠屏展开态，全屏播放视频或在视频详情页播放视频时，将设备折叠，以上两种情况均自动切换至悬停态的沉浸播放视频体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/SS71i2YuRKa67IajPbmgjw/zh-cn_image_0000002594831484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=5794AEF352DD668DEE214190C37C9890B1CAABCAB63FE5AA1191BA454981A9E7)

本场景的开发指南，请参阅[一多开发实例(长视频)-全屏播放页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section2899145416113)。

#### 短视频

#### 侧边面板边看边评

浏览短视频同时看评论是常见的操作，在宽屏设备上可以通过侧边面板为用户提供更好的边看边评体验。

在手机和折叠屏上，默认全屏显示短视频内容，点击评论按钮后分别在底部或侧边展开评论面板。在平板和电脑上由于屏幕足够宽，可直接显示短视频的评论内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/1et_Jks0QASCuOJg9_F7CA/zh-cn_image_0000002625191103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D3D25213618F577611DC299DD592C368CC2E5E4FEB3F86B27C6B25CDDA207F)

在手机或折叠屏上，点击评论按钮展开评论面板：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/rXKdjBgSTPmMeNA2zvAgOA/zh-cn_image_0000002625209753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0441E0CAA28F6478D78EC0D67E88325140BD6CF547C35A0433DBC9D98F9B0834)

查看横向短视频时，点击展开评论：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/2ca3Jyf8Rea8T8N7SMapgQ/zh-cn_image_0000002594671824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=03EE203E3B9214E2F22BF917481ED7E3D6B5384DB4936A1128B5DAEA228598E3)

同时显示短视频和评论时，建议支持继续上滑切换短视频内容：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/pLRTcwm-THuoh1Ws8TU-7w/zh-cn_image_0000002594831758.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C71358944F75A8F07A9288F60FA21AE1045E6C7BB249F6FF2150E4ED5FED4F0B)

本场景的开发指南，请参阅[一多开发实例(短视频)-评论页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-short-video-app#section093743919159)。

#### 侧边面板个人详情

还可以在侧边面板显示个人详情页，提供快速切换视频的体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/t9m5-uh8SAKQfNFmkpt9Wg/zh-cn_image_0000002625191201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=912F0D099608F84A0475DF68B94E03D857F37C004620AB87D855631580A6962F)

多端的个人详情页面：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/DLaMbT9SRbiyl0G79yKjCQ/zh-cn_image_0000002625191407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=85D1C39EDF69BAD943326E0F55C854BFBE8C6F720ACB75ACF1FD2FB2F02D095D)

本场景的开发指南，请参阅[一多开发实例(短视频)-个人作品页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-short-video-app#section1911216483325)。

#### 侧边面板快捷手势

在通过宫格瀑布流界面点击进入的视频播放页中，可以提供全局滑动手势，帮助用户实现更浅层的浏览、筛选体验。

- 在屏内右滑，调出左侧侧边面板，呈现上一级的宫格瀑布流，切换其他视频播放；
- 在屏内左滑，调出右侧侧边面板，呈现下一级的个人详情页，挑选该博主的其他视频播放。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/mZta6j9dTr-W-OpNs2v3dg/zh-cn_image_0000002594672088.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=09AA711E538D0B61CDE6BF25AF63E8D8AFAE082FBBFBB1A6BE688BAD302D38E1)

需注意，应用在划分快捷手势热区时，需避开全局系统返回手势热区。

系统返回手势在屏幕两侧的热区宽度均为 16vp，多端保持一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/fQf0tPqLQ7CQwQS43xueUA/zh-cn_image_0000002625111595.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAFC186B8E0B9EF7C0E2EA52571914569F93379528B8CEA583B0DA248E404C73)

多端的宫格瀑布流页面：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/IQFA4euXSVaxQ2575qX-xQ/zh-cn_image_0000002625111605.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA7F1690299865AAE70A88C9C1772A64D961F6EC9A664D65B2A62579ABDF97BE)

#### 画中画体验

建议支持画中画能力，用户可在浏览其他内容的同时通过悬浮小窗继续观看视频。

- 开启方式一：点击视频播放页的画中画按钮，调起悬浮小窗；
- 开启方式二：点击返回键或使用全局返回手势，在返回上一级界面的同时调起悬浮小窗。
- 首次使用时，建议直接调起授权弹窗，引导用户开启画中画权限。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/brLhEZ7ES5-v8nhFqUNwyw/zh-cn_image_0000002594672104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC920328FA6EFEFF2F53B49A3C83BC3912B2E5712586B9F608D5727A0507E8E1)

#### 半模态窗口分享

在应用内进行分享等快捷操作时，可以通过系统的半模态控件，实现更轻的分享体验，避免大面积的页面跳转，也可以直接调用系统提供的分享能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/0Qsv_8x2RCqY1072hi4Syg/zh-cn_image_0000002594832024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E33069183C00BD8A4989725AE84C4A90459E008143BC9338556FB45D2BE88F3A)

#### 短视频悬停

短视频场景需要适配悬停体验，在上半屏显示短视频内容和相关的文本信息，下半屏显示操作类功能。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/bbVxQndATBO2KLCdUPgBhQ/zh-cn_image_0000002625191471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DF9AA61148499B7FAAE0A04C692C0692D841DEECD7A6EDBBA33D8F59ACDE2F4)

#### 短视频沉浸式

短视频沉浸是一种通过全屏展示、弱化界面干扰，让用户专注于视频内容的呈现模式。针对主流的9:16比例视频进行处理，结合屏幕比例尺寸、系统控件布局、视频裁剪等技术，以增强视觉沉浸感。开发者可参考 adaptive_video 使用说明进行适配与快速上手，短视频浏览区域将综合考虑页面窗口尺寸、视频比例、Tab导航栏高度等信息，根据沉浸规则计算沉浸式布局方案。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/cpyIP54UQGqNrfcq4DesxQ/zh-cn_image_0000002624498717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D79A0F3558FBA6106F46FD19C8C72EE3F73C06E21B4589F4651270FD0171398)

以下是adaptive_video 使用的沉浸布局计算规则

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/WR_5qkj1RUquDwuOSSbvWA/zh-cn_image_0000002624618679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E80E6CA0FD005C498C1C7FDACE37042B14F4D2B4E597611941B00C4DB574677)

| 序号 | 窗口宽高比X | 沉浸规则描述 |
| --- | --- | --- |
| 1 | X < 9:20 | 窗口高度减去底部导航栏高度，状态栏高度后，等比例缩放视频至视频可视区域宽高比为 9:17.8，并居中显示在剩余区域，左右超出窗口部分裁剪 |
| 2 | 9:20 ≤ X < 9:18 | 窗口高度减去底部导航栏高度后，视频内容缩放至剩余区域高度撑满，左右超出部分裁剪；状态栏沉浸、底部tab不沉浸 |
| 3 | 9:18 ≤ X < 9:14.4 | 9:18 ≤ X < 9:16 视频缩放至窗口高度撑满，左右超出窗口部分裁剪状态栏和底部tab都沉浸 9:16 ≤ X < 9:14.4 视频缩放至将窗口宽度撑满，上下超出窗口部分裁剪状态栏和底部tab都沉浸 |
| 4 | 9:14.4 ≤ X | 视频将窗口高度撑满，视频宽等比例缩放，状态栏和底部tab都沉浸 |

#### 音乐听书

#### 沉浸广告

音乐听书类应用中，比如音乐厅页面，顶部沉浸式广告，建议在直板机和折叠屏上可保持沉浸体验，在平板和电脑上可变为自适应卡片创新布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/qO2-phJnS-CPApq5WEAQ9Q/zh-cn_image_0000002625111899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA69350D32A48CDA7C5AB03E6CA1C81F1879CA37F10BEDF6D27FC6556513829D)

#### 浅层级搜索

搜索页是音乐听书类应用的典型页面，建议在直板机和折叠屏上全屏显示，平板和电脑上可考虑在搜索框下方以浅层窗口的样式出现。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/hfL8d0MXQ2ecbIH7HXcplQ/zh-cn_image_0000002625191803.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F501F889C987914E65878B196E3ECFAAACABB571E40583AF356C59DE948F4B6)

搜索后结果列表，在直板机上单列呈现，在折叠屏、平板和电脑上双列，可呈现更多信息，提升用户获取信息的效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/BdkGRqpERn2PPIOu1VK2RA/zh-cn_image_0000002625111947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB27613F1609A7DB57AE4613791EF6231514AA6B4251734817A5B452AADB6ADD)

#### 左右布局播放

播放页面，在折叠屏、平板和电脑上左右布局，左侧歌曲配图和播放按钮右侧歌词（或音频正文内容），提高屏幕的使用效率，避免图片或留白过大。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/sNS9ZIMrSHiTeTdXh9F2Gw/zh-cn_image_0000002594672442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E48DF33A1DD0543088FA078D278157A56D26C789BB2D761FAB8C77A6F989160F)

#### 浅层窗口列表

在播放页切换歌曲的场景直板机上半模态列表，在折叠屏、平板和电脑上可调用半模态窗口，实现更轻的歌曲切换，避免页面大面积跳转。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/6muuxfUPSI2c1Fewuu6Drw/zh-cn_image_0000002594832392.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AE543BFCD5760BEE59F1287A43DB21693147E8E9F941844B9B79E75FC975661)

#### 排行榜

排行榜页面，在直板机上一般单列，建议在折叠屏、平板和电脑上重复布局，单列变为双列。宽屏显示更多的内容，提升用户获取信息效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/J44MYq14TAyEEqF3j3JnXg/zh-cn_image_0000002625111993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC28CC1CBA8CF24F063C4C9E98D213DC337C46AC1D47C41C32B0B3A4CEABD606)
