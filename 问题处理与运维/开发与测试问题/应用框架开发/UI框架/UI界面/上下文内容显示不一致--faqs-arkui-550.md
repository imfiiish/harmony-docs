---
title: "上下文内容显示不一致"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-550
fileName: faqs-arkui-550
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:32"
---
# 上下文内容显示不一致

#### 问题现象

点击进入详情页面，标题和页面内的数据正好相反，问题现象如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/uMCB5h-pSP2CuXUOPOu3dQ/zh-cn_image_0000002628391628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB50EAB04C801FA731E292B5696E3DD0BBBB3256E038617EA9F05B27D176CE8F)

#### 背景知识

[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-text)是文本组件，用于呈现一段文本信息。

#### 问题定位

1. 使用DevEco Testing中的UIViewer工具，查看详情页面的布局，发现数据展示使用的是Text组件，并且同一个对象的数据分在了多个不同组件内展示，不涉及与H5页面的交互。
2. 对比发现标题和页面内数据展示相反，并且页面内问题数据与其他内容对不上，判断是页面内的数据传参有误。
3. 排查该Text组件的设置，用于展示问题数据的Text组件传参颠倒。
  ```
  Text(`标题：${this.PerList[0].nam} ${this.PerList[0].sum} : ${this.PerList[1].sum} ${this.PerList[1].nam}`)
  
  Column() {
    Row() {
      Text(this.PerList[1].nam)
      Text(this.PerList[1].sum.toString())
    }
    Row() {
      Text(this.PerList[0].nam)
      Text(this.PerList[0].sum.toString())
    }
  }
  ```

#### 分析结论

页面内进行文本展示时，同一个对象的数据分在了多个不同组件内展示，传入Text组件时因过于分散导致错乱，从而造成页面内文本内容与标题不一致。

#### 修改建议

对于同一个对象的数据，放在一起集中处理，避免因分散操作导致页面错乱等问题。示例代码如下：

```
@Entry
@Component
struct TextAlignment {
  @State PerList: Array<Per> = [new Per('PerA', 150), new Per('PerB', 130)];

  build() {
    Column({space: 30}) {
      Text(`标题：${this.PerList[0].nam} ${this.PerList[0].sum} : ${this.PerList[1].sum} ${this.PerList[1].nam}`)
        .fontSize(25)
        .fontWeight(FontWeight.Bold)
        .fontColor('#e6000000')

      Column() {
        ForEach(this.PerList, (item: Per) => {// 对于同一个对象的数据集中处理
          Row() {
            Text(item.nam)
              .fontSize(20)
              .fontWeight(FontWeight.Regular)
              .fontColor('#e6000000')
            Text(item.sum.toString())
              .fontSize(20)
              .fontWeight(FontWeight.Regular)
              .fontColor('#e6000000')
          }
          .width('100%')
          .height('10%')
          .justifyContent(FlexAlign.SpaceAround)
        })
      }
      .width('100%')
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}

class Per {
  nam: string = '';
  sum: number = 0;
  constructor(nam: string, sum: number) {
    this.nam = nam;
    this.sum = sum;
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/db2ttaltQ--fCBOIc7u21w/zh-cn_image_0000002658910843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEB2E7749067C9936F70B4ED739B37D38DAB3E29EAEDD6B87FB9A8649C7DC987)
