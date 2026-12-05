---
title: "如何实现背景跟随文字大小改变"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-246
fileName: faqs-arkui-246
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:38"
---
# 如何实现背景跟随文字大小改变

可以通过文字长度自动调整宽度。参考代码如下：

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    Column() {
      Row() {
        Text(this.message)
      }
      .backgroundImage($r('app.media.startIcon'))
      .backgroundImageSize({
        width: '100%',
        height: '100%'
      })
      .height(100)
      .border({
        width: 3,
        color: Color.Pink
      })

      TextInput()
        .onChange((value: string) => {
          this.message = value;
        })
    }
  }
}
```
