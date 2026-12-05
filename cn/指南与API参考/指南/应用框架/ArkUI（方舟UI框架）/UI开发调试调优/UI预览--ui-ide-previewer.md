---
title: "UI预览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-ide-previewer
fileName: ui-ide-previewer
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发调试调优"
updated: "2026-11-30 07:09:59"
---
# UI预览

DevEco Studio为开发者提供了UI预览功能，方便查看UI效果并随时调整页面布局。预览支持页面预览和组件预览。图1中左侧图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/Ib20BerWQnaqkgNNGnbHjA/zh-cn_image_0000002798151700.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=39139EB2D2FB05496D599C33967C0DC41D3C3FB8B53EB45C1820427CEC13FD57)表示页面预览，右侧图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/4Kbebm0gSpuGVxYfKvLQOA/zh-cn_image_0000002797991772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FC6FABCA040ACBD064C9E6C5D58989F724CDDD3975EF2904E7755CA987B841C)表示组件预览。

操作系统和真机设备的差异可能导致预览效果与真机效果不同。预览效果仅作参考，实际效果以真机为准。

**图1** 预览图标

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/YdNcP3gOQxq1dk55kaBWhQ/zh-cn_image_0000002826631641.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C3FE765EDF994C683B2458ADDB784059A389F8147FCD6C0B1DFFDA97EFA1AC9)

#### 页面预览

ArkTS应用/元服务均支持页面预览。页面预览通过在工程的ets文件中，给自定义组件添加[@Entry](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components#entry)装饰器，即可以查看当前UI页面效果。

- 启动方式：选中需要预览的ets页面，点击右侧侧边栏的Previewer按钮，启动页面预览。
- 热加载：在启动页面预览的前提下，添加、删除或修改UI组件后，通过Ctrl+S保存，预览器会同步刷新预览效果，无需重新启动预览。
- 路由能力：支持通过路由能力进行页面切换查看其他页面预览效果。

在页面预览的基础上，提供了极速预览和Inspector双向预览两种特性。下面将详细说明这两种特性。

#### 极速预览

支持在修改组件的属性时，无需使用Ctrl+S进行保存，可以直接观察到修改后的预览效果。极速预览默认开启，若需关闭，点击预览器右上角按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/DUmTfV6BTuiRdwr-EwXl2g/zh-cn_image_0000002826511703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=679AA5F81F49B6BB5EBD60B7927A32F3B1697D31DE3FD0A27668F0E1AE439E08)即可。

部分应用场景不支持极速预览：

- 不显示的组件。
- 新增或删除组件。
- 包含private变量或无类型的controller的组件。
- 使用了@Builder、@Style、@Extend等装饰器的组件。
- 修改使用import导入外部组件/模块的组件。
- 修改状态变量。

效果如图2所示：

**图2** 极速预览演示图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/SxaAELIwTy-xgULBDqJWoQ/zh-cn_image_0000002798151702.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=40A1EFFA551D92FD62F0C13C95E85AFB231F818C61DE16A7176858838CEA31D1)

#### Inspector双向预览

支持ets文件与预览器的双向预览。使用时，点击预览器界面图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/8M2bEahsSfm_kXw9dHJLaQ/zh-cn_image_0000002797991774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=F060A66E05C4EDDF9AF57C9D9D5856702BAF7D8841EA64D556A5645C18C0F7D8)开启双向预览功能。

开启双向预览功能后，支持代码编辑器、UI界面和组件树之间的联动：

1. 选中预览器界面中的组件，组件树上对应的组件将被选中，同时代码编辑器中的布局文件中对应的代码块高亮显示。
2. 选中布局文件中的代码块，预览器界面将高亮显示，组件树上的组件节点将呈现被选中的状态。
3. 选中组件树中的组件，对应的代码块和预览器界面将高亮显示。
4. 在预览界面，通过组件的属性面板修改可修改的属性或样式。预览界面的修改会自动同步到代码编辑器中，并实时刷新预览器界面。代码编辑器中的源码修改也会实时刷新预览器界面，并更新组件树信息及组件属性。

效果如图3所示：

**图3** Inspector双向预览演示图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/S76mpKuQS2eAWtwDEp9dNA/zh-cn_image_0000002826631643.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=3ED335DB2C23B74D9C6A4D3B010343C766C962FBDAC1F0CA7283EBEF8E12BB36)

#### 组件预览

ArkTS应用/元服务支持组件预览功能。组件预览通过在自定义组件前添加[@Preview装饰器](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-component-previewer#preview装饰器)装饰器实现。在单个源文件中，最多可以使用10个@Preview装饰自定义组件。启动方式：

- 当组件被@Entry和@Preview装饰时，点击右侧侧边栏的Previewer按钮，启动页面预览，页面加载成功后，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/GRJGk1HXR6S4R-IcKtP8Hw/zh-cn_image_0000002797991772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B4417FE2FE3E1D5FBA1ED1D229BC7178C73680B9FF98BCF05302B6458289F9E)，切换到组件预览。
- 当组件仅被@Preview装饰时，点击右侧侧边栏的Previewer按钮，则默认为组件预览。

组件预览时，使用@Preview装饰器的默认属性（请参考[PreviewParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-component-previewer#previewparams9)）进行效果显示。可以通过设置@Preview的参数，指定预览设备的相关属性，包括设备类型、屏幕形状等。

@Preview的使用参考如下示例：

```
@Entry
@Preview
@Component
struct ComponentPreviewOne {
  build() {
    Column() {
      Text('this is component previewer One')
        .height(80)
        .fontSize(30)
      // $r('app.media.startIcon')需要替换为开发者所需的图像资源文件
      Image($r('app.media.startIcon'))
        .height(300)
        .width(300)
    }
  }
}

@Preview
@Component
struct ComponentPreviewTwo {
  build() {
    Column() {
      Text('this is component previewer Two')
        .height(80)
        .fontSize(30)
        .fontColor(Color.Pink)
      // $r('app.media.startIcon')需要替换为开发者所需的图像资源文件
      Image($r('app.media.startIcon'))
        .height(300)
        .width(300)
    }
  }
}
```

效果如图4所示：

**图4** 组件预览效果图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/e86G73K7RNKFUlZZk5-ewg/zh-cn_image_0000002826511705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=339EB4EE908B185793D05AF87F95BB6093D90437609C3A07FB3671D7816A8902)

#### 动态修改分辨率

同一个应用/元服务可以运行在多个设备上，因不同设备的屏幕分辨率、形状、大小等不同，开发者需要在不同的设备上查看应用/元服务的UI布局和交互效果。预览支持动态修改分辨率，方便开发者随时查看不同设备上的页面显示效果。启动方式：启动页面预览后，点击右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/RmdqMT_fSLunmmnUsPDktg/zh-cn_image_0000002798151704.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=F075651439C30B856AF203B5DA7CFCDBBBA8DF92749BCA6229A7D683E24B9704)，即可拖动页面选中框动态修改当前设备的屏幕大小。

效果如图5所示：

**图5** 动态修改分辨率效果图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/FuqelCykQ0aYsHS5X7k3CA/zh-cn_image_0000002797991776.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=AADEBBB0F851F9E6B57FDA18110598A56752A7D01AE7AAF6EA81C22F4240DF7B)
