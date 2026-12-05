---
title: "组件颜色与界面背景颜色相近"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1119
fileName: faqs-arkui-1119
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:30"
---
# 组件颜色与界面背景颜色相近

#### 问题现象

应用内组件间颜色相近，如按钮组件背景色与按钮的文本颜色、页面背景色等相近，无法突出显示组件区域和文本内容，影响用户体验。

#### 背景知识

- Button按钮组件，可快速创建不同样式的按钮。
- 设置文本样式，border、borderColor设置文本的边框线、边框颜色。

#### 问题定位

1. 排查页面背景色backgroundColor属性以及组件fontColor、backgroundColor属性的值。确认组件背景色、按钮文本颜色和页面背景色相近。
2. 排查组件是否设置边框用以区分组件区域。排查组件是否有使用border等和边框相关的属性。

#### 分析结论

1. 应用内按钮文本颜色与按钮背景色相近、按钮背景色和页面背景色相近，导致组件间颜色区分不明显。
2. 组件未使用边框，组件区域和页面区分不明显。

#### 修改建议

1. 将按钮组件的文字颜色，设置成与按钮背景色相反的颜色。组件背景色可以设置不同色系，与页面背景色进行区分。
  ```
  Button('按钮设置背景颜色', { type: ButtonType.Normal })
    .fontColor(Color.Black)
    .backgroundColor(Color.Gray)
    .margin({ top: 30 });
  ```
2. 给组件添加边框，边框颜色需要和页面背景色有明显区分，突出显示组件边界区域。
  ```
  Button('按钮设置边框', { type: ButtonType.Normal })
    .backgroundColor(Color.Gray)
    .border({
      width: 2,
      color: Color.Blue
    });
  ```

完整代码示例：

```
@Entry
@Component
struct buttonTest {
  build() {
    Column({ space: 20 }) {
      Button('按钮设置背景颜色', { type: ButtonType.Normal })
        .fontColor(Color.Black)
        .backgroundColor(Color.Gray)
        .margin({ top: 30 });
      Button('按钮设置边框', { type: ButtonType.Normal })
        .backgroundColor(Color.Gray)
        .border({
          width: 2,
          color: Color.Blue
        });
    }
    .backgroundColor(Color.White)
    .height('100%')
    .width('100%');
  }
}
```
