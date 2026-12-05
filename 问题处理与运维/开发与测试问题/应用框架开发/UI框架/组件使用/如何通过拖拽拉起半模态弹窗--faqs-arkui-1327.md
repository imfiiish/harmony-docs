---
title: "如何通过拖拽拉起半模态弹窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1327
fileName: faqs-arkui-1327
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:03"
---
# 如何通过拖拽拉起半模态弹窗

#### 问题现象

如何通过拖拽方式拉起半模态弹窗？例如通过上拉将半模态弹窗引出。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/hVivN9bMT1i05x5KKCGOtA/zh-cn_image_0000002658958967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6A6C0F26BE9AAF4E83A4AEACFBD9C97078B972369538C91D45D72BCA1E73056)

#### 背景知识

- 半模态转场：通过bindSheet属性为组件绑定半模态页面，在组件插入时可通过设置自定义或默认的内置高度确定半模态大小，点击后显示模态页面。
- 在绑定手势方法中，gesture属性能够给组件绑定手势，手势识别成功后可以通过事件回调通知组件。还可以通过组合手势的方法将多种手势组合为复合手势，支持顺序识别、并发识别和互斥识别。

#### 解决方案

通过[draggable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-drag-drop#draggable)将文本组件设置为可拖动的。使用bindSheet将文本组件与一个半模态窗口Sheet绑定，并且使用gesture为文本组件添加手势监听，当用户拖动文本组件时，触发手势的更新事件，将bindSheet的属性isShow设置为true，从而显示半模态弹窗，实现拖拽拉起半模态弹窗。

```
@Entry
@Component
struct SheetTransitionExample {
  @State numbers: number[] = [];
  @State isShow: boolean = false;
  @State sheetHeight: number = 300;

  aboutToAppear() {
    for (let i = 1; i <= 111; i++) {
      this.numbers.push(i);
    }
  }

  // 使用@Builder装饰器定义一个可复用的UI构建器myBuilder。
  @Builder
  myBuilder() {
    Column() {
      List() {
        // 使用ForEach遍历numbers数组生成列表项。
        ForEach(this.numbers, (item: string) => {
          ListItem() {
            Text(item.toString())
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .size({ height: 100, width: '100%' });
          }.margin(10)
          .borderRadius(10)
          .backgroundColor('#F1F3F5')
        }, (item: string) => item)
          .onMove((from: number, to: number) => {
            let tmp = this.numbers.splice(from, 1);
            this.numbers.splice(to, 0, tmp[0]);
          });
      }
      .lanes({ minLength: 80, maxLength: 400 })
      .width('100%')
      .height('100%')
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Color.White)
    .padding({ top: 5 });
  }

  build() {
    Column() {
      Text('向上拖')
        .draggable(true) // 允许该文本被拖动。
        .fontSize(20)
        .margin(10)
          // 将文本与Sheet绑定，点击或拖动可触发显示myBuilder内容。
        .bindSheet($$this.isShow, this.myBuilder(), {
          height: this.sheetHeight,
          backgroundColor: '#F1F3F5',
          blurStyle: BlurStyle.Thick,
          showClose: true,
          title: { title: 'title', subtitle: 'subtitle' },
        })
          // 添加手势识别器，监听拖动手势。
        .gesture(
          GestureGroup(GestureMode.Sequence, // 设置手势模式为顺序执行。
            PanGesture({ fingers: 1, direction: null, distance: 0 })
              .onActionUpdate((event: GestureEvent) => {
                this.isShow = true;
                console.info('输出：', event.offsetY);
                this.sheetHeight = Math.abs(event.offsetY);
              })
          )
        );
    }
    .justifyContent(FlexAlign.End)
    .width('100%')
    .height('100%');
  }
}
```

#### 总结

本文通过给可拖动组件绑定组合手势来控制半模态弹窗的显隐，实现通过拖拽拉起半模态弹窗的效果。
