---
title: "金融理财类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples6-0000001793536905
fileName: responsive-design-examples6-0000001793536905
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-06-22 09:09:36"
---
# 金融理财类

金融理财类应用的目的是让用户更加便捷地办理金融业务。常见的有银行理财，股票，基金等类型的应用和业务场景，核心场景有数据查看、交易、财经资讯阅读等。

此类型的应用在多端设备的使用过程中，不仅要保障用户在办理金融业务的过程中正常使用，也要尽可能提升大屏幕的交互效率。

金融理财类应用有以下特点：

- 丰富的信息聚合
- 图表数据高效展示
- 便捷高效的交互方式

#### 首页的自适应布局

金融类应用的首页有入口图标、广告图、数据卡片等丰富的信息内容，在多端宽屏适配时可利用延伸布局和重复布局，充分利用大屏幕的优势，露出更多信息内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/c5yPiEyLQlmO9bW02Cq0vw/zh-cn_image_0000002364842901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=69453673F151BDAB80613327CA645CE097C664E0B0AF5F95347E04166C098FC0)

|  |
| --- |
| 银行理财类应用的首页通常会有图标、卡片和沉浸式广告图。在多端宽屏适配时，可通过延伸布局露出更多图标信息，当入口图标数量固定时，也可以通过图标背景的形变为宽屏设备提供更舒适的布局体验。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/BtiG_CGHSie5tywUxSk0Bw/zh-cn_image_0000002594442312.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AF679F48DC2C43E4D1FE00F97299337806BC2EAC0844BAD4A29367207AD2963) 延伸布局的开发指南，请参阅[自适应布局。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout) |
| 银行类应用建议在平板上，可在右侧展示更多的推荐内容，宽度可与直板机保持一致。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/t48G45bpRFmdWZKNJZPM8w/zh-cn_image_0000002330924614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1C80FEFE82CDF9ADE8D948B6E14699E4570312947C6A54E83FEBF75AF0ED073) |

#### 金融资讯页

#### 列表变瀑布流

金融类应用中通常会有金融资讯内容。不同于一般的新闻，金融资讯对于阅读效率有更高的诉求。建议在宽屏设备上，可以通过瀑布流布局露出更多的最新资讯动态内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/JxGPRQmrSK2312b2BF1q6Q/zh-cn_image_0000002364803065.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=43BD9BD489208EE837D409C2C5E464EA08F773143F6223B302E0335F52D64483)

#### 瀑布流的分栏布局

在资讯的瀑布流页面，点击某一个资讯卡片时，可使用分栏布局显示新闻资讯详情。该布局为用户快速切换查看不同资讯内容提供了便利。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/IhhYgpqMQ1-Kmf1QC-mxUQ/zh-cn_image_0000002364842929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=11DBCC9E50000B2BA14C05220D6AD01E7FE3D915C5562A45FBCAD9C48A19E48A)

在折叠屏设备上，支持对资讯页面布局切换的调整，用户可自由调整新闻信息流的显示方式，实现单列或双列布局的切换。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/jMB9guXWRmWt0bno0VRUUQ/zh-cn_image_0000002541310001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=78F3DEE52D7929F698F161AC9E50C272BFF4836D69A2489D154E37582B0F5F4F)

在资讯详情页的折叠屏设备上，支持把评论区位置挪移到右侧，实现一边看新闻，一边看相关评论和股票。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/gbDPTZpzQI-PylOz0uHasQ/zh-cn_image_0000002541270495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E265E41C520B6F86C4CC7C6D14A54EB46D914CE28FE3965B9967BB4DFED0B5F6)

#### 自选股

#### 高效的分栏布局

自选股等金融类页面，在宽屏设备上可通过分栏布局提供更高效的股票信息切换的体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/BS-eCGvXThmIE6-xDUF0WA/zh-cn_image_0000002364842933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=14B3FCEB7A33DAB25A40AD9E446AAB50B401D043FC2F16D68D75F0BE9EF1CF1B)

分栏的多端设计，在看行情的场景中，折叠屏可查看更多数据，平板端采用分栏布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/EfTM1ennQ26HXxgjX0MwRA/zh-cn_image_0000002364842921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BF3927846C3DDFE7958217BCAAB9697B5B85CAED9FDD19E60CE7420F47FED6A)

折叠屏上该类型页面，同样也可以使用分栏布局，有以下两种分栏布局样式的建议：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/BACHp-eJT-yCm3djHX4sWA/zh-cn_image_0000002364842937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=23F4667A90888CABCA419B2E7821654139F7A7D5A0E7A773B1E70C7CE0BE85EE)

分栏组件的开发指南，请参阅[一多开发实例 (银行理财)。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-financial-app#section1796912148314)

#### 交易页面

交易页面在宽屏设备上，建议以临时窗口的方式打开，避免页面跳转，在看K线图的同时交易，看股交易快人一步，体验更连续。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/AqtBj-8ARKqgP57OIIEdRQ/zh-cn_image_0000002509710972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=62C1854C3F96E476DDA3575121A2F525543DE519C147F50C5AFA9711033CC620)

#### 宫格卡片的多股同列

自选股页面，通常会有多股同列功能，可以使用多个卡片的宫格布局同时显示更多股票信息，利用宽屏优势露出更多列数内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ZgY_vd6nSRuNV2WKQ9zu5Q/zh-cn_image_0000002364842905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEB4BED7943C3AC45BE0F2707F758EBBB5409F336F42F06F1157D775FC0221A5)

**缩放股票列数**

支持通过双指缩放手势实现股票列表的调整，用户可自由调整显示列数，以达到最佳的视觉舒适度。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/7_HIVErqTQKyYKAq4D4oAA/zh-cn_image_0000002594747398.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=3628AF9BA99A72618A0EB30C2C3557A7366FA52692CEE6615B30CD0A2C3E1EAB)

**长按预览股票**

支持通过长按操作实现快速预览股票详情，点击窗口外区域或关闭按钮即可返回，从而实现快速查看股票详细信息的便捷操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/HXv6ICxzTcmEk1uEhBUPYg/zh-cn_image_0000002625347121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDD965D72E3EE65F41D476BE9923CE3DF78CD7FE9BF340D5806E560788AEEFAA)

#### 卡片的延伸形变和挪移布局

金融类应用中卡片类型较多，在宽屏设备上，可灵活使用卡片的延伸、形变或挪移布局。

卡片的延伸布局：在宽屏设备上，变成更长的卡片露出更多信息；

卡片的形变：在宽屏设备上露出下一层级信息，卡片的形状发生变化；

卡片的挪移布局：从上下的卡片变为左右结构的卡片。

下图为卡片从手机到宽屏设备，进行延伸布局 + 形变 + 挪移布局的示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/Zr5fUMwvRyqig_rb_YyBmg/zh-cn_image_0000002364842913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A70F478979C20EF6BABF896C0262E3E96ABCA73F706F42481338BAECFB74B0)

下图为卡片形变+挪移布局的示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/avndvNcJTPOMNEFKBUbqHA/zh-cn_image_0000002330924598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5D421511EF17C8C8333A1A6EA454552D98274BD0A456F5EE0067271DCF63F8D)

List 组件的开发指南，请参阅 [API 参考 (List)。](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)

#### 理财详情页

理财详情页，在平板上可把收益计算器页面呈现在右侧，宽度与直板机保持一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/Za3uXOQtS7KSIp2N5fUx_Q/zh-cn_image_0000002364803041.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=3035B16933F7476FDC6F7DB38BA3E6681D0C195EFED387278AAF948B9F57327F)

#### 账户页的挪移布局

账户页面在宽屏设备上可使用挪移布局，从而避免在宽屏设备上内容仅横向延伸过于单调。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/-3uhnNIARXOnPW9IvEfIzg/zh-cn_image_0000002364842945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA1556DED0DFA7226B89FFA6AF4782A7F78F4766B6A30D8A010043FCCC187F6D)
