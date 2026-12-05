---
title: "页面跳转后弹窗不关闭问题定位"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-uimana-troubleshooting-0008
fileName: arkui-uimana-troubleshooting-0008
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面 > 故障排查"
updated: "2026-12-04 07:28:35"
---
# 页面跳转后弹窗不关闭问题定位

#### 问题现象

在页面中的自定义弹窗中点击按钮进行页面跳转，跳转完成后，自定义弹窗不关闭，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/thw4f3yuToyHiKcTRsBm-g/zh-cn_image_0000002797211317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=69F52C7F6D467E54924811D99ED7E017AAA822557906D5DD3982952F2A4EB418)

主页代码如下所示：

```
import { BusinessError } from '@kit.BasicServicesKit';

@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;

  build() {
    Column({ space: 5 }) {
      Text('这是自定义弹窗')
        .fontSize(30)
        .height(100);
      Button('跳转到其他页面').onClick(() => {
        this.getUIContext().getRouter()
          .pushUrl({
            url: 'pages/Page',
          })
          .then(() => {
            console.info('succeeded');
          })
          .catch((error: BusinessError) => {
            console.error(`pushUrl failed, code is ${error.code}, message is ${error.message}`);
          });
      });
    };
  }
}

@Entry
@Component
struct Index {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample(),
    autoCancel: true,
    alignment: DialogAlignment.Center,
    customStyle: false,
    width: 300,
    height: 200,
    backgroundColor: Color.White,
  });

  aboutToDisappear() {
    this.dialogController = null;
  }

  build() {
    Column() {
      Button('click me')
        .onClick(() => {
          this.dialogController?.open();
        }).backgroundColor('#0A59F7');
    }
    .width('100%')
    .margin({ top: 5 });
  }
}
```

#### 定位过程

ArkUI的弹出框默认设置为全局级别，弹窗节点作为页面根节点的子节点，显示层级高于应用中的所有路由/导航页面。当页面内进行路由跳转时，如果应用未主动调用close方法关闭弹出框，弹出框不会自动关闭，并且会在下一个跳转页面上继续显示。

#### 分析结论

在页面跳转时未给跳转按钮添加关闭弹窗的方法，也未尝试使用页面级弹出框。

#### 修改建议

方案一：在弹窗跳转之前调用[close](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-methods-custom-dialog-box#close)方法关闭弹窗。

- 使用router跳转页面：创建CustomDialogController自定义弹窗控制器。在pushUrl方法之前使用controller的close方法，关闭页面弹窗。修改代码如下：
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @CustomDialog
  struct CustomDialogExample {
    controller?: CustomDialogController;
  
    build() {
      Column({ space: 5 }) {
        Text('这是自定义弹窗')
          .fontSize(30)
          .height(100);
        Button('跳转到其他页面').onClick(() => {
          this.controller?.close();
          this.getUIContext()
            .getRouter()
            .pushUrl({
              url: 'pages/Page',
            })
            .then(() => {
              console.info('succeeded');
            })
            .catch((error: BusinessError) => {
              console.error(`pushUrl failed, code is ${error.code}, message is ${error.message}`);
            });
        });
      };
    }
  }
  
  @Entry
  @Component
  struct PageNavigationOne {
    dialogController: CustomDialogController | null = new CustomDialogController({
      builder: CustomDialogExample(),
      autoCancel: true,
      alignment: DialogAlignment.Center,
      customStyle: false,
      width: 300,
      height: 200,
      backgroundColor: Color.White,
    });
  
    aboutToDisappear() {
      this.dialogController = null;
    }
  
    build() {
      Column() {
        Button('click me')
          .onClick(() => {
            this.dialogController?.open();
          }).backgroundColor('#0A59F7');
      }
      .width('100%')
      .margin({ top: 5 });
    }
  }
  ```
  修改后的效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/WaCfYy3iSU275kU1bK2drQ/zh-cn_image_0000002768051332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=A54FDA102024FC96D4BFC2ADD589B74D3F9CB231ECE148A4B0BBA54DC373EE87)
- 在页面的生命周期回调函数onPageHide中添加关闭弹框逻辑可以实现弹窗自动关闭。
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @CustomDialog
  struct CustomDialogExample {
    controller: CustomDialogController = new CustomDialogController({
      builder: CustomDialogExample({}),
    });
  
    build() {
      Column() {
        Text('这是自定义弹窗')
          .fontSize(30)
          .height(100);
        Button('跳转到其他页面').onClick(() => {
          this.getUIContext()
            .getRouter()
            .pushUrl({
              url: 'pages/Page',
            })
            .then(() => {
              console.info('succeeded');
            })
            .catch((error: BusinessError) => {
              console.error(`pushUrl failed, code is ${error.code}, message is ${error.message}`);
            });
        });
      };
    }
  }
  
  @Entry
  @Component
  struct PageNavigationTwo {
    dialogController: CustomDialogController = new CustomDialogController({
      builder: CustomDialogExample(),
      autoCancel: true,
      alignment: DialogAlignment.Center,
      customStyle: false,
      width: 300,
      height: 200,
      backgroundColor: Color.White,
    });
  
    build() {
      Column() {
        Button('click me')
          .onClick(() => {
            this.dialogController.open();
          })
          .backgroundColor('#0A59F7');
      }.width('100%').margin({ top: 5 });
    }
  
    // 页面隐藏时关闭弹窗
    onPageHide(): void {
      this.dialogController?.close();
    }
  }
  ```
- 使用Navigation跳转页面：创建CustomDialogController自定义弹窗控制器。在pushPathByName之前使用controller的close方法，关闭页面弹窗。使用Navigation时需注意，将主页面而不是弹窗界面压栈。代码示例如下：
  主页面：
  ```
  @Builder
  export function MainPageBuilder() {
    PageNavigationThree();
  }
  
  @CustomDialog
  struct CustomDialogExample {
    @Consume pageInfos: NavPathStack;
    controller?: CustomDialogController;
  
    build() {
      Column({ space: 5 }) {
        Text('这是自定义弹窗')
          .fontSize(30)
          .height(100);
        Button('跳转到其他页面').onClick(() => {
          this.controller?.close();
          this.pageInfos.pushPathByName('Page', null);
        });
      };
    }
  }
  
  @Entry
  @Component
  struct PageNavigationThree {
    @Provide('pageInfos') pageInfos: NavPathStack = new NavPathStack();
    dialogController: CustomDialogController | null = new CustomDialogController({
      builder: CustomDialogExample(),
      autoCancel: true,
      alignment: DialogAlignment.Center,
      customStyle: false,
      width: 300,
      height: 200,
      backgroundColor: Color.White,
    });
  
    aboutToDisappear() {
      this.dialogController = null;
    }
  
    build() {
      Navigation(this.pageInfos) {
        Column() {
          Button('click me')
            .onClick(() => {
              this.dialogController?.open();
            }).backgroundColor('#0A59F7');
        }
        .width('100%')
        .margin({ top: 5 });
      };
    }
  }
  ```
  目标跳转页面：
  ```
  @Builder
  export function MainPageBuilder() {
    Page();
  }
  
  @Entry
  @Component
  struct Page {
    @State message: string = 'Hello World';
    pageInfos: NavPathStack = new NavPathStack();
  
    build() {
      NavDestination() {
        RelativeContainer() {
          Text(this.message)
            .id('PageHelloWorld')
            .fontSize($r('app.float.page_text_font_size'))
            .fontWeight(FontWeight.Bold)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            })
            .onClick(() => {
              this.message = 'Welcome';
            });
        }
        .height('100%')
        .width('100%');
      };
    }
  }
  ```
  在src/main目录下的module.json5配置文件中的module字段里配置"routerMap": "$profile:router_map"，并在src/main/resources/base/profile目录下新增router_map.json。router_map.json示例如下：
  ```
  {
    "routerMap": [
      {
        "name": "Page",
        "pageSourceFile": "src/main/ets/pages/Page.ets",
        "buildFunction": "MainPageBuilder",
        "data": {
          "description": "This is secondPage"
        }
      }
    ]
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/IKzSARzmR-elTPbjFAyEug/zh-cn_image_0000002768051342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=863BBD6EADE0689E0EC804C88406212834EB4EE9AAC8E0B8B9A7F4AB3BE38D58)

方案二：使用页面级弹出框。在弹出框的options入参中设置levelMode属性，值为LevelMode.EMBEDDED表示开启页面级弹出框能力，该方法仅支持API15及以上版本。目标跳转页面同方案一，主页面示例代码为：

```
import { BusinessError } from '@kit.BasicServicesKit';
import { ImmersiveMode, LevelMode } from '@kit.ArkUI';

@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;

  build() {
    Column({ space: 5 }) {
      Text('这是自定义弹窗')
        .fontSize(30)
        .height(100);
      Button('跳转到其他页面').onClick(() => {
        this.getUIContext()
          .getRouter()
          .pushUrl({
            url: 'pages/Page',
          })
          .then(() => {
            console.info('succeeded');
          })
          .catch((error: BusinessError) => {
            console.error(`pushUrl failed, code is ${error.code}, message is ${error.message}`);
          });
      });
    };
  }
}

@Entry
@Component
struct PageNavigationFour {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample(),
    autoCancel: true,
    alignment: DialogAlignment.Center,
    customStyle: false,
    width: 300,
    height: 200,
    backgroundColor: Color.White,
    levelMode: LevelMode.EMBEDDED, // 启用页面级弹出框
    immersiveMode: ImmersiveMode.EXTEND, // 设置页面级弹出框蒙层的显示模式
  });

  aboutToDisappear() {
    this.dialogController = null;
  }

  build() {
    Column() {
      Button('click me')
        .onClick(() => {
          this.dialogController?.open();
        }).backgroundColor('#0A59F7');
    }
    .width('100%')
    .margin({ top: 5 });
  }
}
```

效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/KRYaULboSLe3Ji6jOTxPEg/zh-cn_image_0000002797331343.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3A7DF3D637644EE19A41D43BE5998A6540E3531907B6CA2F34D7F8BB9EA00B7)

补充说明，使用Navigation跳转页面时，通过CustomDialogController配置LevelMode.EMBEDDED后，弹窗会挂载在Page根节点下，层级高于Navigation内所有NavDestination页面，路由跳转后弹窗仍然显示在最上层。此时需要通过[openCustomDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-uicontext-custom-dialog)接口打开弹窗，并配置LevelMode.EMBEDDED和levelUniqueId属性，将弹窗节点挂载到NavDestination下，实现页面级弹窗。

另外，[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-sheet-page)由isShow属性控制显示隐藏，路由跳转不会自动关闭，需要在跳转前将isShow置为false。CustomDialog默认是模态弹窗，有蒙层，蒙层下方控件不会被点击穿透；如果设置了isModal: false，外层页面可以继续交互。凡是弹窗或sheet内触发Navigation跳转，都应先关闭弹层，再做路由跳转。
