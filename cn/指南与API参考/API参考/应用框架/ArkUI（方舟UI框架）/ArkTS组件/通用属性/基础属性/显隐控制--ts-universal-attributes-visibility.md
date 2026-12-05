---
title: "显隐控制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-visibility
fileName: ts-universal-attributes-visibility
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 通用属性 > 基础属性"
updated: "2026-11-30 07:23:10"
---
# 显隐控制

控制组件是否可见，适用于根据业务状态动态调整组件显示效果和页面布局的场景。

从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### visibility

visibility(value: Visibility): T

控制组件的显示或隐藏。当未设置visibility时，组件默认为显示。

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [Visibility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#visibility) | 是 | 控制当前组件显示或隐藏。根据具体场景需要可使用[条件渲染](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-ifelse)代替。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，用于支持属性链式调用。 |

#### 示例

该示例通过配置visibility的不同值，实现不同的显隐控制效果。

```
// xxx.ets
@Entry
@Component
struct VisibilityExample {
  build() {
    Column() {
      Column() {
        // 隐藏不参与占位
        Text('None').fontSize(9).width('90%').fontColor(0xCCCCCC);
        Row().visibility(Visibility.None).width('90%').height(80).backgroundColor(0xAFEEEE);

        // 隐藏参与占位
        Text('Hidden').fontSize(9).width('90%').fontColor(0xCCCCCC);
        Row().visibility(Visibility.Hidden).width('90%').height(80).backgroundColor(0xAFEEEE);

        // 正常显示，组件默认的显示模式
        Text('Visible').fontSize(9).width('90%').fontColor(0xCCCCCC);
        Row().visibility(Visibility.Visible).width('90%').height(80).backgroundColor(0xAFEEEE);
      }.width('90%').border({ width: 1 });
    }.width('100%').margin({ top: 5 });
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/y20dI0mSSxWDJnCT8VmpJA/zh-cn_image_0000002826633265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1D9F0D4D8CCD777E8A1DE21BB9E22EDB6B052930ABD95EA1ACB51FFF0759C9F)
