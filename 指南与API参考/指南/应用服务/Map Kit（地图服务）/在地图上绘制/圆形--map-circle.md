---
title: "圆形"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-circle
fileName: map-circle
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 在地图上绘制"
updated: "2026-11-30 07:08:48"
---
# 圆形

#### 场景介绍

本章节将向您介绍如何在地图上绘制圆形。

圆形通常用于表示特定区域的服务覆盖范围、地理围栏或兴趣点的影响区域。通过设置中心点和半径，可以直观地展示某一地点周边一定距离内的范围。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/Ht1WQQU7RqmvVzYctPme6w/zh-cn_image_0000002826512791.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=87CEBB0CA08FED4CB4099B56F7D9269A2ABF4EB06E9F3F1AB4FA22AB17128B63)

#### 接口说明

添加圆形功能主要由[MapCircleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mapcircleoptions)、[addCircle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addcircle)和[MapCircle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcircle)提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcircle)。

| 接口名 | 描述 |
| --- | --- |
| [MapCircleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mapcircleoptions) | 圆形参数。 |
| [addCircle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addcircle)(options: [mapCommon.MapCircleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mapcircleoptions)): Promise<[MapCircle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcircle)> | 在地图上添加一个圆，指定圆心经纬度和圆的半径，用于表示某个位置的周边范围。 |
| [MapCircle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcircle) | 圆形，支持更新和查询相关属性。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. 添加圆，在callback方法中创建初始化参数并新建Circle。
  ```
  @Entry
  @Component
  struct MapCircleDemo {
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapCircle?: map.MapCircle;
  
    aboutToAppear(): void {
      // 地图初始化参数
      this.mapOptions = {
        position: {
          target: {
            latitude: 39.918,
            longitude: 116.397
          },
          zoom: 14
        }
      };
  
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
          // Circle初始化参数
          let mapCircleOptions: mapCommon.MapCircleOptions = {
            center: {
              latitude: 39.918,
              longitude: 116.397
            },
            radius: 500,
            clickable: true,
            fillColor: 0xFFFFC100,
            strokeColor: 0xFFFF0000,
            strokeWidth: 10,
            visible: true,
            zIndex: 15
          }
          // 创建Circle
          try {
            this.mapCircle = await this.mapController.addCircle(mapCircleOptions);
          } catch (e) {
            console.error(`Failed to create the mapCircle, code is：${e.code}, message is ${e.message}`);
          }
        } else {
          console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
        }
      };
    }
  
    build() {
      Stack() {
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/TSFptvzIRvikxW6p0Cdz1A/zh-cn_image_0000002798152796.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=759362CB6D4C7A9E0D134AA98CA70AC6E1BB73B5664E38EA221C580879215BBB)
