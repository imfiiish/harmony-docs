---
title: "Text绑定自定义菜单"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-772
fileName: faqs-arkui-772
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:15"
---
# Text绑定自定义菜单

#### 问题现象

Text组件绑定自定义菜单如何实现以下效果：

- bindSelectionMenu展示的菜单在用户触碰屏幕时自动消失。
- 长按出现自定义菜单，双击手势不出现默认菜单。

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/A57zhhaQT-mpauMuCzg6Cw/zh-cn_image_0000002658795071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E60DA362C8767AEF7224E21896B1455D8208454396D00709EE7711C1DA7CBE28)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/7TKR7gnASNWLpJaVj92Jeg/zh-cn_image_0000002628555700.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DB8ACB1BE558245156B1936F139864AB5F46C3E271FFB04E27981A35F3B8F8B)

#### 背景知识

- 绑定手势方法为组件绑定不同类型的手势事件，并设置事件的响应方法。
- bindSelectionMenu方法能设置Text自定义选择菜单，使用方法可参考文本绑定自定义菜单。

#### 解决方案

- 在页面最外层组件添加点击事件，关闭菜单，实现触摸屏幕菜单消失的效果。
- 双击手势出现默认菜单是系统默认规格，可以为Text组件绑定双击事件覆盖默认行为。

```
@Entry
@Component
struct BindMenuPage {
  controller: TextController = new TextController();

  build() {
    Column() {
      Text(undefined, { controller: this.controller }) {
        Span('Hello World');
        ImageSpan($r('app.media.startIcon')) // 图片资源需自行替换
          .width('100px').height('100px');
      }
      .parallelGesture(
        // 重写双击手势事件，关闭菜单
        TapGesture({ count: 2 })
          .onAction(() => {
            this.controller.closeSelectionMenu();
          }), GestureMask.Normal)
      .copyOption(CopyOptions.InApp)
      // 设置TextResponseType.LONG_PRESS，可以通过长按方式弹出自定义菜单
      .bindSelectionMenu(TextSpanType.DEFAULT, this.LongPressImageCustomMenu, TextResponseType.LONG_PRESS);
    }.width('100%').height('100%')
    .justifyContent(FlexAlign.Center)
    .onClick(() => {
      // 在页面根节点设置点击事件，关闭菜单
      this.controller.closeSelectionMenu(); // 关闭菜单
    });
  }

  @Builder
  LongPressImageCustomMenu() {
    Column() {
      Menu() {
        MenuItemGroup() {
          // 图片资源需自行替换
          MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Long Press Image Menu 1', labelInfo: '' });
          MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Long Press Image Menu 2', labelInfo: '' });
          MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Long Press Image Menu 3', labelInfo: '' });
        };
      }
      .backgroundColor('#F0F0F0');
    };
  }
}
```
