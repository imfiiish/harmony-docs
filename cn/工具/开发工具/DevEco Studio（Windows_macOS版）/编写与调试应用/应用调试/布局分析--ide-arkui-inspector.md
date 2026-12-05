---
title: "布局分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector
fileName: ide-arkui-inspector
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:24"
---
# 布局分析

开发者可以使用ArkUI Inspector，在DevEco Studio上查看应用在真机上的UI显示效果，并通过查看多次操作后的界面状态，快速分析定位UI界面存在的问题。

ArkUI Inspector支持的功能包括：

- 查看设备上应用的UI显示效果。
- 导出及导入应用UI界面快照，脱离设备查看UI显示效果。
- 在组件树上选择组件，UI界面自动框选对应组件，属性列表显示当前组件的属性信息。
- 在UI界面点击选择组件，组件树对应组件变化为选中状态，属性列表显示当前组件的属性信息。
- UI组件源码跳转，选中UI组件后点击源码跳转按钮即可跳转至源码位置。
- 查看当前页面上所有组件显示区域。
- 在组件树上选择自定义组件，属性列表显示当前组件配置的状态变量信息以及影响组件。
- 查看窗口交互事件，包括触屏、鼠标、按键、滚轮、窗口焦点变化事件。
- 按照组件粒度3D展开应用，方便查看组件之间的嵌套、遮挡关系。

#### 使用场景

针对界面较复杂的应用：

- 通过组件树查看组件的父子关系，检查是否存在冗余组件。
- 针对应用在真机或模拟器上运行出现UI界面显示异常，尤其经过多次界面复杂操作后产生的界面错误以及后台逻辑错误，进行问题分析定位。

#### 使用约束

- 已通过USB或WLAN连接设备。
- 仅支持Stage工程。
- 仅支持全屏应用。
- 不支持应用市场上架的发布签名应用。

#### 操作步骤

1. 在菜单栏点击**View > Tool Windows > ArkUI Inspector**，或者在DevEco Studio下方点击**ArkUI Inspector**，打开ArkUI Inspector。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/zJDBU4-0S7GfQK3tdZxZFg/zh-cn_image_0000002821822491.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=27750A5B18C5275837616EAF08791DF76409A2123E5A2A3D73E3CB77EAFDAE63)
2. 点击RUN![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/8N4UZx5eRpaGDBKX2J0NKg/zh-cn_image_0000002821822525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DF98977AD69736EDA7290045D7ECC90A7FB8AA5EA899DC01D083F54800FAFCD)或者DEBUG![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/yXeJLo5tQ3K0LsBuW49fSg/zh-cn_image_0000002793022600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3689663FF4D243F54C00CFE2E264C11747E00AB4D2D2DC4444FE67DAFDC17C93)按钮，将应用推送安装到设备上，在设备的应用列表中选择当前显示在前台的UI进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/SZJjfaGDTUiuyNu6E4k3Ew/zh-cn_image_0000002821822477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=23052D794364F9C82E3289FD144C169C9C3103B082703A099F430D23D87B8366)
3. ArkUI Inspector左侧为当前的组件树结构，中间栏显示当前设备的UI界面，右侧在选中组件的情况下为当前组件的属性信息。可以在左侧组件树上或在中间UI界面点击选择组件。当设备上UI发生变化时，可点击中间栏右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/ccj3gJbLR9eWWAiWyPJ9iw/zh-cn_image_0000002792862626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A22AF4509403FEA26F4F72C7DCE7BA5C0FDBBA9C9CB1F3A9D23A867D9A2CA7AB)按钮同步设备上的UI效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/vn75fMpXTqCKlupXdcQMxQ/zh-cn_image_0000002821742501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C69CEA67A98C148AB0C6765EAF3A47A2C9322C85DDC6BC930673D1466529CF04)
4. 在设备框，点击设备列表的最后一项**Stop inspector**，可断开与设备的连接。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/A9oXgx71Q1-hq_YWHsU08Q/zh-cn_image_0000002821742513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF120EB843B8BCFB079CF91389EFE1EC0E453241A889DA9153C6FDAC0FFFB088)

#### 显示组件信息

- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/OVI5yX28R_uVF927Kl1UhA/zh-cn_image_0000002793022562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B829853CCC009DFF5DBA879050F29E834EC36016CBF5FA78BC567FD110F59556)，勾选Show Tree Statistics，可显示组件树组件信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/kuG40KH0TJ-QKJ8Cc5JsaA/zh-cn_image_0000002821822521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDE1152CC1CBD5BBEFBBE59807AFDEA7EDD88CB0462931FE4C26CC338C8BA51E)
- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/A7XeCFbxT0uunBF_6wjKCw/zh-cn_image_0000002821822517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8411C4F3C49D3F7157E7E7C9D0939A69FCCDF9F9468B31F18F21076C0302FD21)，勾选Show Hidden Components，可显示隐藏的组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/q8lzQ2bETi2XbQIAHuqAgg/zh-cn_image_0000002821822481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6A0CB56516AC29A4361E55EB7CC9C2DE76DCDA0955090011250DB596ECCFC56)
- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/Ryg5TfABTC-jF9zv5ySAFg/zh-cn_image_0000002792862566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B654D715C348E803E98924401F2C06600BF0EE6B816BD93B5AC778F98ADBECEE)，勾选Show Custom Components，可过滤自定义组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/iK8AXERrTWWI8lcjLJSuuQ/zh-cn_image_0000002793022560.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E108139667A0E0ECC0071B8516E7ED9EFF8D7208260588757ADD10864828F373)
- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Q35UJaV8TPGV6XhCHRDC3w/zh-cn_image_0000002821742525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A31786C6FECD31FA1AA96A374DE41C65876F7D577463D5AD5EC90984480E1DF)，勾选Show System Components，可过滤系统组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/suq5XvtgRzSjpcQf6yLlCw/zh-cn_image_0000002821822497.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE8A60DC284D8C6D6513C6F36DB67559CADB05B26FB1C7612753BD5F1BBDEE25)

#### 导入/导出UI界面快照

ArkUI Inspector支持导出及导入应用UI界面快照，脱离设备查看应用UI界面显示效果。

- 在中间栏点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/ssM9IFgTSBWHR0jJIkrjhQ/zh-cn_image_0000002793022534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=498D7683A2D5FAEB1918C91ACC150C0DFAB31394EDED49B9CFEC70EBEA3DFCC6)可以导入本地的应用UI界面快照。导入成功后将在DevEco Studio中打开该快照。
- 在中间栏点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/m2tM-KNsTEKQ0OwG3dLj4g/zh-cn_image_0000002792862630.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F671CA4BCC3D70C4EDD2E3BD1FAFEF5CB3EFA16A6E5BD29D6E4A447ECAC52DBD)可以将应用UI界面快照导出到本地。导出成功后将默认在DevEco Studio中打开该快照。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/C8cPNO_7RHe58sLsSjD7JQ/zh-cn_image_0000002793022594.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB40533282D4AB9C2099DDB9AA31D88C3BD0C708E1D46C918FCBC634746E1753)

#### UI组件源码跳转

1. 单击Run > Edit Configurations，勾选“Enable DebugLine”，点击OK保存后，重新运行工程，表示开启源码跳转功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/2Hvh2qrgTvaf-6E4a5i_mg/zh-cn_image_0000002821822531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=328A404FF2F606E677EEF0A75747333C803C5B8F68839A9CEBBF83F489A094C2)
2. 在ArkUI Inspector中，选中要进行源码跳转的UI组件，点击右侧的源码跳转，即可跳转到UI组件源码位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/FXwSXvfhRsCCJazS6qdKjQ/zh-cn_image_0000002792862606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC731BF810007CB475330AF416450BBEC520FAA40E675B80645749CCBE3FA51)

#### 显示布局边框

在UI显示设置上，勾选“**Show Component Border**”，可显示当前页面所有组件的布局信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/_M5RZ92yQ02S6h1VV4W1DA/zh-cn_image_0000002821742507.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FA4D26B0A526C924FFA1275110EBC9F0984A9CC4D918CFA2C2D3866894F2B33)

#### 查看UI组件的状态变量

点击自定义组件，可以查看自定义组件的状态变量，以及状态变量影响的下一层组件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/RT7LA_wOTbK6mA2N3nQVgQ/zh-cn_image_0000002792862590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB65915CCEB8000499033E78AE7389FBE5DD04E61E8EE53B1AB2709D3BD5AA22)

#### 查看窗口交互事件

从DevEco Studio 6.1.0 Beta1版本开始，支持查看[窗口交互事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-interaction-capability-overview)，包括触屏、鼠标、按键、滚轮、窗口焦点变化事件，帮助开发者定位窗口发生失焦、获焦、重绘等问题。

选择**WindowEvents**页签，点击Start按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/uP_0ooWiSWKgpTsOY4Y0KA/zh-cn_image_0000002793022550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E7B55AE1E82E70CD623F97300F5F60D50D74DF13F2681E887D6B479B2C7A47B)，开始上报事件消息，包括事件时间戳、窗口ID、事件类型、坐标等，支持按事件类型过滤。点击Stop按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/CbEESEwVQdCIgI46h4nJDQ/zh-cn_image_0000002821742521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4258B701EC7F708A599FCBDAF3C8A88963E0CC5538DBD14DB2DE8EE24C37DAB8)，即可停止上报事件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/sOQ7PXwoSWGVpee5aVsiag/zh-cn_image_0000002821742511.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=65A05F7A09D4457ED8B406D200EC156DDEC5AAEB046D8915939F56C49E4AE7CA)

#### 3D展开应用

ArkUI Inspector支持将应用按照组件粒度进行3D展开，即UI界面能够在Z轴展开，方便查看组件之间的嵌套、遮挡关系。

该功能从DevEco Studio 6.0.0 Beta1版本开始支持，同时设备系统版本需要升级到API 20。

#### 使用场景

- 点击图层可以精准选中和查看被遮挡的组件，可用于定位组件是否被遮挡等问题。
- 3D视图展示的图层均是组件树上参与渲染的组件，可帮助开发者判断组件是否需要进行渲染，例如过长的列表、不可见区域是否需要渲染，帮助开发者优化渲染性能。
- 对于页面复杂、小组件较多的场景，在组件树或者2D视图中难以选中，通过3D视图增加图层之间的距离，能够有效地突出小组件，使其更易于选中。

#### 进入3D视图

点击3D View按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/2IVe8LujTb-6AwpSKtbzOw/zh-cn_image_0000002792862612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A5F50532C9DCAEDE4D7217FE10770EB0997AD04C2826F7C306F2CE75215899F)，进入3D视图。首次进入3D视图会加载3D数据，请等待数据加载完成。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/ifmoHF2eTG-jKwWe1XMyiA/zh-cn_image_0000002793022546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D51BEB8A6EBD8117003C73B156BCA594AEF83A38FE8C998FD2F4B737642FA2)

#### 基础操作

- 旋转视图：按住鼠标左键移动。
- 平移视图：按住鼠标右键移动。
- 放大/缩小视图：滚动鼠标滚轮。

#### 隐藏前方图层

选中图层后，图层会显示蓝色边框，点击Hide Views in Front按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/xx0yV5YEQqmUb_6th8bIRw/zh-cn_image_0000002793022538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=885D304A7FAF199F9F4910117B74A7663E9C4490D9C86538509A608BCCDA04A2)，能够隐藏当前选中图层前方（朝向用户）的所有图层，避免不必要图层的干扰。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/mt-yMAj-TiOYbOkdzcyi4w/zh-cn_image_0000002792862598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED8A4E15EA9DC161A02C66190C1769F2265024CE1D5377F92355EEA4C4748258)

#### 隐藏后方图层

和隐藏前方图层类似，选中图层后，点击Hide Views Behind按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/T28CjX7KRpWZ9PAUn1rvLg/zh-cn_image_0000002792862614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7491152469A0B9307B0F4FD99E54DFB6B7F8C26A6FC9D4162C7041CDA1B8E1B8)，能够隐藏当前选中图层后方的所有图层。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Ys_0m7fyRJaryQydSCk2Ew/zh-cn_image_0000002821822499.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E403600DB561125593FBF472305E7F447238BA66FD6A0E43CADC5D701E08715)

#### 恢复隐藏图层

点击Restore Hidden Views按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/AgyL4Qr8T76hHXl2byL5mA/zh-cn_image_0000002821742543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B4775E9573634A4FFC343A0F3E26401176D8DF5548BC191A9AD8277524CECC8)，能够恢复所有隐藏的前方图层和后方图层。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/KsYvbU7pRmGltEzh2gyGrg/zh-cn_image_0000002821822485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F638BB03949375DB8B016A16219E0818A8DD6F299C10B1FDF3F9E64B647C3886)

#### 切换图层排列顺序

图层有两种排列顺序，id顺序和层级顺序。

- id顺序：默认顺序，即渲染的顺序，也是组件真实显示的顺序，图层的遮挡关系和实际应用一致，每个图层显示在一个Z轴平面上，但如果图层数量较多，会导致Z轴过长，操作不方便。
- 层级顺序：组件树上同一层级的组件，在3D视图中会显示在相同Z轴平面上，能够有效减少3D视图下Z轴长度。

切换方式：点击Switch to Layer Order/Switch to Id Order按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/2uAlVHe1TXGCsJ8mL2lTwA/zh-cn_image_0000002821742539.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD70600FF36A90122B40A7C396EC86E08B847DCDB1D3D835B8B5C6717AD7DB4D)，可以将图层的排列顺序分别切换至层级顺序/id顺序。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/xMkLN4i4R8CweRJ6ZJD5UQ/zh-cn_image_0000002792862584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB9A82E618FCCE213E55FF4B531C1FBB9CDBC45B8604755396999603E68F88E6)

#### 调节图层间距

鼠标悬浮在Adjust the Gap of Layers按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/sx3aK0owT-iUn7mnlypPAw/zh-cn_image_0000002793022576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=57A9E293781D3D3C147F0CE1D7217620A5C75D76F30EB8F53F86DC387A693B70)上，出现一个拖动条，拖动后可调节图层间的距离，范围是0~100px。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/0i5msSHLQpS5UN96pCkl2g/zh-cn_image_0000002793022544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3134D0DABBABE73CD333C9EA6083B2B2220AC7420131A1AFDA29C230A52D3103)

#### 显示/隐藏图层边框

DevEco Studio默认给图层加了边框，此边框并非应用自身边框，便于查看透明图层。点击Hide Border按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/tvpaHekeRvC5loY221hp8Q/zh-cn_image_0000002792862628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=505A6829715E07E8CD468BD763D51AE204351645DD465D89BE1E13E661A43686)或Show Border![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/woMWuoZSS22NQglyltbFlA/zh-cn_image_0000002821822509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5371B9C12B0C439A22ADAA57D4CDB5F2AB3D2BC24973EA8C990701F93BF6F2A7)可以隐藏或显示图层边框。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/OvyfxVpjQ_WHp7AkoaR7PQ/zh-cn_image_0000002793022582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC4BA655851B555775C0C9E3709C063F087594A6A491C850741218767870B910)

#### 放大/缩小视图

点击Zoom In按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/c18SWVL0S66rguf2hEWcMg/zh-cn_image_0000002821742531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C73C948C6C52086D588FDFCA7285B70878F87DFFA740DC426EB9B529A9CCAE9)或Zoom Out按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/Vu9tVuACT6ac-mLU32tQyQ/zh-cn_image_0000002821822501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A262B6CCF0514F61B8D93F61EB4672022544EBD0B66AAB0F9B659408610997D)，能够放大或缩小3D视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/GeAOUHwwSkSenSQYKUWntQ/zh-cn_image_0000002821742537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AECA7628E3163DD480F043AFA4F04F2C19F1287418A92FCCF9D442288C2AFF8B)

#### 自适应窗口

点击Zoom to Fit Screen按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/lrLUDpLqRFiA7DM65PhtEA/zh-cn_image_0000002821742493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F73A1E0C68D2019967BE5614A86D3378E96198E49331F0F2491AB1C3BC274D0)，能够自动根据窗口大小，调整3D图层的缩放比例，并使3D视图回到区域中间。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/PYELA_fcQbSnL5zNAQlL_w/zh-cn_image_0000002792862618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E83B96F2F0B80D3A14D18168E14979CE5A8FA60693C98D2340396E0BDD30C563)

#### 切换正面/侧面视图

DevEco Studio默认展示侧面视图，经过复杂的旋转后，可点击Switch to Front View按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/0G3NJ6vkRzu5_MBndgH_vg/zh-cn_image_0000002792862622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A79993B01AE5E22C9E90CB7E431E7ED9BA12B9A2F291954641746FFBD9EA1D19)或Switch to Side View按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/nELOrIR-Tf-pHTJzPXkPpA/zh-cn_image_0000002793022598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A139CAD32D0DDEB76AF56F869141F274500AC9F574D23E1A3AEFE69A084F6DCB)，将3D视图自动调整到预设的正面或侧面视角。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/cEdtHJ2rTNqVYyJ401pXcQ/zh-cn_image_0000002821822483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDB293AC9FEF955C862718083C8EBA6352E9C0079CB3CE49BF42C8D7E6897B54)

#### 返回2D视图

点击2D View按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Ek2Vgl0fTXuPM6r-Z9iJDw/zh-cn_image_0000002793022556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=05BE53D1D21757DDD1BD7495FC5BCBB0660676B2361FF19DBB71EDBAC1055B22)，可切换至2D视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/TrFKBbJQQN2Cm_Ha6J9WMg/zh-cn_image_0000002821742527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=72C021744E1E3E65646F20AA90CFE3FA202DD0E58C95CAEF22DE8282A5A3B36F)
