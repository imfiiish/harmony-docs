---
title: "如何实现旋转共享元素转场"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-991
fileName: faqs-arkui-991
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:28"
---
# 如何实现旋转共享元素转场

#### 问题现象

利用共享元素转场实现页面跳转，跳转前页面是竖向展示，跳转后页面是横向展示，如何实现该场景？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/dn4uuVtbSmuIGMuo04yY7Q/zh-cn_image_0000002628561716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121430Z&HW-CC-Expire=31536000000&HW-CC-Sign=4741497839E405A419A45503CA208BDC418665A39851AAF41E2D7BE90157168B)

#### 背景知识

- 组件内隐式共享元素转场 (geometryTransition)：在视图切换过程中提供丝滑的上下文传承过渡。
- rotate：设置组件旋转。
- animateTo：提供animateTo接口来指定由于闭包代码导致的状态变化插入过渡动效。

#### 解决方案

在NavDestination子页面中实现该共享元素转场场景，步骤如下：

1. 定义页面路由关系，在页面加载时切换到页面B。
  ```
  aboutToAppear(): void {
    this.navPathStack.replacePath({ name: 'nextA' }, false);
  }
  
  @Builder
  navPathMapBuilder(name: string) {
    if (name === 'nextA') {
      NextA();
    } else if (name === 'nextB') {
      NextB();
    }
  }
  
  build() {
    Navigation(this.navPathStack)
      .navDestination(this.navPathMapBuilder)
      .hideNavBar(true);
  }
  ```
2. 在页面B和页面C上都绑定geometryTransition属性。
  ```
  .geometryTransition('sharedId')
  ```
3. 在页面跳转时增加显示动画效果。
  ```
  .onClick(() => {
    this.getUIContext().animateTo({ duration: 1000 }, () => {
      this.navPathStack.pushPath({ name: 'nextB' }, false);
    });
  });
  ```
4. 在页面返回时拦截onBackPressed方法增加显示动画效果。
  ```
  .onBackPressed(() => {
    this.getUIContext().animateTo({ duration: 1000 }, () => {
      this.navPathStack.pop(false);
    });
    return true;
  });
  ```

完整示例参考如下：

```
@Entry
@Component
struct RotateGeometryTransition {
  @Provide('navPS') navPathStack: NavPathStack = new NavPathStack();

  aboutToAppear(): void {
    this.navPathStack.replacePath({ name: 'nextA' }, false);
  }

  @Builder
  navPathMapBuilder(name: string) {
    if (name === 'nextA') {
      NextA();
    } else if (name === 'nextB') {
      NextB();
    }
  }

  build() {
    Navigation(this.navPathStack)
      .navDestination(this.navPathMapBuilder)
      .hideNavBar(true);
  }
}

@Component
struct NextA {
  @Consume('navPS') navPathStack: NavPathStack;

  build() {
    NavDestination() {
      Column() {
        Row() {
          Text('hello world').fontSize(16);
        }
        .width('100%')
        .height(200)
        .justifyContent(FlexAlign.Center)
        .backgroundColor(Color.Gray)
        .geometryTransition('sharedId')
        .onClick(() => {
          this.getUIContext().animateTo({ duration: 1000 }, () => {
            this.navPathStack.pushPath({ name: 'nextB' }, false);
          });
        });
      }
      .width('100%')
      .height('100%');
    }
    .title('Next A');
  }
}

@Component
struct NextB {
  @Consume('navPS') navPathStack: NavPathStack;

  build() {
    NavDestination() {
      Column() {
        Row() {
          Row() {
            Text('hello world !!!').fontSize(32);
          }.rotate({ angle: 90 })
          .width('100%')
          .height('100%');
        }
        .width('100%')
        .height('100%')
        .justifyContent(FlexAlign.Center)
        .backgroundColor(Color.Gray)
        .geometryTransition('sharedId')
        .onClick(() => {
          this.getUIContext().animateTo({ duration: 1000 }, () => {
            this.navPathStack.pop(false);
          });
        });
      }
      .width('100%')
      .height('100%');
    }
    .title('Next B')
    .onBackPressed(() => {
      this.getUIContext().animateTo({ duration: 1000 }, () => {
        this.navPathStack.pop(false);
      });
      return true;
    });
  }
}
```
