---
title: "Image动态设置圆角大小"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-842
fileName: faqs-arkui-842
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:25"
---
# Image动态设置圆角大小

#### 问题现象

使用Slider组件希望实现滑动时控制Image组件圆角的变化，但滑动Slider时圆角没有改变。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/i657VJ_hRROh13IgUp6PmQ/zh-cn_image_0000002628558546.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCF5A1FBB978FAE0F92BC1C217AB9E585143A4DB53BE5FDCF7CAE510FF20DD65)

#### 背景知识

- clip：用于对组件进行裁剪、遮罩处理。
- borderRadius：设置边框的圆角。圆角大小受组件尺寸限制，最大值为组件宽或高的一半。
- Slider：滑动条组件，通常用于快速调节设置值，如音量调节、亮度调节等应用场景。
- $$语法：内置组件双向同步。

#### 解决方案

针对滑动Slider时圆角没有改变的问题，需要注意以下事项：

- 想通过Slider组件值改变来同步改变Image组件的圆角，需要将.borderRadius()属性值和Slider组件的value值双向绑定。
- 实现圆角变化效果后如果需要图片跟随圆角值发生变化，需要给Image组件添加.clip(true)属性。

完整示例参考如下：

```
@Entry
@Component
struct ImageChange {
  @State radius: number = 0;

  build() {
    Column() {

      Image($r('app.media.background')) // 可根据具体场景替换为可用资源
        .width(100)
        .borderRadius(this.radius)
        .clip(true) // 裁剪超出Image组件的图片
      Column() {
        Text(this.radius + 'PX')
          .fontColor('#007AFF')
        Slider({
          min: 0,
          max: 60,
          style: SliderStyle.OutSet,
          value: $$this.radius // 双向绑定
        })
          .blockSize({ width: 20, height: 20 })
          .trackColor('#E5E5EA')
          .selectedColor('#007AFF')
          .trackThickness(6)
          .width('100%')
          .margin({
            top: 7,
            bottom: 13
          })
      }
    }
    .padding(50)
    .width('100%')
    .height('100%')
  }
}
```
