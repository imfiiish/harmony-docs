---
title: "CollaborationDevicePicker (流转控件)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker
fileName: servicecollaboration-collaborationdevicepicker
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Service Collaboration Kit（协同服务） > ArkTS组件"
updated: "2026-11-30 07:25:16"
---
# CollaborationDevicePicker (流转控件)

该模块提供流转入口组件，点击流转入口组件后，会拉起设备选择面板。

与devicePicker.[createDevicePickerController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-devicepicker#createdevicepickercontroller)配合使用，通过创建的controller可以与设备选择面板进行交互。

**起始版本：** 4.0.0(10)

#### 导入模块

```
import { CollaborationDevicePicker } from '@kit.ServiceCollaborationKit';
```

#### CollaborationDevicePicker

流转控件对象，用于创建控件对象实例。

**模型约束：** 此模块的接口仅可在Stage模型下使用。

**装饰器类型：** @Component

**系统能力：** SystemCapability.Collaboration.DevicePicker

**起始版本：** 4.0.0(10)

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| controller | devicePicker.[DevicePickerController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-devicepicker#devicepickercontroller) | 否 | 否 | 设备选择控制器，通过该控制器与设备选择界面进行交互。 |
| attribute | devicePicker.[DevicePickerAttribute](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-devicepicker#devicepickerattribute) | 否 | 否 | 设备选择属性，指定设备选择界面的应用描述信息，如果不指定，默认使用调用者所属ability配置文件中的信息。 |

#### build

build(): void

struct的默认构造函数，开发者无法直接调用此方法。

**模型约束：** 此模块的接口仅可在Stage模型下使用。

**系统能力：** SystemCapability.Collaboration.DevicePicker

**起始版本：** 4.0.0(10)

**示例：**

```
import { devicePicker, CollaborationDevicePicker } from '@kit.ServiceCollaborationKit';

@Entry
@Component
struct Index {
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();

  build() {
    Column() {
      // 流转控件，应用流转的入口
      CollaborationDevicePicker({
        controller: this.controller, attribute: {
          abilityName: '流转测试',
          abilityDesc: '这是一个流转测试的控件',
          abilityIcon: $r('sys.media.ohos_app_icon'),
          businessDesc: '流转到'
        }
      })
    }.width('100%').alignItems(HorizontalAlign.Center)
  }
}
```

| **图1** 设备选择界面的应用描述信息效果图 | **图2** 点击流转入口组件后，拉起设备选择面板效果图 | **图3** 设备流转成功后效果图 | **图4** 流转失败效果图 |
| --- | --- | --- | --- |
| 设备选择界面最上方为应用描述部分，包括应用图标、应用名称、应用描述信息![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/dycnqzWET9SqPwfrmJkiWg/zh-cn_image_0000002797994540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121252Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E4D0F566723F0C28BEB2239597AC9C9F26EE87A7515938408AFD4EF6D5E27FA) | 页面右上角为流转图标，点击后会从设备底部弹出设备选择面板![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/rViStxPqRa61BNRLIjdhmg/zh-cn_image_0000002826634411.png?HW-CC-KV=V1&HW-CC-Date=20261205T121252Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CAE05AAF8E8C0762DE37D7BCDF2BC83E3B6C3B1A1095FCEC14FE1A58D587928) | 流转图标和设备信息会变蓝色![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/da_ZFmcBSfqO7qp8olzaHQ/zh-cn_image_0000002826514473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121252Z&HW-CC-Expire=31536000000&HW-CC-Sign=C049D66ACB0CD8F920D4F97DD5FC6FAE2470176DF87D8CA18B2C04846F70A5C8) | 流转失败效果图![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/fihMk_ecTz-aSf4DDpjzAA/zh-cn_image_0000002798154474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121252Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1FB496E5CFD0934002819853F5EEBD3AF5A3C935764DB915BB1D1802FCD51FB) |
