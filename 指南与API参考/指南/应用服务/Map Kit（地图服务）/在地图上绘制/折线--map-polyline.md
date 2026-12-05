---
title: "折线"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-polyline
fileName: map-polyline
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 在地图上绘制"
updated: "2026-11-30 07:07:38"
---
# 折线

#### 场景介绍

本章节将向您介绍如何在地图上绘制折线、设置折线分段颜色、设置折线可渐变、绘制纹理。

折线主要用于展示步行、驾车、骑行等各类导航路线，同时可记录并呈现用户的运动轨迹及历史行程信息。此外，在区域边界标注、距离测量、管网线路布局以及活动路径可视化等场景中也有广泛应用。

5.0.3(15)开始，支持折线绘制纹理功能；26.0.0开始，支持折线添加文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/KTLy1iIKQSG2fvAVgm6pKQ/zh-cn_image_0000002826632725.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AE5B96EF9974D79C5D9FF8248B9008395F215C058F60FCF90A2862DE157A024)

#### 接口说明

添加折线功能主要由[MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)、[addPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline)和[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)。

| 接口名 | 描述 |
| --- | --- |
| [MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions) | 折线参数。 |
| [addPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline)(options: [mapCommon.MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)): Promise<[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)> | 在地图上添加一条折线。 |
| [MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline) | 折线，支持更新和查询相关属性。 |

#### 开发步骤

#### 添加折线

1. 导入相关模块。
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. 添加折线，在callback方法中创建初始化参数并新建[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)。
  ```
  @Entry
  @Component
  struct MapPolylineDemo {
    // ...
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapPolyline?: map.MapPolyline;
  
    aboutToAppear(): void {
      // 地图初始化参数
      this.mapOptions = {
        position: {
          target: {
            latitude: 31.98,
            longitude: 118.78
          },
          zoom: 14
        }
      };
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
  
          // polyline初始化参数
          let polylineOption: mapCommon.MapPolylineOptions = {
            points: [
              { longitude: 118.78, latitude: 31.975 },
              { longitude: 118.78, latitude: 31.982 },
              { longitude: 118.79, latitude: 31.985 }
            ],
            clickable: true,
            startCap: mapCommon.CapStyle.BUTT,
            endCap: mapCommon.CapStyle.BUTT,
            geodesic: false,
            jointType: mapCommon.JointType.BEVEL,
            visible: true,
            width: 10,
            zIndex: 10,
            gradient: false
          }
          // 创建polyline
          try {
            this.mapPolyline = await this.mapController.addPolyline(polylineOption);
          } catch (e) {
            console.error(`Failed to create the mapPolyline, code is：${e.code}, message is ${e.message}`);
          }
        } else {
          console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
        }
      };
    }
  
    build() {
      // ...
        Stack() {
          Column() {
            MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
          }.width('100%')
        }.height('100%')
  
        // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/Egq0e9gfRy-7e3lDmqp1bA/zh-cn_image_0000002826512783.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=B99F08447A0C4B94F1DAA8EBDC0871C99A26650716F0662BD5074DB34FD7E107)

#### 设置折线分段颜色

方法一：新建折线时在[MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)的colors属性中设置折线分段颜色值。

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  geodesic: false,
  jointType: mapCommon.JointType.BEVEL,
  visible: true,
  width: 10,
  zIndex: 10,
  // 设置颜色
  colors: [0xffffff00, 0xff000000],
  gradient: false
};
```

方法二：调用[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)的[setColors](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline#setcolors)()方法。

```
let colors = [0xffffff00, 0xff000000];
this.mapPolyline.setColors(colors);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/fgCeTHYLR0OSA6zP0jAS_w/zh-cn_image_0000002798152788.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D684C695C577966EFAEA33DFF436E379172D7982DCD0A79098E5C5272593BFD)

#### 设置折线可渐变

方法一：[MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)的gradient属性设置为true。

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  geodesic: false,
  jointType: mapCommon.JointType.BEVEL,
  visible: true,
  width: 10,
  zIndex: 10,
  colors: [0xffffff00, 0xff000000],
  // 设置颜色折线可渐变
  gradient: true
};
```

方法二：调用[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)的[setGradient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline#setgradient)()方法。

```
this.mapPolyline.setGradient(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/u6uw0k8xTKKc3mA3E4mtFA/zh-cn_image_0000002797992860.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=66995C6378CA7559B93F51DBFA1CD2774F46D225BA52FCFBA4A59DDECA3F965E)

#### 绘制纹理

方法一：新建折线时在[MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)的customTexture属性设置折线纹理。

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { latitude: 32.220750, longitude: 118.788765 },
    { latitude: 32.120750, longitude: 118.788765 },
    { latitude: 32.020750, longitude: 118.788765 },
    { latitude: 31.920750, longitude: 118.788765 },
    { latitude: 31.820750, longitude: 118.788765 }
  ],
  clickable: true,
  jointType: mapCommon.JointType.DEFAULT,
  width: 20,
  // 图标需存放在resources/rawfile目录下
  customTexture: 'icon/naviline_arrow.png'
}
```

方法二：调用[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)的[setCustomTexture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline#setcustomtexture)方法。

```
await this.mapPolyline.setCustomTexture('icon/naviline_arrow.png');
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/i9v-wUNeQBqaUlyjBvm2SQ/zh-cn_image_0000002826632727.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=E26474D32E52E457171FF69F0709239ABE605100BA4A68AC5E6DB661297A5821)

#### 折线设置分段纹理

新建折线时利用在[MapPolylineOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolylineoptions)的customTextures和customTextureIndexes属性设置折线分段纹理。

```
import { image } from '@kit.ImageKit';

// ...
// 数组存放图片内容
let customTextures: (ResourceStr | image.PixelMap)[] = [];
// 图标存放在resources/rawfile，'icon/img.png'参数值传入rawfile文件夹下的相对路径
customTextures.push('icon/img.png');
customTextures.push('icon/img_1.png');
let cusIndexNumber: number[] = [];
// customTextureIndexes数组长度必须与points数组长度相同，每个值对应customTextures中的索引，图片从数组第二个元素开始
cusIndexNumber.push(0, 0, 1);
// polyline初始化参数
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  jointType: mapCommon.JointType.BEVEL,
  width: 30,
  // 图标需存放在resources/rawfile目录下
  customTextures: customTextures,
  customTextureIndexes: cusIndexNumber
};
let mapPolyline = await this.mapController.addPolyline(polylineOption);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/dfwudfSRRNulmwbLLK0Byg/zh-cn_image_0000002826512785.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDE9E490BAA55CA7743E9F6D3CE2CA753ACE73FD4994C41D88A99752D570A09E)

#### 折线添加文字

新建折线后可调用[MapPolyline](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline)的[addLineText](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline#addlinetext)方法给折线添加文字，通过[removeLineText](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolyline#removelinetext)方法可删除折线文字。

```
// 添加折线文字
let textLine: mapCommon.LineText = {
  lineNames: ['第一段文字', '第二段文字'],
  lineNameIndexes: [0, 1, 1, 2],
  nameOnRight: false,
  color: 0xFF000000,
  fontSize: 15,
  strokeColor: 0xFFFFFFFF,
  fontStyle: 0
};
this.mapPolyline.addLineText(textLine);
// ...

// 删除折线文字
this.mapPolyline.removeLineText();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/mm-_XDjZTKmx1CicEMQAAw/zh-cn_image_0000002798152790.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BF8CD9FD0DE8ACA625C04594F1F96168E8F32D14F8D8261DB62A3EDC80E1961)
