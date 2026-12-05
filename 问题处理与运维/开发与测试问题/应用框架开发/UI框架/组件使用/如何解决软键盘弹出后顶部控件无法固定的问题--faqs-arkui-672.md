---
title: "如何解决软键盘弹出后顶部控件无法固定的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-672
fileName: faqs-arkui-672
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:01"
---
# 如何解决软键盘弹出后顶部控件无法固定的问题

#### 问题现象

页面分为三个部分，顶部固定标题，中间是列表，底部是输入框。用户点击底部输入框时，页面弹出软键盘，顶部固定标题没有固定住，固定标题随着列表往上移动。

问题现象预览：左侧图是没弹出软键盘的场景，右侧图是弹出软键盘的场景。

| 没弹出软键盘的场景 | 弹出软键盘的场景 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/Z4lhFJqKSbSbOfCQItXjOw/zh-cn_image_0000002658913889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DC66FE8CA81DE24D1D7C65B7864FA2BD862BF5166BA8C37F28876F71B7F2E3C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Y72Xztd-Taq-J2OhSk8bqg/zh-cn_image_0000002658793945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=4507A798420A6D5F73A3922C78A5E9219BE5EFFC21173F00AE83C4085322B222) |

问题代码示例参考如下：

```
@Entry
@Component
struct Index {
  private list: string[] = [];
  private scroller = new Scroller();

  aboutToAppear(): void {
    for (let i = 0; i < 200; i++) {
      this.list.push(`选项${i}`);
    }
  }

  build() {
    Column() {
      Text('我是固定标题')
        .fontColor(Color.White)
        .backgroundColor('#0A59F7');
      List({ scroller: this.scroller, initialIndex: this.list.length - 1 }) {
        ForEach(this.list, (item: string) => {
          ListItem() {
            Text(item).padding(10);
          };
        });
      }.layoutWeight(1);

      TextInput().margin({ left: 16, right: 16, bottom: 16 });
    }.height('100%').width('100%');
  }
}
```

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Vem6R0_yRGuX4a-m20ZaQw/zh-cn_image_0000002628394680.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=094B11918CA08B2155832D4FA8C6B7A008253A71CDCA4E4BB48525FE4E8964F6)

#### 背景知识

- 在移动设备上，由于输入法通常固定在屏幕下半段，应用可通过setKeyboardAvoidMode方法设置键盘抬起时页面的避让模式。
- KeyboardAvoidMode配置键盘避让页面的避让模式，其中KeyboardAvoidMode.RESIZE表示压缩模式。

#### 问题定位

用户触发软键盘抬起后，顶部导航栏不固定需要从组件使用的正确性和软键盘的使用正确性方面进行检查。

1. 查看列表内容的滚动和文本输入框组件是否使用正确。
2. 查看键盘抬起后是否正确配置键盘避让模式。

#### 分析结论

根据定位思路，进行如下操作：

1. 排查组件使用是否正确：首先需要排查组件是否使用正确。列表的实现需要使用List组件实现。列表的内容滚动需要使用ListOptions参数。文本输入框TextInput用于响应用户的输入操作。
2. 配置键盘避让模式：排查基础组件正确使用后，本示例未正确配置键盘避让模式，从而导致软键盘抬起后顶部控件无法固定。

#### 修改建议

可以通过setKeyboardAvoidMode设置软键盘抬起时页面避让模式为压缩模式，并设置List组件的布局权重layoutWeight为1，在键盘抬起时List组件会被压缩，顶部文字不会向上移动。

```
import { KeyboardAvoidMode } from '@kit.ArkUI';

@Entry
@Component
struct KeyboardAvoidPage {
  private list: string[] = [];
  private scroller = new Scroller();

  aboutToAppear(): void {
    for (let i = 0; i < 200; i++) {
      this.list.push(`选项${i}`);
    }
    this.getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE); // 设置键盘避让模式
  }

  build() {
    Column() {
      Text('我是固定标题')
        .fontColor(Color.White)
        .backgroundColor('#0A59F7');
      List({ scroller: this.scroller, initialIndex: this.list.length - 1 }) {
        ForEach(this.list, (item: string) => {
          ListItem() {
            Text(item)
              .padding(16);
          };
        });
      }.layoutWeight(1);

      TextInput().margin({ left: 16, right: 16, bottom: 16 });
    }.height('100%').width('100%');
  }
}
```
