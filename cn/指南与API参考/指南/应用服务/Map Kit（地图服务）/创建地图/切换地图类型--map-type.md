---
title: "切换地图类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-type
fileName: map-type
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 创建地图"
updated: "2026-11-30 07:07:36"
---
# 切换地图类型

#### 场景介绍

从6.0.0(20)开始，支持卫星图和混合地图功能。

Map Kit支持以下地图类型：

- STANDARD：标准地图，展示道路、建筑物以及河流等重要的自然特征。
- NONE：空地图，没有加载任何数据的地图。
- TERRAIN：地形图，在保留了行政区划边界、POI、楼块等地图要素的基础上，呈现完整清晰描绘地形走势的标准地图。
- SATELLITE：卫星图，显示卫星照片的地图，只支持中国。适用于需要高精度地理信息的场景。
- HYBRID：混合地图，在显示卫星照片的同时也显示路网信息。适用于需要结合卫星图像与路网信息的导航应用等，以增强实用性与指导性。

**图1** 标准地图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/5bq3QYE9Ro6ixIk-k56iuQ/zh-cn_image_0000002826512757.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8BF64767793F4EE616E8C88245392125169267EF36BBF7AA93B34018A66E9AC)

**图2** 空地图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/r07iEE3IT4OeJdFxkWYBPQ/zh-cn_image_0000002798152762.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE07F78F6B4B8BA6873933C48FD77532D18BF0A74613AE32BDCC3CE1C87949D5)

**图3** 地形图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/mnItmj0WQGiQhJv6xXTZFg/zh-cn_image_0000002797992834.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3080F035963A9FC44F3B06BC914036D35B83C04159884A608891B47A70D528C)

**图4** 卫星图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/T--gKg0dTRejUIUOiu7mIw/zh-cn_image_0000002826632701.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=89888CDFED83674F1648F593ED66B2C5756DF2AC6269A5C9C5E7A7F4CE9F0CAE)

**图5** 混合地图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/YFm4UMNoROuEsDc1kC0DvA/zh-cn_image_0000002826512759.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA053BC73785B7EA0E5E47C8E4CC6F960B9142D48F8E6331CFF22E0B63DAF431)

#### 接口说明

Map Kit提供2种方式设置地图类型：

方式一：在初始化的时候，通过设置[MapOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mapoptions)中的mapType属性来控制展示不同地图类型。

| 属性名 | 描述 |
| --- | --- |
| mapCommon.MapOptions.mapType | 地图初始化参数中的MapType地图类型。 |

方式二：地图创建后，可通过[setMapType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype)方法动态设置地图类型。

| 接口名 | 描述 |
| --- | --- |
| [setMapType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype)(mapType: [mapCommon.MapType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#maptype)): void | 设置地图类型。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { mapCommon } from '@kit.MapKit';
  ```
2. 设置地图类型。
  方式一：
  在地图初始化的时候，在mapOptions参数中新增mapType属性：[mapCommon.MapType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#maptype).STANDARD（标准地图）。
  ```
  this.mapOptions = {
    position: {
      target: {
        latitude: 31.984410259206815,
        longitude: 118.76625379397866
      },
      zoom: 15
    },
    mapType: mapCommon.MapType.STANDARD
  };
  ```
  显示效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/5Yo0z2DcRNOmAMimpO7r8Q/zh-cn_image_0000002798152764.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=58B0EEDBA91B8E0CC4EBDB1AEA92F2F8D3AD59AB1F1B9E8E889206F754F9CC45)
  方式二：地图创建后，调用[setMapType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setmaptype)方法设置地图类型为地形图。设置为地形图时，为了获得最佳显示效果，推荐将地图缩放层级保持在5至14之间。
  ```
  this.mapController.setMapType(mapCommon.MapType.TERRAIN);
  ```
  显示效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/dLCBhD_tSii8JFa7Qxli9w/zh-cn_image_0000002797992836.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5AD4D516EC606FC03C20D34F167A578C4235C050388F5673957904C6B8C1359)
