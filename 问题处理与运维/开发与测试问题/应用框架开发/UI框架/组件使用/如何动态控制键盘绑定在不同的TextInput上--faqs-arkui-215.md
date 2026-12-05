---
title: "如何动态控制键盘绑定在不同的TextInput上"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-215
fileName: faqs-arkui-215
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:35"
---
# 如何动态控制键盘绑定在不同的TextInput上

软键盘的收起和弹出与输入框的获焦和失焦相关。可以通过 focusControl 动态控制输入框焦点的转移，从而控制软键盘的显示和隐藏。将焦点转移到目标输入框可以实现键盘的动态切换。参考代码如下：

```
@Entry
@Component
struct DynamicControlKeyboard {
  // Whether focus is on "key1" TextInput
  private flag: boolean = true;
  @Builder
  customKeyboardBuilder() {
    Row() {
      Text('Customize keyboard')
    }
    .justifyContent(FlexAlign.Center)
    .width('1260px')
    .height('1161px')
    .backgroundColor(Color.Brown)
  }
  build() {
    Column({space: 10}) {
      TextInput()
        .key('key1')
        .onAppear(() => {
          focusControl.requestFocus('key1');
        })
        .defaultFocus(true)
      TextInput()
        .key('key2')
        .customKeyboard(this.customKeyboardBuilder())
      Button('Switch TextInput')
        .onClick(() => {
          if (this.flag) {
            console.info('TextInput2 ==> ' + focusControl.requestFocus('key2'));
          } else {
            console.info('TextInput1 ==> ' + focusControl.requestFocus('key1'));
          }
          this.flag = !this.flag;
        })
      Button()
        .width(0)
        .height(0)
        .key('key3')
    }
    .padding({ top: 20 })
    .width('100%')
    .height('100%')
    .onClick(() => {
      focusControl.requestFocus('key3');
    })
  }
}
```

效果如图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/wGDETjghRXOD3CicJeBXmQ/zh-cn_image_0000002624475924.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9C21C3AD58FD60E935178FF99FF5A996FE477929412E304FFACD1D08548D7C0)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/HP-KjRIjTjOLpXTeWZx2Og/zh-cn_image_0000002654835233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=A35602AA77D8B63A24758DD620089DB7E53093C809C39E4C72009B3350D8BEF8)

**参考链接**

[focusControl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-focus#focuscontrol9)
