---
title: "如何对PNG图标进行着色"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1328
fileName: faqs-arkui-1328
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:03"
---
# 如何对PNG图标进行着色

#### 问题现象

如何对PNG图标进行着色，仅更改图标内容部分的颜色，空白部分保持不变？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/rIlCX1DDRfSqkKCiRPfZ0w/zh-cn_image_0000002658839133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D84D1B8B9F7856E0544BFDD612C99CC0CF9BD1783A323D7B3B1072874712AAA)

#### 背景知识

[colorBlend](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#colorblend18)：为组件添加颜色叠加效果。colorBlend属性会将指定的颜色与图像原始像素进行叠加混合，仅作用于非透明区域。透明区域因alpha通道值为0，不会参与混合计算。

#### 解决方案

采用colorBlend属性结合Image组件的声明式语法实现。

```
@Entry
@Component
struct Page {
  build() {
    Column({ space: 20 }) {
      Row({ space: 20 }) {
        Text('修改过图标');
        Image($r('app.media.startIcon'))
          .colorBlend(Color.Red)
          .height(50)
          .width(50);
      };

      Row({ space: 20 }) {
        Text('原始的图标');
        Image($r('app.media.startIcon'))
          .height(50)
          .width(50);
      };
    }
    .justifyContent(FlexAlign.Center)
    .height('100%')
    .width('100%');
  }
}
```

#### 常见FAQ

Q：使用colorBlend更改颜色，背景由透明变为白色。

A：colorBlend为颜色叠加，不支持仅设置非透明通道颜色，可以采用[colorFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-imagespan#colorfilter14)进行替代。
