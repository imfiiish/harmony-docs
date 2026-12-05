---
title: "NavPathStack跳转不存在页面时重定向"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1406
fileName: faqs-arkui-1406
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:58"
---
# NavPathStack跳转不存在页面时重定向

#### 问题现象

NavPathStack跳转不存在的页面如何能拦截，然后重定向到一个“敬请期待”自定义页面？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/PdaqSjkjS921tGxGFWci0Q/zh-cn_image_0000002628603240.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9D088C02FABFB43F058D8B1677B81514F72B03AADADF632403863652A401AD6)

#### 背景知识

[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件是路由导航的根视图容器，一般作为Page页面的根容器使用。[NavPathStack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10)是Navigation路由栈，可以通过多种方法跳转至指定的NavDestination页面。

- pushPath、pushPathByName为同步跳转页面的方法，跳转不存在页面时不会抛出异常，显示空白页面。
- pushDestination、pushDestinationByName为异步跳转页面的方法，跳转不存在页面时会抛出异常。

#### 解决方案

使用pushDestination、pushDestinationByName方法进行页面跳转，捕捉跳转的回调结果，若跳转错误则重定向至指定页面。

```
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct NavPathStackDemo {
  navPathStack: NavPathStack = new NavPathStack();

  @Builder
  pageMap(name: string) {
    if (name === 'ErrorPage') {
      ErrorPage();
    }
  }

  build() {
    Navigation(this.navPathStack) {
      Button('跳转不存在页面')
        .fontSize('20fp')
        .margin({ top: '50vp' })
        .onClick(() => {
          // 跳转xxx页面，此页面不存在
          this.navPathStack.pushDestination({ name: 'xxx' }).catch((result: BusinessError) => {
            console.info(`${result.code} ${result.name} ${result.message}`);
            this.navPathStack.pushPathByName('ErrorPage', null, false); // 跳转失败重定向
          });
        });
    }
    .navDestination(this.pageMap)
    .height('100%')
    .width('100%');
  }
}

@Component
struct ErrorPage {
  build() {
    NavDestination() {
      Text('敬请期待')
        .fontSize('50fp')
        .margin({ top: '50vp' });
    }.height('100%').width('100%');
  }
}
```
