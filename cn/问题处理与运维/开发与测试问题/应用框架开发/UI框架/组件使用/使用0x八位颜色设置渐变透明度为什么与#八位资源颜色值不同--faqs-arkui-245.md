---
title: "使用0x八位颜色设置渐变透明度为什么与#八位资源颜色值不同"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-245
fileName: faqs-arkui-245
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:38"
---
# 使用0x八位颜色设置渐变透明度为什么与#八位资源颜色值不同

HarmonyOS支持0x开头加八位或六位的写法。当透明度设为00时，前两位透明度不再借位，即0x00333333等于0x333333，相当于没有设置透明度，因此没有透明效果。建议使用rgba方式明确颜色。参考代码如下：

```
@Entry
@Component
struct ColorGradientExample {
  @State transparent: number | string = '#00333333';
  private bool: boolean = true;

  build() {
    Column({ space: 5 }) {
      Text('linearGradient')
        .fontSize(12)
        .width('90%')
        .fontColor(0xCCCCCC)
      Row()
        .width('90%')
        .height(150)
        .linearGradient({
          direction: GradientDirection.Bottom,
          colors: [[this.transparent, 0.0], [0x80000000, 1.0]]
        })
      Button('Switch color resources')
        .onClick(() => {
          if (this.bool) {
            this.transparent = 0x00333333;
            this.bool = false;
          } else {
            this.transparent = '#00333333';
            this.bool = true;
          }
        })
    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .height('100%')
    .padding({ top: 5 })
  }
}
```

效果如图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/U6mQqOqSSHqvqvgI9E4E5A/zh-cn_image_0000002624635834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=991D8217E1DD1B6811C1CC528134F4827857B04130C0B851E01ED92F810A7948)
