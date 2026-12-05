---
title: "Swiper组件被遮挡，导致点击事件不生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1308
fileName: faqs-arkui-1308
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:02"
---
# Swiper组件被遮挡，导致点击事件不生效

#### 问题现象

Swiper组件的点击事件不生效，应该如何处理？

问题代码示例参考如下：

```
import { PromptAction } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local message: string = 'Hello World';
  swiperController: SwiperController = new SwiperController();
  imaglist: string[] = [
    'www.example.com',
    'www.example.com',
    'www.example.com',
    'www.example.com'
  ]
  promptAction: PromptAction = this.getUIContext().getPromptAction();
  build() {
    RelativeContainer() {
      Swiper(this.swiperController) {
        ForEach(this.imaglist, (imagurl: string, index: number) => {
          Image(imagurl)
            .width('100%')
            .height(300)
            .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
            .onClick(() => {
              this.promptAction.showToast({
                message: '第' + index + '张',
                duration: 1500,
                bottom: "center",
              })
            })
        })
      }
      .id("swiper")
      .clip(false)
      .autoPlay(true)
      .height(280)

      Column() {
        Text(this.message)
          .id('HelloWorld')
          .fontSize($r('app.float.page_text_font_size'))
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            this.message = 'Welcome';
            this.promptAction.showToast({
              message: '轮播图无法点击\n错误示范',
              duration: 1500,
              bottom: "center",
            })
          })
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
    .height('100%')
    .width('100%')
  }
}
```

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/4W-hubUsQ2WDPCpV3uZyVA/zh-cn_image_0000002658958241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=983F3414DE49617A55D0A9E5D0803C476F6FB100DA09422C59EDD52179A903AF)

#### 背景知识

- Swiper是滑块视图容器，提供子组件滑动轮播显示的能力。
- 点击事件是组件的通用事件。

#### 问题定位

- 调试业务代码，确认点击事件是否触发。
- 通过ArkUIInspector查看页面布局是否存在问题（例如组件遮挡）导致点击事件未响应。

#### 分析结论

Column组件遮挡Swiper组件，导致Swiper组件无法响应点击事件。

#### 修改建议

- 方案一：若业务上要求UI界面如此，那么可以参考如何隔离触摸事件（设置hitTestBehavior为HitTestMode.Transparent或HitTestMode.None）来实现Swiper点击事件的响应。
  ```
  import { PromptAction } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @ComponentV2
  struct Index {
    message: string = 'Hello World';
    swiperController: SwiperController = new SwiperController();
    // www.example.com仅做示例，需要替换为有效的图片url/resource
    imageList: string[] = [
      'www.example.com',
      'www.example.com',
      'www.example.com'
    ];
    promptAction: PromptAction = this.getUIContext().getPromptAction();
  
    build() {
      RelativeContainer() {
        // swiper component
        Swiper(this.swiperController) {
          ForEach(this.imageList, (imageUrl: string, index: number) => {
            Image(imageUrl)
              .width('100%')
              .height(300)
              .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
              .onClick(() => {
                try {
                  this.promptAction.showToast({
                    message: '第' + index + '张',
                    duration: 1500,
                    bottom: 'center',
                  });
                } catch (error) {
                  let message = (error as BusinessError).message;
                  let code = (error as BusinessError).code;
                  console.error(`showToast args error code is ${code}, message is ${message}`);
                }
              });
          });
        }
        .id('swiper')
        .clip(false)
        .autoPlay(true)
        .height(280);
  
        Column() {
          Text(this.message)
            .id('HelloWorld')
            .fontSize($r('app.float.page_text_font_size'))
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              this.message = 'Welcome';
              try {
                this.promptAction.showToast({
                  message: '轮播图无法点击\n错误示范',
                  duration: 1500,
                  bottom: 'center',
                });
              } catch (error) {
                let message = (error as BusinessError).message;
                let code = (error as BusinessError).code;
                console.error(`showToast args error code is ${code}, message is ${message}`);
              }
            });
        }
        .hitTestBehavior(HitTestMode.Transparent)
        .width('100%')
        .height('100%')
        .justifyContent(FlexAlign.Center);
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/I42dIuU7Q3qemPOLWTEYHw/zh-cn_image_0000002658838293.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C99E36F7AC77A18B138A3DCA501C8A9CBBB07AA86564320BCE0C288F57129EE)
- 方案二：调整页面UI布局，使得Swiper组件上方无任何组件遮挡。
  ```
  import { PromptAction } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @ComponentV2
  struct Index {
    @Local message: string = 'Hello World';
    swiperController: SwiperController = new SwiperController();
    // www.example.com仅做示例，需要替换为有效的图片url/resource
    imageList: string[] = [
      'www.example.com',
      'www.example.com',
      'www.example.com'
    ];
    promptAction: PromptAction = this.getUIContext().getPromptAction();
  
    build() {
      RelativeContainer() {
        Swiper(this.swiperController) {
          ForEach(this.imageList, (imageUrl: string, index: number) => {
            Image(imageUrl)
              .width('100%')
              .height(300)
              .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
              .onClick(() => {
                try {
                  this.promptAction.showToast({
                    message: `第${index}张`,
                    duration: 1500,
                    bottom: 'center',
                  });
                } catch (error) {
                  let message = (error as BusinessError).message;
                  let code = (error as BusinessError).code;
                  console.error(`showToast args error code is ${code}, message is ${message}`);
                }
              });
          });
        }
        .id('swiper')
        .clip(false)
        .autoPlay(true)
        .height(280);
  
        Column() {
          Text(this.message)
            .id('HelloWorld')
            .fontSize($r('app.float.page_text_font_size'))
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              this.message = 'Welcome';
              try {
                this.promptAction.showToast({
                  message: '轮播图无法点击\n错误示范',
                  duration: 1500,
                  bottom: 'center',
                });
              } catch (error) {
                let message = (error as BusinessError).message;
                let code = (error as BusinessError).code;
                console.error(`showToast args error code is ${code}, message is ${message}`);
              }
            });
        }
        .alignRules({
          'top': { 'anchor': 'swiper', 'align': VerticalAlign.Bottom },
          'left': { 'anchor': 'swiper', 'align': HorizontalAlign.Start }
        })
        .width('100%')
        .height('100%')
        .justifyContent(FlexAlign.Center);
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/KwKy4nR4Q4yDPlNLIJ6AhA/zh-cn_image_0000002628599024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=9027B51ADB6A11C20CBEF5E31025FDFBF4AC572E8FC50F672C7B1FBFE18D998D)
