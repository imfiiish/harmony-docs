---
title: "应用内浏览文档上滑时不流畅"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-34
fileName: faqs-performance-34
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:20:02"
---
# 应用内浏览文档上滑时不流畅

#### 问题现象

应用内浏览文档上滑时不流畅，下滑正常。

#### 背景知识

- DevEco Testing中的UIViewer工具支持设备镜像投屏、控件信息预览、高级控件查看等模式，显著提升控件信息获取效率，提供实用工具集合，可以通过该工具对页面中的组件进行定位与分析，检查其各项属性和参数详情。
- DevTools：Web前端开发调试工具，提供了电脑上调试移动设备前端页面的能力，利用DevTools工具可以分析Web组件加载页面的问题，具体可参考使用DevTools工具调试前端页面。
- NestedScroll：设置前后两个方向的嵌套滚动模式，实现与父组件的滚动联动。

#### 问题定位

1. 通过UIViewer工具获取到发生问题页面的组件结构是Scroll组件中嵌套Web页面，并且Web组件同一层级还有两个Column容器。此时应用可滑动区域是由三个容器组成的。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Jo3GZwR1QPW8BSZI62HZyQ/zh-cn_image_0000002658794529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=0ED22782ECF0F705A7BB520E5D8C2446A61BAF143E6D3ADC7EB80940715372DA)
2. 使用DevTools工具抓取加载的Web页面，可以看到页面右侧有滚动条，且支持上下滑动。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/SlcHpU9XRISFCCDqgfGnBw/zh-cn_image_0000002628555164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB20AA298884E4DFC20D9D117ED91B883E3B8A8AC0B7891D950BECF6DB487EEE)
3. 通过滚轮将Web页面滑动至顶部，此时再次在手机上尝试滑动，发现无卡顿现象，使用UIViewer根据抓取此时的组件结构。此时应用可滑动区域是由Web组件单独构成的。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/TJmJeNISQuW7ljJzbVfr4w/zh-cn_image_0000002658914487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8DC6F34BE4EBDEEAA0CE0031839FF21FF605D28CE5447A8314B41161D06262C)
4. 使用DevEco Profiler Frame模板抓取滑动过程的Trace信息，搜索关键字User events、H:WEB_LIST_FLING、H:TRAILING_ANIMATION。结合应用包名泳道中与浏览器内核相关的线程情况，可以看到前六次滑动手势操作的均为Scroll组件，后两次滑动手势才真正滑动了Web页面，此时浏览器内核相关线程才开始处理渲染Web页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Ec2xvzL0RGmrlIRdATMC7w/zh-cn_image_0000002628395256.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=55F212898E90FE31B4330A38861A00D241AEA34DF1AE6E020C1033924849B608)
  在代码中搜索关键字**NestedScrollMode**，发现设置滚动方式为PARENT_FIRST，父组件优先滚动到边缘后自身滚动。以下是相关代码：
  ```
  import webview from "@ohos.web.webview";
  
  @Entry
  @Component
  struct NestedScroll {
    private scrollerForScroll: Scroller = new Scroller();
    private web = new webview.WebviewController();
  
    build() {
      Flex() {
        Scroll(this.scrollerForScroll) {
          Column() {
            Column(){
              Text("Scroll Area1.1")
                .width("100%")
                .height("5%")
                .backgroundColor(0X330000FF)
                .fontSize(16)
                .textAlign(TextAlign.Center)
              Text("Scroll Area1.2")
                .width("100%")
                .height("5%")
                .backgroundColor(0X330000FF)
                .fontSize(16)
                .textAlign(TextAlign.Center)
              Text("Scroll Area1.3")
                .width("100%")
                .height("5%")
                .backgroundColor(0X330000FF)
                .fontSize(16)
                .textAlign(TextAlign.Center)
            }
            Column(){
              Text("Scroll Area2.1")
                .width("100%")
                .height("5%")
                .backgroundColor(0X540000FF)
                .fontSize(16)
                .textAlign(TextAlign.Center)
              Text("Scroll Area2.2")
                .width("100%")
                .height("5%")
                .backgroundColor(0X540000FF)
                .fontSize(16)
                .textAlign(TextAlign.Center)
            }
  
            Web({
              src: $r('app.string.test_url'), // 测试时请替换成实际地址
              controller: this.web
            })
              .width("100%")
              .height("100%")
              .nestedScroll({
                scrollForward: NestedScrollMode.PARENT_FIRST,
                scrollBackward: NestedScrollMode.SELF_FIRST
              })
              .fileAccess(false)
              .geolocationAccess(false)
          }
        }
        .width("100%")
        .height("100%")
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xDCDCDC)
      .padding({
        left: 20,
        right: 20,
        top: 50,
        bottom: 20
      })
    }
  }
  ```

#### 分析结论

Scroll组件嵌套Web时，存在其他与Web组件同一层级的容器，发生手势识别冲突，导致Web页面滑动卡顿。

#### 修改建议

使用[触摸测试控制](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior)来规避此种情况，给显示在上层的节点设置hitTestBehavior为HitTestMode.BLock。

```
import webview from "@ohos.web.webview";

@Entry
@Component
struct NestedScroll {
  private scrollerForScroll: Scroller = new Scroller();
  private web = new webview.WebviewController();

  build() {
    Flex() {
      Scroll(this.scrollerForScroll) {
        Column() {
          Column(){
            Text("Scroll Area1.1")
              .width("100%")
              .height("5%")
              .backgroundColor(0X330000FF)
              .fontSize(16)
              .textAlign(TextAlign.Center)
            Text("Scroll Area1.2")
              .width("100%")
              .height("5%")
              .backgroundColor(0X330000FF)
              .fontSize(16)
              .textAlign(TextAlign.Center)
            Text("Scroll Area1.3")
              .width("100%")
              .height("5%")
              .backgroundColor(0X330000FF)
              .fontSize(16)
              .textAlign(TextAlign.Center)
          }
          Column(){
            Text("Scroll Area2.1")
              .width("100%")
              .height("5%")
              .backgroundColor(0X540000FF)
              .fontSize(16)
              .textAlign(TextAlign.Center)
            Text("Scroll Area2.2")
              .width("100%")
              .height("5%")
              .backgroundColor(0X540000FF)
              .fontSize(16)
              .textAlign(TextAlign.Center)
          }

          Web({
            src: $r('app.string.test_url'), // 测试时请替换成实际地址
            controller: this.web
          })
            .width("100%")
            .height("100%")
            .hitTestBehavior(HitTestMode.Block)
            .fileAccess(false)
            .geolocationAccess(false)
        }
      }
      .width("100%")
      .height("100%")
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({
      left: 20,
      right: 20,
      top: 50,
      bottom: 20
    })
  }
}
```
