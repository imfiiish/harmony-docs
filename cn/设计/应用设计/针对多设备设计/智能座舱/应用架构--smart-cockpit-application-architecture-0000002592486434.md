---
title: "应用架构"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/smart-cockpit-application-architecture-0000002592486434
fileName: smart-cockpit-application-architecture-0000002592486434
lang: cn
section: "设计 > 应用设计 > 针对多设备设计 > 智能座舱"
updated: "2026-07-13 09:51:23"
---
# 应用架构

应用架构是应用对外呈现的基础结构，是系统风格的体现形式之一。通常情况下，三方应用一级界面建议跟车载鸿蒙自研应用保持类似架构，并遵循人因建议的最小图标、字号、热区大小等，保证应用整体体验一致性和操作的易用性，同时在多尺寸与比例的屏幕下要做好响应式布局，避免内容被不同屏幕截断而影响实际使用体验。典型应用架构包括：一级界面框架、侧边栏、内容区。

#### 一级界面框架

从车载场景高效操作的角度，建议全屏状态的一级界面框架由侧边栏 + 内容区构成，应用需进行适配调整。界面也需要灵活适配多屏幕比例，避免由于写死某一比例而导致界面显示内容被截断，详细规格请参阅[响应式布局方法](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/EDHKDi5ZR5-iABeRUGMIvg/zh-cn_image_0000002636135284.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F63D895ED48473FB9BE2634C10EC420B31EEF2D91B3EE9BB17C6BA25AB5CBEA)

应用界面需要适配多屏幕比例下的分屏状态，根据断点栅格调整界面布局，若分屏内的窗口宽度 < 8栅格或4栅格，需把应用TAB从侧边挪移至底部，下图建议如下布局自适应，详细规格请参阅[布局基础-断点系统](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-layout-basics-0000001795579413#section525952492)、[响应式应用架构](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684#section19123151211225)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/672F9BZtRu2-JXcHozIozA/zh-cn_image_0000002623350033.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=17AD439FA56AA3CC8B75A4B206A31F4B7A97342D34DA6B74576D74222B7816E0)

侧边栏布局建议TAB图标和名称左右布局，同时可以聚合应用名、搜索框等应用需要放置的功能组件入口，但需要注意部分屏幕左下角可能会被方向盘遮挡，该区域需谨慎放置重要功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/OqrY8Y3rQdGckbxiyaRkUA/zh-cn_image_0000002592750606.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=47518D0EB2DCAE9150CDE6A73DAD0375C6C9555958F22E3AC9F164E26A187058)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/qXLgT1ZpSlSmgd3xcQWWpw/zh-cn_image_0000002623190155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B3C51DA877522B291D5ACC4F8C338D7F5B1D16579EA74A3E13235DA6C80C73A)

推荐（侧边栏布局）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/i6Fa4dcKRVi650Nh9OjPJw/zh-cn_image_0000002592910518.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=F66C6EEC2C0BDF2C468E9BB609F0575EF0264B9A51127A4EB9E90FA4E85E7686)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/-0zdUGqeQnq1FpZoBZvLig/zh-cn_image_0000002623350035.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=E08D25BFFE0AE7EFB11539A2628C7B31FC3A8D2C09CA9E615CD6FED2FE7FF373)

不推荐（应用直接采用手机布局横向拉宽，极大影响TAB页签操作易用性）

#### 内容区

内容区主要承载应用生态的各类图文视频等内容，分为效率型和沉浸型，如下提供几种建议布局，具体以生态APP自身应用布局为准。效率型内容区建议采用宫格/列表组合搭配布局，显示效率更高，支持横纵滑动与自适应；也可以继续增加分栏，提高操作效率。下图仅为示意，具体以APP实际功能布局为准。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/rCsf20mlRXGj8-oet77abA/zh-cn_image_0000002592750608.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=26A3A26AE797E050D7E5BE1E85E05F551E3966B58F391417694AA9F8DA00E0CB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/fW-ZAOkVRxSDk3mPHnupqg/zh-cn_image_0000002623190157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF3DD12A616C9C12911F652E38409326FA4E6F542661FCE4DF2F294C62772BB5)

推荐（宫格/列表布局）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/3kuvqjqWTbuui1ItdN8Okg/zh-cn_image_0000002592910520.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADDF0318D183D45687DE4DF59EBAEA5C49A494DC90CD331F8B57A58E245E1D0B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/JYD8vVnpSsCm175R_Fi1Mg/zh-cn_image_0000002623350037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=812ADCFD1EDCE3B813DBB9B1CF13A3F495A7F25D32921B0ACEA7C872A07C70ED)

推荐（双分栏）

沉浸型内容区可采用多种沉浸方式布局，增强整体视觉美感，下图仅为示意，具体以APP实际功能布局为准。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/qoIkjgyPS064OcuguZTFFA/zh-cn_image_0000002592750610.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB76C7B7A5BF1DDF8169DC96F8C0185DAC7C648BF6CEEF21FE73B8A464A04262)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/LbM2ThzvTfO5q3TMlXqHTg/zh-cn_image_0000002623190159.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=70E3F00A187E840D744BBFC2E530DACCF4BF7C5C045D0A0EDB6059281222ADAF)

推荐（沉浸布局）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/D2O1IpgrQ-qLFEMrskyfFA/zh-cn_image_0000002592910522.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=B67E80CD69F115BE35D03C67AC24A821597AE525437F41A453528BD22CAB9AED)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/hufR5z7LQySQrRZnudITug/zh-cn_image_0000002623350039.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=D580F27FD665685C4354B3AEF5B5779C5784CF867CFF0DA1CAB5C2B328F9A8EB)

不推荐（若采用列表形态，需做好分栏分列处理，不建议一列直接拉宽适配宽度）
