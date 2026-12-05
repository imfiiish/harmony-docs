---
title: "Slider设置渐变色常见场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1583
fileName: faqs-arkui-1583
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:26"
---
# Slider设置渐变色常见场景

#### 问题现象

Slider组件设置渐变色效果可能遇到以下场景：

场景一：Slider组件如何将滑块设置为渐变色效果？

场景二：Slider组件如何将滑动条设置为渐变色效果？

场景三：Slider组件如何将滑轨设置为渐变色效果？

预期效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/e2fxyghWR0yWqpdn0AlL2A/zh-cn_image_0000002658969517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=923D8D051F5360815555F16DE1505C94958A830A70B39C28053706F078341E7E)

实际效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/ZQ_l_eljSXWF43_hacJcMA/zh-cn_image_0000002628610298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=40A225535E1752FE66422A4F185E5D1F0FA254B60A8CDC45036A255CDDEE7FD1)

场景四：如何实现Slider组件滑动条颜色为渐变色时，滑动条颜色不压缩？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/xYqgV71IQ3CSot6ZssG8Fw/zh-cn_image_0000002658849561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=106D01177B84B06E633C705C6D660C6F546722FB3EDED8A79D3D7A68B7F4D821)

#### 背景知识

- Slider：滑动条组件，通常用于快速调节设置值，如音量调节、亮度调节等应用场景。
- trackColor：设置滑轨的背景颜色。
- selectedColor：设置滑轨的已滑动部分颜色。

#### 解决方案

场景一：滑块设置为渐变色效果，可参考官网示例：[滑块设置渐变色](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider#示例8滑块设置渐变色)。

场景二：滑动条设置为渐变色效果，可参考官网示例：[设置滑动条渐变色](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider#示例4设置滑动条渐变色)。

场景三：实现滑轨设置渐变色效果，有以下三种方案：

- 方案一：从API version 23开始，新增trackColorMetrics接口。详见官网示例：设置滑轨的背景颜色。
- 方案二：设置滑轨背景色为渐变色，将已滑动区域颜色设为透明，透出下层滑轨背景的渐变色，从而实现整个滑轨颜色统一。示例代码如下：
  ```
  @Entry
  @Component
  struct PageLinearGradientOne {
    @State trackColor: LinearGradient = new LinearGradient([
      { color: '#0A59F7', offset: 0 },
      { color: '#F1F3F5', offset: 0.5 },
      { color: '#FE0000', offset: 1 }
    ]);
  
    build() {
      Column() {
        Slider({ style: SliderStyle.OutSet, value: 50 })
          .trackColor(this.trackColor) // 设置滑轨背景为渐变色
          .selectedColor(Color.Transparent) // 设置滑轨已滑动部分为透明色
          .onChange((value: number) => {
            console.info(value.toString());
          });
      }.margin({ top: 12, bottom: 12 });
    }
  }
  ```
  效果如图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/o2f_0_NCTzegU6Q6rwHkMQ/zh-cn_image_0000002628770196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=EADF54CEB49166613E2A0196F21E3E13A96FDCFD109017726CF48F19A0B4E8E9)
- 方案三：将滑轨的背景颜色及已滑动部分颜色均设置成渐变色。示例代码如下：
  ```
  @Entry
  @Component
  struct PageLinearGradientTwo {
    @State trackColor: LinearGradient = new LinearGradient([
      { color: '#0A59F7', offset: 0 },
      { color: '#F1F3F5', offset: 0.5 },
      { color: '#FE0000', offset: 1 }
    ]);
    @State selectedColor: LinearGradient = new LinearGradient([
      { color: '#ff88f70a', offset: 0 },
      { color: '#ff0a0a0a', offset: 0.5 },
      { color: '#ff03fdfd', offset: 1 }
    ]);
  
    build() {
      Column() {
        Slider({ style: SliderStyle.OutSet, value: 50 })
          .trackColor(this.trackColor) // 设置滑轨背景为渐变色
          .selectedColor(this.selectedColor) // 设置滑轨已滑动部分为渐变色
          .onChange((value: number) => {
            console.info(value.toString());
          });
      }.margin({ top: 12, bottom: 12 });
    }
  }
  ```
  效果如图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/SNbBgk_yTpqgvik0VXk_Rw/zh-cn_image_0000002658969519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D1D32D09479C5F00DF725947E3CC371B17ECC4405A6C49DBD6CCEC10AF43A56)
- 场景四：当滑轨的背景颜色为渐变色时，滑块滑动过程中未选择部分的颜色渐变不会产生压缩效果。因此，为了实现滑轨已选择部分为渐变色且不压缩，可以将滑轨的背景颜色设置为渐变色，并通过设置reverse属性为true来将滑动条取值范围设置为反向，从而将已选择部分和未选择部分替换，实现渐变色不压缩的效果。
  ```
  @Entry
  @Component
  struct SliderExample {
    @State selectValue: number = 40;
    @State colorGradient: LinearGradient =
      new LinearGradient([{ color: '#ff0a0a0a', offset: 0 }, { color: '#fff80303', offset: 1 }]);
    @State value: number = 60;
  
    build() {
      Column({ space: 8 }) {
        Row() {
          Slider({
            value: this.selectValue,
            min: 0,
            max: 100,
            style: SliderStyle.OutSet,
            // 设置滑动条取值范围为反向
            reverse: true
          })
          // 设置滑轨的背景颜色为渐变色
            .trackColor(this.colorGradient)
            // 设置滑轨的已滑动部分颜色为白色，排除干扰
            .selectedColor(Color.White)
            .onChange((value: number) => {
              this.selectValue = value;
              // 滑动取值范围取反后，使用总体减去已选择数值为现在选择数值
              this.value = 100 - this.selectValue;
            })
            .trackThickness(10)
            .blockSize({ width: 10, height: 10 })
          // toFixed(0)将滑动条返回值处理为整数精度
          Text(this.value.toFixed(0)).fontSize(12)
        }
        .width('80%')
      }.width('100%')
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/kax6yLVcQLCotPax0d7gBQ/zh-cn_image_0000002628610300.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=20908CAD659A0C088A128F0E51CCE2A54DB46E389112610868E6D7BA17CD521F)
