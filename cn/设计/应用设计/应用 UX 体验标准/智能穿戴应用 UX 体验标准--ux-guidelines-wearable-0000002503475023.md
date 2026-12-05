---
title: "智能穿戴应用 UX 体验标准"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-wearable-0000002503475023
fileName: ux-guidelines-wearable-0000002503475023
lang: cn
section: "设计 > 应用设计 > 应用 UX 体验标准"
updated: "2026-10-28 06:42:13"
---
# 智能穿戴应用 UX 体验标准

此标准为智能穿戴（含圆形屏、方形屏）特有体验标准，除了此标准，应用开发者也需要遵循通用应用体验标准中智能穿戴设备适用的部分

8.1 界面布局

|  |  |  |
| --- | --- | --- |
| 标准编号 | 8.1.1 | 圆形屏边距 |
| 标准描述 | 为避免文本与按钮在屏幕内截断与难以点击，设置安全边距，建议圆形屏应用使用文本居中对齐： 元素距离屏幕左侧间距 26vp 元素距离屏幕右侧间距 26vp 元素距离屏幕顶部间距 20vp 元素距离屏幕底部间距 6vp 长页面滑动到底部的边距 40vp ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/u0i2w6CIQV-NVjxK9WiIEg/zh-cn_image_0000002470874962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAD4CE44AFA24228723AC30C11AFD95B5FF1DAA3690FC8ED9647A7F2AADC572A) |  |
| 测试方法 | 应用在支持的所有设备类型上打开，获取应用上下左右的间距信息，观察间距是否满足要求。 |  |
| 判定标准 | 应用全屏情况下，观察关键交互功能是否避让安全间距 |  |
| 标准等级 | 必须 |  |
| 适用设备类型 | 智能穿戴 |  |
| 需考虑的特殊事项 | 无 |  |
| 系统能力 | 无系统能力，请遵循设计规范 |  |

|  |  |  |
| --- | --- | --- |
| 标准编号 | 8.1.2 | 方形屏边距 |
| 标准描述 | 为避免文本与按钮在屏幕内截断与难以点击，设置安全边距，建议方形屏应用使用文本左对齐： 元素距离屏幕左侧间距 12vp 元素距离屏幕右侧间距 12vp 元素距离屏幕顶部间距 12vp 元素距离屏幕底部间距 6vp 长页面滑动到底部的边距 36vp。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/UXzWg4z0TeecV86NejZEhQ/zh-cn_image_0000002503885433.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C20FF70350D7DBED3AC525C748E487FBB627B3B370B3C94544046EF3EE8BB2F6) |  |
| 测试方法 | 应用在支持的所有设备类型上打开，获取应用上下左右的间距信息，观察间距是否满足要求。 |  |
| 判定标准 | 应用全屏情况下，观察关键交互功能是否避让安全间距 |  |
| 标准等级 | 必须 |  |
| 适用设备类型 | 智能穿戴 |  |
| 需考虑的特殊事项 | 无 |  |
| 系统能力 | 无系统能力，请遵循设计规范 |  |

8.2 导航点

|  |  |  |
| --- | --- | --- |
| 标准编号 | 8.2.1 | 圆形屏导航点 |
| 标准描述 | 页面有不同的子类别，内容一屏显示不截断，为了保证页面导航清晰，使用Swiper导航点。如图示，横向布局页面使用横向导航点，纵向布局页面使用竖向导航点。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/ly3L-so3Tzeei7nd-qM57g/zh-cn_image_0000002503794837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E428ECE8B0BDB51F96827471BDA1131B7FCE5A2D30793FD0D50069F817250202) |  |
| 测试方法 | 应用在支持的所有设备类型上打开，获取应用上下切屏场景，观察横/纵向Swiper导航点是否满足要求。 |  |
| 判定标准 | 应用初始进入和切屏情况下，观察页面是否有Swiper导航点，点的数量与页面数量一一对应，且能同步切换。 |  |
| 标准等级 | 必须 |  |
| 适用设备类型 | 智能穿戴 |  |
| 需考虑的特殊事项 | 无 |  |
| 系统能力 | 请参阅[ArcSwiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arcswiper) |  |

|  |  |  |
| --- | --- | --- |
| 标准编号 | 8.2.2 | 方形屏导航点 |
| 标准描述 | 页面有不同的子类别，内容一屏显示不截断，为了保证页面导航清晰，使用Swiper导航点。如图示，横向布局页面使用横向导航点，纵向布局页面使用竖向导航点。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/2ZNoEPTKQs-xA72_tKAG8Q/zh-cn_image_0000002471007650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B76B7461900FD47BD8899C877EB50D5619C41C2A8702615D8F3FC284C55BC58D) 纵向导航点：垂直居中，宽度5vp，间隔4vp，主焦点长度14vp，边距为2vp。 横向导航点：水平居中，高度5vp，间隔4vp，主焦点长度10vp，边距为6vp。 |  |
| 测试方法 | 应用在支持的所有设备类型上打开，获取应用上下切屏场景，观察横/纵向Swiper导航点是否满足要求。 |  |
| 判定标准 | 应用初始进入和切屏情况下，观察页面是否有Swiper导航点，点的数量与页面数量一一对应，且能同步切换。 |  |
| 标准等级 | 必须 |  |
| 适用设备类型 | 智能穿戴 |  |
| 需考虑的特殊事项 | 无 |  |
| 系统能力 | 无系统能力，请遵循设计规范 |  |

8.3 圆形屏列表缩放

|  |  |  |
| --- | --- | --- |
| 标准编号 | 8.3 | 圆形屏列表缩放 |
| 标准描述 | 页面有2个以上长列表时，使用缩放效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/yoqEWbMiQ3OxmoNCQD9J1A/zh-cn_image_0000002507154635.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B133A7CD80151BD93E8DC5D28D9C16B0EAB7DC3DB46158680CA15B41FDB17B69) |  |
| 测试方法 | 应用在支持的所有设备类型上打开，获取应用长列表场景，观察列表缩放能力是否满足要求。 |  |
| 判定标准 | 中心列表缩放固定位108% 其余列表距离中心点越远，缩放值越小。 |  |
| 标准等级 | 必须 |  |
| 适用设备类型 | 智能穿戴 |  |
| 需考虑的特殊事项 | 无 |  |
| 系统能力 | 请参阅[ArcList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclist) |  |
