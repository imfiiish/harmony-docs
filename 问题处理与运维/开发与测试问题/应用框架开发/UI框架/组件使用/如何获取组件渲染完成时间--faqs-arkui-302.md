---
title: "如何获取组件渲染完成时间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-302
fileName: faqs-arkui-302
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:40"
---
# 如何获取组件渲染完成时间

可以通过@kit.ArkUI.inspector(绘制完成回调) 接口获取绘制完成回调的通知。 创建ComponentObserver实例 ，注册draw事件监听 ，在aboutToAppear中记录开始时间，在listener中监听绘制完成的回调，获取绘制完成的时间。时间差即为组件渲染时间。示例代码如下：

```
import { inspector } from '@kit.ArkUI';

@Entry
@Component
struct GetComponentRenderTime {
  @State startTime: number = 0;
  private listener: inspector.ComponentObserver = this.getUIContext().getUIInspector().createComponentObserver('IMAGE_ID');
  // Calculate rendering duration: currentTime - this.startTime
  private onDrawCompleteCallback = () => {
    // 2. Time when the image component finishes drawing
    console.info('onDrawComplete', new Date().getTime());
  };

  aboutToAppear() {
    // 1. Time when rendering starts
    this.startTime = new Date().getTime();
    console.info('aboutToAppear', this.startTime);

    // layout: Component layout completed
    // draw: Component drawing completed
    this.listener.on('draw', this.onDrawCompleteCallback);
  }

  aboutToDisappear() {
    // Unregister callback before destruction
    this.listener.off('draw', this.onDrawCompleteCallback);
  }

  build() {
    Column() {
      Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start }) {
        Row({ space: 5 }) {
          Image($r('app.media.app_icon'))
            .width(110)
            .height(110)
            .id('IMAGE_ID')
        }
      }
    }
    .height(320)
    .width(360)
    .padding({
      right: 10,
      top: 10
    })
  }
}
```
