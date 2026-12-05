---
title: "如何解决RichText设置backgroundColor无效的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1133
fileName: faqs-arkui-1133
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:57"
---
# 如何解决RichText设置backgroundColor无效的问题

#### 问题现象

在深色模式下，RichText组件通过backgroundColor属性设置背景颜色不生效。

#### 背景知识

- RichText组件适用于加载与显示一段HTML字符串，且不需要对显示效果进行较多自定义的应用场景。RichText组件仅支持有限的通用属性和事件。
- 当前系统存在深浅色两种显示模式，为了给用户更好的使用体验，应用应适配深浅色模式。

#### 解决方案

RichText组件不支持设置backgroundColor属性，所以当系统切换到深色模式后未生效，如果有较多的自定义HTML显示效果的场景，推荐使用Web组件。

但是对于一些简单场景如通过加载与显示一段HTML字符串，可以通过设置支持的style标签来定义RichText组件内要显示的内容样式，如：

```
import { ConfigurationConstant } from '@kit.AbilityKit';

@Entry
@Component
struct ToggleExample {
  @State isOn: boolean = false;
  // 背景颜色，通过内容中添加style样式，内容添加背景颜色或者其他样式信息
  richBgContent: string =
    '<style>*{ background-color: blue;width:100%;padding:0;font-size:50px}</style>';
  // 文字内容
  richContent: string =
    '<p style="background-color: blue"><span></span><span style="white-space: pre-wrap;">温馨提示：<br/>' +
      '这是一段文字这是一段文字这是一段文字这是一段文字这是一段文字这是一段文字，仅供参考。</span></p>';

  build() {
    Column() {
      RichText(this.richBgContent + this.richContent)
        .margin({ top: 28 })
        .padding(0)
        .width('100%')
        .height(150);

      Row() {
        Toggle({ type: ToggleType.Switch, isOn: this.isOn })
          .onChange(() => {
            this.isOn = !this.isOn;
            // 切换深浅色主题
            let context = this.getUIContext().getHostContext()?.getApplicationContext();
            if (context) {
              context.setColorMode(this.isOn ? ConfigurationConstant.ColorMode.COLOR_MODE_DARK :
                ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT);
            }
          });
      };
    };
  }
}
```

浅色模式效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/udwELcBsQvCX38eqzWHs3A/zh-cn_image_0000002628569428.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=20EC524B7C23AAAB6EEBC725A19E7E75744E55ECAA38152CA772171C842B0AB3)

深色模式效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/f3SMKx9JSdi1jjh7fTR5cA/zh-cn_image_0000002628409528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D27E21D8F17735C482A0C6E64BA54150113FA400FB51F066048BAB48AB9F328)
