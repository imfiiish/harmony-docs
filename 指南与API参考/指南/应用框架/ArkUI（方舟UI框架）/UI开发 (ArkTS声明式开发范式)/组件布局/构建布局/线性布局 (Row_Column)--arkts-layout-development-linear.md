---
title: "线性布局 (Row/Column)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-linear
fileName: arkts-layout-development-linear
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 组件布局 > 构建布局"
updated: "2026-11-30 07:12:01"
---
# 线性布局 (Row/Column)

#### 概述

线性布局（LinearLayout）是开发中最常用的布局，通过线性容器[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)和[Column](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column)构建。线性布局是其他布局的基础，其子元素在线性方向上（水平方向和垂直方向）依次排列。线性布局的排列方向由所选容器组件决定，Row容器内子元素按照水平方向排列，Column容器内子元素按照垂直方向排列。根据不同的排列方向，开发者可选择使用Row或Column容器创建线性布局。

在复杂界面中使用多组件嵌套时，若布局组件的嵌套层数过深或嵌套的组件数量过多，将会产生额外开销。建议通过移除冗余节点、利用布局边界减少布局计算、合理采用渲染控制语法及布局组件方法来优化性能。最佳实践请参考[布局优化指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-optimization-guidance)。

**图1** Column容器内子元素排列示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/k1kH39sqTPON5izOkGqGjQ/zh-cn_image_0000002826631043.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=46D8AC90785CD3D9DCED1C614C6C249A7404270306375D40E39904420C7A0E33)

**图2** Row容器内子元素排列示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/dXVuQS8gR8Wb-MjUspjxQg/zh-cn_image_0000002826511101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=8784F2EDC812853D41C1DA255553BAD1C2276D2E7B1D4A1F19AA995668EEBA74)

#### 基本概念

- 布局容器：具有布局能力的容器组件，可以承载其他元素作为其子元素，布局容器会对其子元素进行尺寸计算和布局排列。
- 布局子元素：布局容器内部的元素。
- 主轴：线性布局容器在布局方向上的轴线，子元素默认沿主轴排列。Row容器主轴为水平方向，Column容器主轴为垂直方向（图示可参考弹性布局[基本概念](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-flex-layout#基本概念)中的主轴）。
- 交叉轴：垂直于主轴方向的轴线。Row容器交叉轴为垂直方向，Column容器交叉轴为水平方向（图示可参考弹性布局[基本概念](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-flex-layout#基本概念)中的交叉轴）。
- 间距：布局子元素的间距。

#### 布局子元素在排列方向上的间距

在布局容器内，可以通过[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)组件的[space](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row#rowoptions18对象说明)属性或[Column](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column)组件的[space](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column#columnoptions18对象说明)属性设置排列方向上子元素的间距，使各子元素在排列方向上有等间距效果。

#### Column容器内排列方向上的间距

**图3** Column容器内排列方向的间距图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/bK_2cmmdTOCBBNTW0b83IA/zh-cn_image_0000002798151104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BEAD6C6D9987D736AFBC41C3384BF8360A5D3E612FDBA315AE00575B103A8C7)

```
Column({ space: 20 }) {
  Text('space: 20').fontSize(15).fontColor(Color.Gray).width('90%')
  Row().width('90%').height(50).backgroundColor(0xF5DEB3)
  Row().width('90%').height(50).backgroundColor(0xD2B48C)
  Row().width('90%').height(50).backgroundColor(0xF5DEB3)
}.width('100%')
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/QyDcMkKfQySBdZ5CJA4ZlQ/zh-cn_image_0000002797991174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=1989B48D408E7DD4EA2589D892B241C46682C48BAA306E70A9F1B9B6F55B08AF)

#### Row容器内排列方向上的间距

**图4** Row容器内排列方向的间距图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/dvVL-5ZCSlqhq3AXLOcpmA/zh-cn_image_0000002826631045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=475BD815EC64DC5A219189ABC6197DB08D19C1FD9194597034490C68C6E8AD6F)

```
Row({ space: 35 }) {
  Text('space: 35').fontSize(15).fontColor(Color.Gray)
  Row().width('10%').height(150).backgroundColor(0xF5DEB3)
  Row().width('10%').height(150).backgroundColor(0xD2B48C)
  Row().width('10%').height(150).backgroundColor(0xF5DEB3)
}.width('90%')
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/IIR1aRx_Tv6rIuJlbIJ_2g/zh-cn_image_0000002826511103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DD101D77BD2C49532C5E4D77F55B6615881495A2BECAD9C919457C44B77D63C)

#### 布局子元素在主轴上的排列方式

在布局容器内，可以通过[justifyContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column#justifycontent8)属性设置子元素在容器主轴上的排列方式。可以从主轴起始位置开始排布，也可以从主轴结束位置开始排布，或者均匀分割主轴的空间。

#### Column容器内子元素在垂直方向上的排列

**图5** Column容器内子元素在垂直方向上的排列图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/XuSIgOBIS0SKEqO5LmN4Ww/zh-cn_image_0000002798151106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B985C469CED00597EC04392FF31ECBB439964FF1142D130DA4E0FE7D0633C94)

- justifyContent(FlexAlign.Start，默认值)：元素在垂直方向首端对齐，第一个元素与行首对齐，同时后续的元素与前一个对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Start)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/ggkwiYfUTXqtaDQnACl-OQ/zh-cn_image_0000002797991176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D6D1C62BC3E12C042F1A58F475961B10A0A181C8421047D5B3EDB22CF1BAE70)
- justifyContent(FlexAlign.Center)：元素在垂直方向中心对齐，第一个元素与行首的距离与最后一个元素与行尾距离相同。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Center)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/qDvJ21HCQnC5eFKrkkKfKw/zh-cn_image_0000002826631047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=A111102EDA16BBF5DF73F8394060BA5F4C66C3639A43841F064F9470FB8B1433)
- justifyContent(FlexAlign.End)：元素在垂直方向尾部对齐，最后一个元素与行尾对齐，其他元素与后一个对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.End)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/RmxLegR6TcWmS4TDw22crA/zh-cn_image_0000002826511105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=967C70867E5D216995D3A7D2F0868E2263E1FED88CC8A4CBE4B0E69FE79D7F71)
- justifyContent(FlexAlign.SpaceBetween)：垂直方向均匀分配元素，相邻元素之间距离相同。第一个元素与行首对齐，最后一个元素与行尾对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceBetween)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/n7xe3t4eT4qa3_ojU8v25g/zh-cn_image_0000002798151108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F210337418999AC88842BEB56A63BA9A931527F5DDA99F86D743AB9B2A41064)
- justifyContent(FlexAlign.SpaceAround)：垂直方向均匀分配元素，相邻元素之间距离相同。第一个元素到行首的距离和最后一个元素到行尾的距离是相邻元素之间距离的一半。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceAround)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Ak6sbrIoRP-oHeTF_0Nmrw/zh-cn_image_0000002797991178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=1449EEEA57FC79050BAE229D465E78E876D777FFA490415170F68F27A472C07A)
- justifyContent(FlexAlign.SpaceEvenly)：垂直方向均匀分配元素，相邻元素之间的距离、第一个元素与行首的间距、最后一个元素到行尾的间距都完全一样。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceEvenly)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Gu_IN68VRM6dkyH3EzygZA/zh-cn_image_0000002826631049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8794681A8CD8334B4A04CD883CD9E521955A79932D254B8393067A30D6AA290)

#### Row容器内子元素在水平方向上的排列

**图6** Row容器内子元素在水平方向上的排列图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/S_QR57lkQgCxun2-9hSOdA/zh-cn_image_0000002826511107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=424D44690B2EE47EA49BB7183CA6B3DAFD1D31774EADCAAAC1ADC7EF725680E4)

- justifyContent(FlexAlign.Start，默认值)：元素在水平方向首端对齐，第一个元素与行首对齐，同时后续的元素与前一个对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Start)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/80ywzlhNT9y5v0DFBKUAcA/zh-cn_image_0000002798151110.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=44D732146CF5803A54901D9579238224B4072D00FF2FDF522E485B1A60A6F0C7)
- justifyContent(FlexAlign.Center)：元素在水平方向中心对齐，第一个元素与行首的距离与最后一个元素与行尾距离相同。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Center)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/n56ZHYN6Q_-8YEDjJv4Kyg/zh-cn_image_0000002797991180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=D915E10F78CBBF5C2F5F925BED86BEC791FE3B08878A295165744DE6CF0B8E64)
- justifyContent(FlexAlign.End)：元素在水平方向尾部对齐，最后一个元素与行尾对齐，其他元素与后一个对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.End)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/YrXQ-IqQRwWd9_iTO1LRqw/zh-cn_image_0000002826631051.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=DABF3CB0E44B75544599E51585D07AD09A1A79C45727CC3460113E6844C34112)
- justifyContent(FlexAlign.SpaceBetween)：水平方向均匀分配元素，相邻元素之间距离相同。第一个元素与行首对齐，最后一个元素与行尾对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceBetween)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/EzeYRbFYSUSPES_IV9u8eg/zh-cn_image_0000002826511109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=727E6A3B27E076764324B510D7404279E69DB77E355B76BC6FCC8195E4D903F0)
- justifyContent(FlexAlign.SpaceAround)：水平方向均匀分配元素，相邻元素之间距离相同。第一个元素到行首的距离和最后一个元素到行尾的距离是相邻元素之间距离的一半。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceAround)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/lBZLKRLBQ5WlX1_66EqpMQ/zh-cn_image_0000002798151112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5BE0AF5067248629CC954B7EB3C976A06593A16FD072ACA7420142F43CD7D21)
- justifyContent(FlexAlign.SpaceEvenly)：水平方向均匀分配元素，相邻元素之间的距离、第一个元素与行首的间距、最后一个元素到行尾的间距都完全一样。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceEvenly)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/dUMKNQkyRV2SR17tEbXYTg/zh-cn_image_0000002797991182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4526DAB1C4D2A98497AD24ADDC57B8C4F61F9C2D9BF2CE2CE256CB44C56653F)

#### 布局子元素在交叉轴上的对齐方式

在布局容器内，可以通过[alignItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column#alignitems)属性设置子元素在交叉轴（排列方向的垂直方向）上的对齐方式，且在各类尺寸屏幕中表现一致。其中，交叉轴为垂直方向时，取值为[VerticalAlign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#verticalalign)类型，水平方向取值为[HorizontalAlign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#horizontalalign)类型。

[alignSelf](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-flex-layout#alignself)属性用于控制单个子元素在容器交叉轴上的对齐方式，其优先级高于alignItems属性，如果设置了alignSelf属性，则在单个子元素上会覆盖alignItems属性。

#### Column容器内子元素在水平方向上的排列

**图7** Column容器内子元素在水平方向上的排列图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/aRF1xlaUSkmxLaYnxOQciA/zh-cn_image_0000002826631053.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B8470B78CE2B85E97B0EACEC0EB4BDDF7F49706BDB0A2F6A795E950CE0085D7)

- HorizontalAlign.Start：子元素在水平方向左对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.Start).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/mLsIejeLQ7iLfo0Ozs8jiQ/zh-cn_image_0000002826511111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D1E003B30D3471213627A60B95AC032FC2BA764B95DC0527A0B275F4DEFCBF0)
- HorizontalAlign.Center（默认值）：子元素在水平方向居中对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.Center).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/3dl1kbh6Rrejl2BT1PzBZw/zh-cn_image_0000002798151114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=719E27DC03FA15A33879CF676C02B4C328DF669CD22614B28737766AEC1613E6)
- HorizontalAlign.End：子元素在水平方向右对齐。
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.End).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/vl94cIBJQXeqgcLeDkBr4g/zh-cn_image_0000002797991184.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E8AAA32AB150E82DCA08AE842529F5C7F4137B921459CA219BA2647B3990964)

#### Row容器内子元素在垂直方向上的排列

**图8** Row容器内子元素在垂直方向上的排列图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/VvS0jmBrSOKUvNnb5nRT5g/zh-cn_image_0000002826631055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=33CF55E3338112A972467F7B55AD44D45B9A48E60D5BCE6593556AF53ED3EB8A)

- VerticalAlign.Top：子元素在垂直方向顶部对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Top).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/cdJC5JEoRMy4vjPWAlf1JA/zh-cn_image_0000002826511113.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=24945958842E4B39761FE1E39A3D18779FE51E417D7CFE471D69BA081773DD60)
- VerticalAlign.Center（默认值）：子元素在垂直方向居中对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Center).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/wNRW30WhR3aqy7WocPpQgA/zh-cn_image_0000002798151116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=716270026E9113DB8378ED5EA1C6BA13D84E78DDB523C9F09A8036E5EB03CA80)
- VerticalAlign.Bottom：子元素在垂直方向底部对齐。
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Bottom).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/HTMPslS_TP2UkwPa7Jpztg/zh-cn_image_0000002797991186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=36A52A15600F62E8B6C943CB2D7786561F98CB3D5A5BDD09EF7794FE271C694A)

#### 自适应拉伸

在线性布局下，常用空白填充组件[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)，在容器主轴方向自动填充空白空间，达到自适应拉伸效果。Row和Column作为容器，只需要添加宽高为百分比，当屏幕宽高发生变化时，会产生自适应效果。

```
@Entry
@Component
struct BlankExample {
  build() {
    Column() {
      Row() {
        Text('Bluetooth').fontSize(18)
        Blank()
        Toggle({ type: ToggleType.Switch, isOn: true })
      }.backgroundColor(0xFFFFFF).borderRadius(15).padding({ left: 12 }).width('100%')
    }.backgroundColor(0xEFEFEF).padding(20).width('100%')
  }
}
```

**图9** 竖屏（自适应屏幕窄边）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/e13ACTUARvqyjAGz31E5EA/zh-cn_image_0000002826631057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9A99E113AE787EADBA74DC9AFB74CE9E1B04BF564EE22BAD3C4EA2D42C6AF56)

**图10** 横屏（自适应屏幕宽边）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/puS710XcS1aqI6z0FUW0jA/zh-cn_image_0000002826511115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5809A01F9059B0E81A14CFED4D7F452F43357491527C5C4BB878764C5D198BA)

#### 自适应缩放

自适应缩放是指子元素随容器尺寸的变化而按照预设的比例自动调整尺寸，适应各种不同大小的设备。在线性布局中，可以使用以下两种方法实现自适应缩放。

- 父容器尺寸确定时，使用[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)属性设置子元素和兄弟元素在主轴上的权重，忽略元素本身尺寸设置，使它们在任意尺寸的设备下自适应占满剩余空间。
  ```
  @Entry
  @Component
  struct LayoutWeightExample {
    build() {
      Column() {
        Text('1:2:3').width('100%')
        Row() {
          Column() {
            Text('layoutWeight(1)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(1).backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('layoutWeight(2)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(2).backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('layoutWeight(3)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(3).backgroundColor(0xF5DEB3).height('100%')
  
        }.backgroundColor(0xffd306).height('30%')
  
        Text('2:5:3').width('100%')
        Row() {
          Column() {
            Text('layoutWeight(2)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(2).backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('layoutWeight(5)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(5).backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('layoutWeight(3)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(3).backgroundColor(0xF5DEB3).height('100%')
        }.backgroundColor(0xffd306).height('30%')
      }
    }
  }
  ```
  **图11** 横屏
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/51BW2PgdSnONMuAH5ieQzQ/zh-cn_image_0000002798151118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B955A4615F9ACDC4D8FA9272BE5127CC1A589AB355D56FCBA2943903286D00E)
  **图12** 竖屏
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/EUWUQ3CGRfGKyfeIfz2MWg/zh-cn_image_0000002797991188.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EEC35F84EE7CD131F4966487F91DBED5D0C37ACC8D0E4F0F71CCC59761D4F30)
- 父容器尺寸确定时，使用百分比设置子元素和兄弟元素的宽度，使它们在任意尺寸的设备下保持固定的自适应占比。
  ```
  @Entry
  @Component
  struct WidthExample {
    build() {
      Column() {
        Row() {
          Column() {
            Text('left width 20%')
              .textAlign(TextAlign.Center)
          }.width('20%').backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('center width 50%')
              .textAlign(TextAlign.Center)
          }.width('50%').backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('right width 30%')
              .textAlign(TextAlign.Center)
          }.width('30%').backgroundColor(0xF5DEB3).height('100%')
        }.backgroundColor(0xffd306).height('30%')
      }
    }
  }
  ```
  **图13** 横屏
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/rutNxsARTwKJWwwoZ4C-fA/zh-cn_image_0000002826631059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=44AFA6848C76BB16BA9165C20D95C9133FB3AF8B4F5B00A8EE71BE3C761487D5)
  **图14** 竖屏
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/q82fd1baSEeyPx9onN8--w/zh-cn_image_0000002826511117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=541413BA5183ADD7B59697FF2F414E6D421F15DD3E0EA01270F44AA5E3877760)

#### 自适应延伸

自适应延伸是指在不同尺寸设备下，当页面的内容超出屏幕大小而无法完全显示时，可以通过滚动条进行拖动展示。对于线性布局，这种方法适用于容器中内容无法一屏展示的场景。通常有以下两种实现方式。

- [在List中添加滚动条](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-list#添加滚动条)：当List子项过多一屏放不下时，可以将每一项子元素放置在不同的组件中，通过滚动条进行拖动展示。可以通过[scrollBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll#scrollbar)属性设置滚动条的常驻状态，[edgeEffect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll#edgeeffect)属性设置拖动到内容最末端的回弹效果。
- 使用[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)组件：在线性布局中，开发者可以进行垂直方向或者水平方向的布局。当一屏无法完全显示时，可以在Column或Row组件的外层包裹一个可滚动的容器组件Scroll来实现可滑动的线性布局。
  垂直方向布局中使用Scroll组件：
  ```
  @Entry
  @Component
  struct ScrollVerticalExample {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  
    build() {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item?:number|undefined) => {
            if(item != undefined){
              Text(item.toString())
                .width('90%')
                .height(150)
                .backgroundColor(0xFFFFFF)
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ top: 10 })
            }
          }, (item:number) => item.toString())
        }.width('100%')
      }
      .backgroundColor(0xDCDCDC)
      .scrollable(ScrollDirection.Vertical) // 滚动方向为垂直方向
      .scrollBar(BarState.On) // 滚动条常驻显示
      .scrollBarColor(Color.Gray) // 滚动条颜色
      .scrollBarWidth(10) // 滚动条宽度
      .edgeEffect(EdgeEffect.Spring) // 滚动到边沿后回弹
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/1UktCQnVQSqyZNrJwQHh5A/zh-cn_image_0000002798151120.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F47C9484FA1B30DEDEF8EBF92A9543246E38F6E333C5A4F762EA47FAE2CBA9C)
  水平方向布局中使用Scroll组件：
  ```
  @Entry
  @Component
  struct ScrollHorizontalExample {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  
    build() {
      Scroll(this.scroller) {
        Row() {
          ForEach(this.arr, (item?:number|undefined) => {
            if(item != undefined){
              Text(item.toString())
                .height('90%')
                .width(150)
                .backgroundColor(0xFFFFFF)
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ left: 10 })
            }
          })
        }.height('100%')
      }
      .backgroundColor(0xDCDCDC)
      .scrollable(ScrollDirection.Horizontal) // 滚动方向为水平方向
      .scrollBar(BarState.On) // 滚动条常驻显示
      .scrollBarColor(Color.Gray) // 滚动条颜色
      .scrollBarWidth(10) // 滚动条宽度
      .edgeEffect(EdgeEffect.Spring) // 滚动到边沿后回弹
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/M7ffJd_dQCW235aPiXPWVw/zh-cn_image_0000002797991190.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121142Z&HW-CC-Expire=31536000000&HW-CC-Sign=54968F8CC7D5E0DB981F63D8D0A662DC64DAF2FDA1EAE09D3AB177AC42B0A8EF)
