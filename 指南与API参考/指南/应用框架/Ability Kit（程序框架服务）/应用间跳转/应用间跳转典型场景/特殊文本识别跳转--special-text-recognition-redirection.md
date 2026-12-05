---
title: "特殊文本识别跳转"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/special-text-recognition-redirection
fileName: special-text-recognition-redirection
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Ability Kit（程序框架服务） > 应用间跳转 > 应用间跳转典型场景"
updated: "2026-11-30 07:11:07"
---
# 特殊文本识别跳转

#### 概述

特殊文本识别，是指自动检测文本内容中具备特定格式或语义的信息（如链接、日期、电话号码等），并将其赋予交互功能，实现一键跳转或快捷操作。这一能力让用户在阅读、聊天、办公等场景下，无需复制粘贴即可高效完成访问网页、添加日程、拨打电话等任务。

以社交应用场景为例，当用户在聊天过程中收到包含特殊文本的消息时，系统会自动识别这些内容并渲染为可点击的链接。用户点击后，即可快速完成如打开网页、跳转应用详情、拨打电话、写邮件等操作，极大提升了用户体验和操作效率。

本文主要是为了帮助开发者了解在社交应用中，如何识别出一段文字中的特殊文本，并将其标记为链接的格式，赋予其交互能力。常见的特殊文本类型包括：

- HTTP/HTTPS链接：点击后直接在系统浏览器中打开网址。
- App Linking链接：点击后，如目标应用已安装则直达详情页；未安装可跳转Web页面或应用市场。
- 日期：点击后，可发起新建日程操作。
- 电话号码：点击后，可选择拨打、发短信或保存联系人。
- 地址：点击后，可拉起已安装的地图应用导航。
- 邮箱：点击后，拉起邮件应用编写邮件。

用户点击这些特殊文本后，系统自动弹出操作面板，根据具体类别执行对应动作。

#### 典型场景

以社交应用中好友之间相互发送聊天信息为例，这些信息中可能会包含标准HTTP/HTTPS链接、App Linking链接、日期、电话号码、地址、邮箱等。这些特殊的文本，通常会被识别为可点击的链接格式。

用户点击这些经过系统底层处理过的文本后，会拉起相应的操作菜单，点击操作菜单中的可选项后，则会进行相应的跳转处理。各种链接点击后效果如下图所示。

| 类型 | 标准HTTP/HTTPS链接 | App Linking链接 | 日期 |
| --- | --- | --- | --- |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/mkPcf0eqS1W_zXMm-Krj0Q/zh-cn_image_0000002798150758.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAA8F595F73B7D4026874D45A2825BF4DB3C8A0727216DCAFB3FE743A9F38E20) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/A_OqrtqfTHCdFXGS3c1u9A/zh-cn_image_0000002797990828.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=E25A511CB05C9EF3C69187179C53EFC640B7F4BF61F254E80CE5585835575827) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/PR27tjRaTKK2foivffaaTA/zh-cn_image_0000002826630699.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=61A6FACA4C387399D42AE40133CC9E10D6FE5B296738A0D2D81738B842436017) |
| 类型 | 电话号码 | 地址 | 邮箱 |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/DsIPWSArTIuqWLsMq4jLfA/zh-cn_image_0000002826510757.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D59A145D0B59C356BACD66CB26029468883B3FA1FF04F4B09B6D5A317F0CE92) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/y7iID9L1T-i_VObpEs0xsA/zh-cn_image_0000002798150760.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BD7FAF008469D8D7280E69CD9C96136C97F67FEFDD397E93EDD589CD214853A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Ol-Kptv1SjOdEmGQUwIH6A/zh-cn_image_0000002797990830.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC7353CC4B1EC4712622E1F4CFB5B4BBDE7FABEA2A98F3A32184351A375E4CF0) |

本文中所有电话号码均为示例用途，非真实可用号码。

#### 实现原理

#### 关键技术

Text组件提供了[enableDataDetector](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11)属性，通过将该属性设置为true，即可进行文本特殊实体识别。一段文字中若包含标准HTTP/HTTPS链接、App Linking链接、日期、电话号码、地址、邮箱等，则这些特殊文本会被自动识别为可点击的链接格式。手势点击和鼠标右键点击实体，会根据实体类型弹出对应的实体操作菜单，鼠标左键点击实体会直接响应菜单的第一个选项。

常用的文本与输入组件是否支持设置[enableDataDetector](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11)属性如下表所示。

| 组件 | 是否支持enableDataDetector属性 |
| --- | --- |
| Text | 是 |
| TextArea | 否 |
| TextInput | 否 |
| RichEditor | 是 |
| RichText | 否 |

#### 开发流程

1. 自定义带头像和文本信息的组件。
  封装如TextLink组件，参数包含头像资源（img）和文本内容（text）。
  ```
  @Component
  export default struct TextLink {
    @State enableDataDetector: boolean = true;
    public img: string | PixelMap | Resource = $r('app.media.Public_avatar');
    public text: ResourceStr = '';
  
    // ...
  }
  ```
2. 组件样式设置。
  为头像、文本等元素分配合适UI样式，提升聊天或内容流的展示效果。
  ```
  Row() {
    Image(this.img)
      .width(36)
      .height(36)
    Row() {
      Text(this.text)
        .enableDataDetector(this.enableDataDetector)
    }
    .borderRadius({
      topLeft: 2,
      topRight: 16,
      bottomLeft: 16,
      bottomRight: 16
    })
    .margin({ left: 8 })
    .padding({
      left: 12,
      right: 12,
      top: 12,
      bottom: 12
    })
    .backgroundColor(Color.White)
    .constraintSize({ maxWidth: 300 })
    .width('100%')
  }
  .alignItems(VerticalAlign.Top)
  .margin({
    left: 16,
    right: 16,
    bottom: 12
  })
  .width('100%')
  ```
  实现效果如下图所示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/oE0sBM7YQmWt3nqxyU_k6w/zh-cn_image_0000002826630701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=6233E5DC941177DA917C3E4A9EB2275B46E4B48914FC94793BF8E5767754A783)
3. 启用特殊文本识别。
  在Text组件上启用[enableDataDetector](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11)属性，即可实现对一段文字中的链接、日期、电话号码、地址、邮箱等特殊文本进行自动识别并标记。
  ```
  Text(this.text)
    .enableDataDetector(this.enableDataDetector)
  ```
4. 识别效果验证。
  分别传入包含标准HTTP/HTTPS链接、App Linking链接、日期、电话号码、地址、邮箱等文字内容到TextLink组件中，均以可交互形式显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/7x0chTwfR8SMNUdfbamdvg/zh-cn_image_0000002826510759.png?HW-CC-KV=V1&HW-CC-Date=20261205T121138Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3AC3257BD77A506B7C9DB0A13CCF6CD1693B19054D2CE525E4EB2C17149F800)

#### 示例代码

- 基于enableDataDetector属性实现特殊文本识别的能力
