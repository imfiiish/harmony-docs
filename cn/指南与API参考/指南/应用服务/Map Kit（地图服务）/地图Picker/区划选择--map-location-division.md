---
title: "区划选择"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-location-division
fileName: map-location-division
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Map Kit（地图服务） > 地图Picker"
updated: "2026-11-30 07:08:12"
---
# 区划选择

#### 场景介绍

从6.1.1(24)开始，支持区划选择控件最大显示层级。

本章节将介绍如何集成区划选择控件。该控件不支持在Wearable设备中调用。

区划选择控件可加载全球或指定国家的区划信息，支持以树状结构化选择，支持功能：

- 支持查看选中区划的下级区划。
- 支持推荐热门区划。
- 支持子窗拉起区划控件，适合宽屏设备使用。

**图1** 选择国家

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Dva-g27jSSWtgbKKXaWoAQ/zh-cn_image_0000002826632745.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=74D6B5A97DAD387F8493A96BF37CB78D051A3B5CBE1BF15C25C64919F8046216)

**图2** 选择省市

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/JQR_dKTORtq-PDNfJMutkw/zh-cn_image_0000002826512803.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=88C5192EDDC0EB46F0BAD4417D8B5AC6FA410CA4BEF2B93BDD7A6433A5B1E8C8)

**图3** 搜索地区

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/B9SDLVL5QbuZrKyg1HHXgw/zh-cn_image_0000002798152808.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=56840733654E107186CCF6C5BBAB884EFBD6D70ED034702131CEBA57316BE17D)

**图4** 子窗拉起区划控件

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/LhfQ9u7wT3uQVgHWMGZJ4Q/zh-cn_image_0000002797992880.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B13B9A477F3F05A999A42CAE680857D72B5A24C8BF179A6CDD3D17554F5E98C)

#### 约束与限制

使用该功能需满足以下条件：

- 区划选择功能支持Phone、Tablet、PC/2in1设备；从API版本26.0.1开始，新增支持Car设备。

#### 接口说明

区划选择控件功能主要由[sceneMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)命名空间下的[selectDistrict](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#selectdistrict)方法提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap)。

| 接口名 | 描述 |
| --- | --- |
| [DistrictSelectOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#districtselectoptions) | 区划选择页面初始选项。 |
| [selectDistrict](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#selectdistrict)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-context), options: [DistrictSelectOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#districtselectoptions)): Promise<[DistrictSelectResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#districtselectresult)> | 调出区划选择页面。 |
| [DistrictSelectResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#districtselectresult) | 区划选择结果。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { sceneMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 创建区划选择请求参数，调用[selectDistrict](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-scenemap#selectdistrict)方法拉起区划选择页。
  ```
  let districtSelectOptions: sceneMap.DistrictSelectOptions = {
    countryCode: "CN",
    // 使用子窗拉起方式
    subWindowEnabled: true,
    // 区划选择控件的最大显示层级
    maxAdminLevel: 3
  };
  // 拉起区划选择页
  sceneMap.selectDistrict(this.getUIContext().getHostContext(), districtSelectOptions).then((data) => {
    console.info("SelectDistrict", "Succeeded in selecting district.");
  }).catch((err: BusinessError) => {
    console.error("SelectDistrict", `Failed to select district, code: ${err.code}, message: ${err.message}`);
  });
  ```
