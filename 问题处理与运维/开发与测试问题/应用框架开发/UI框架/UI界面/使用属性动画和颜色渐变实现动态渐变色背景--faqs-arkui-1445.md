---
title: "使用属性动画和颜色渐变实现动态渐变色背景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1445
fileName: faqs-arkui-1445
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:18"
---
# 使用属性动画和颜色渐变实现动态渐变色背景

#### 问题现象

如何在HarmonyOS侧使用属性动画和颜色渐变实现动态渐变色背景？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/vDIPJ5b1R9G7KCASYRvmKQ/zh-cn_image_0000002658843527.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121429Z&HW-CC-Expire=31536000000&HW-CC-Sign=19047D3DCFF1707D1086A0A5DBDC2C8F3A5A9B77A858B6597D062CB67F27B8BC)

#### 背景知识

动态背景主要由渐变色彩和动画来进行组合实现，linearGradient设计背景颜色，animateTo用来实现背景变化的动画效果。

- 使用显式动画 (animateTo)来实现颜色变化效果。
- 使用linearGradient来设计整体背景颜色的渐变效果。

#### 解决方案

- 实现思路
  - 使用linearGradient定义渐变色数组。
  - 定义animateTo属性动画方法并设置合理的动画持续时间。
  - 使用定时器合理切换不同的渐变色数组，实现动画变化效果。
  - 使用Stack堆叠组件将实现的动态效果设置背景。
- 完整示例参考如下：
  ```
  import { window } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct LinearGradientBackgroundSample {
    @State bgPositionX: number = 0;
    @State gradientAngle: number = 135;
    @State currentColorIndex: number = 0;
    // 渐变色组（包含多个颜色方案）
    colorSchemes: Array<Array<[ResourceColor, number]>> = [
      [
        ['#e0f7ff', 0.0],
        ['#d9e5ff', 0.2],
        ['#e6e0ff', 0.4],
        ['#ffebfa', 0.8],
        ['#e0f7ff', 1.0]
      ],
      [
        ['#fff3e6', 0.0],
        ['#ffe6f0', 0.4],
        ['#e6ecff', 0.8],
        ['#f0fff4', 1.0]
      ],
    ];
  
    aboutToAppear() {
      this.startComplexAnimation();
    }
  
    onPageShow(): void {
      window.getLastWindow(this.getUIContext().getHostContext(), (_err, win) => {
        win.setWindowLayoutFullScreen(true);
      });
    }
  
    onPageHide(): void {
      window.getLastWindow(this.getUIContext().getHostContext(), (_err, win) => {
        win.setWindowLayoutFullScreen(false);
      });
    }
  
    startComplexAnimation() {
      // 背景滑动动画
      const animateSlide = () => {
        this.getUIContext().animateTo({
          duration: 15000,
          curve: Curve.EaseInOut
        }, () => {
          this.bgPositionX = 100;
        });
  
        this.getUIContext().animateTo({
          duration: 15000,
          delay: 15000,
          curve: Curve.EaseInOut
        }, () => {
          this.bgPositionX = 0;
        });
      };
  
      // 渐变角度动画
      const animateRotation = () => {
        this.getUIContext().animateTo({
          duration: 20000,
          curve: Curve.Linear
        }, () => {
          this.gradientAngle = 495;
        });
  
        this.getUIContext().animateTo({
          duration: 3000, // 动画时长
          delay: 1000,
          curve: Curve.Linear,
        }, () => {
          this.gradientAngle = 135;
        });
      };
  
      // 颜色方案切换
      setInterval(() => {
        this.currentColorIndex = (this.currentColorIndex + 1) % this.colorSchemes.length;
      }, 3000);
  
      // 启动复合动画
      animateSlide();
      animateRotation();
    }
  
    build() {
      Stack() {
        Column()
          .width('100%')
          .height('100%')
          .linearGradient({
            angle: this.gradientAngle,
            direction: GradientDirection.LeftTop,
            colors: this.colorSchemes[this.currentColorIndex],
            repeating: true
          })
          .backgroundImageSize(400) // 设置背景图尺寸
          .backgroundImagePosition({ x: `${this.bgPositionX}%`, y: '50%' }) // 设置背景图位置
          .transition({ type: TransitionType.All })
          .animation({ duration: 1000 })
  
        Column() {
          Text('动态渐变背景')
            .fontSize(24)
            .fontColor(Color.Black)
        }
        .alignItems(HorizontalAlign.Center)
        .justifyContent(FlexAlign.Center)
      }
      .onClick(() => {
        // 点击切换颜色方案
        this.currentColorIndex = (this.currentColorIndex + 1) % this.colorSchemes.length;
      })
    }
  }
  ```
