---
title: "移除bindPopup弹窗的阴影效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1216
fileName: faqs-arkui-1216
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:54"
---
# 移除bindPopup弹窗的阴影效果

#### 问题现象

如何移除bindPopup弹窗的阴影效果？

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/LTR43xnqQImAgtowSmamfg/zh-cn_image_0000002628753486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FAAED7D67396343D01DADAFE881074741B30BDF1D0CE4F6282EB8D366FA3A3C)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-Cwda_2mSlyqkUptYr2hDQ/zh-cn_image_0000002658952799.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDCBA07A6686040318DE2ED90DEBDBE35A84D8EAEC9600D9DE0958FDEB15B81E)

#### 背景知识

- ShadowOptions：阴影属性集合，用于设置阴影的模糊半径、阴影的颜色、X轴和Y轴的偏移量。
- 阴影效果：阴影接口shadow可以为当前组件添加阴影效果。

#### 解决方案

通过配置ShadowOptions实现阴影效果的灵活控制。在ShadowOptions模式中，当满足radius设置为0时，即可实现无阴影效果。

```
@Entry
@Component
struct PopupExample {
  @State customPopup: boolean = false;

  build() {
    Column({ space: 100 }) {
      Button('popup')
        .margin({ top: 50 })
        .onClick(() => {
          this.customPopup = !this.customPopup;
        })
        .bindPopup(this.customPopup, {
          message: 'this is a popup',
          arrowHeight: 20,
          arrowWidth: 20,
          radius: 20,
          shadow: {
            radius: 0
          },
        });
    }
    .width('100%');
  }
}
```
