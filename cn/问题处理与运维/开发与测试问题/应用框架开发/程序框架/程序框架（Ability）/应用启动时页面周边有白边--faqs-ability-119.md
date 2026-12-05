---
title: "应用启动时页面周边有白边"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-119
fileName: faqs-ability-119
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:36"
---
# 应用启动时页面周边有白边

#### 问题现象

应用启动时动效异常，启动图片未铺满屏幕，周边有空白。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/eEkPAfYKSya3JUJvNdPbyQ/zh-cn_image_0000002628789130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4A386BF032DB0A38547A4029B2208F09FE1F1160D5E28D5EE6EEB0A60E49CA1)

#### 背景知识

- abilities标签：描述UIAbility组件的配置信息，标签值为数组类型，该标签下的配置只对当前UIAbility生效。
- startWindowIcon标识当前UIAbility组件启动页面图标资源文件。目前startWindowIcon的大小是放多大画多大，没有能力根据设备屏幕或窗口大小自适应调整。

#### 问题定位

1. 根据entry\src\main\module.json5配置文件中startWindowIcon设置的图片资源，查看该图片资源的大小。
  ```
  {
    "abilities": [{
      "name": "EntryAbility",
      "srcEntry": "./ets/entryability/EntryAbility.ets",
      "launchType":"singleton",
      "description": "$string:description_main_ability",
      "icon": "$media:layered_image",
      "label": "Login",
      "startWindow": "$profile:start_window",
      "startWindowIcon": "$media:startWindow",
      "startWindowBackground": "$color:red",
      "process": ":processTag"
    }]
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/OpcoYTVSTMWfO-D333TyIA/zh-cn_image_0000002658988441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=A64AB5118E7E4E951598567A3146CC6DC690A436224F4B296A639851E8F31777)
2. 在系统设置中查看屏幕的尺寸，启动页图片的大小与屏幕尺寸不一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/hwxCcUeoTQWOzMwWVE-wlw/zh-cn_image_0000002628629220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF8A26B85CFCAD0A6E2B3114CA2A3E616012FD216B927BE552092C8A68EB627F)

#### 分析结论

启动页图片的大小与设备分辨率不一致，导致应用启动动画周边有空白。

#### 修改建议

- 更换启动页图片为与屏幕宽高一致的图片。
- 开发一个自定义的启动页的方式来实现自定义启动图，而不是只在module.json5配置文件中通过startWindowIcon字段设置启动图。
  ```
  @Entry
  @Component
  struct Index {
    pageInfos: NavPathStack = new NavPathStack();
  
    aboutToAppear(): void {
      this.pageInfos.pushPath({ name: 'Splash' }); // 跳转到启动页
    }
  
    build() {
      Navigation(this.pageInfos) {
        Stack() {
          Text('Hello World')
            .fontSize(20)
            .fontWeight(FontWeight.Bold);
        }
        .height('100%')
        .width('100%');
      }
      .hideTitleBar(true)
      .height('100%')
      .width('100%')
      .mode(NavigationMode.Stack);
    }
  }
  ```
  src/main/ets/pages/Splash.ets：
  ```
  import { window } from '@kit.ArkUI';
  import { common } from '@kit.AbilityKit';
  
  @Builder
  export function SplashBuilder() {
    Splash();
  }
  
  @Entry
  @Component
  export struct Splash {
    pageInfos: NavPathStack = new NavPathStack();
  
    setFull(isFull: boolean) {
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((windowClass) => {
        windowClass.setWindowLayoutFullScreen(isFull); // 启动页全屏显示
        let systemBarPropertiesFull: window.SystemBarProperties = {
          statusBarColor: '#00000000',
          statusBarContentColor: '#ffffff'
        };
        let systemBarPropertiesOut: window.SystemBarProperties = {
          statusBarColor: '#ffffff',
          statusBarContentColor: '#000000'
        };
        windowClass.setWindowSystemBarProperties(isFull ? systemBarPropertiesFull : systemBarPropertiesOut);
      });
    }
  
    build() {
      NavDestination() {
        Stack() {
          Image($r('app.media.startWindow')) // $r('app.media.startIcon')需要替换为开发者需要的图片资源文件
            .width('100%')
            .height('100%')
            .syncLoad(true); // 设置图片为同步加载
  
          Column()
            .width('100%')
            .height('123px')
            .linearGradient({
              angle: 0,
              colors: [[0x11000000, 0.0], [0x00000000, 1.0]]
            })
            .position({ y: 0 });
        }
        .height('100%')
        .width('100%');
      }
      .onBackPressed(() => {
        this.pageInfos.pop(); // 弹出路由栈栈顶元素
        return true;
      })
      .onDisAppear(() => {
        this.setFull(false);
      })
      .onReady((navContext: NavDestinationContext) => {
        this.pageInfos = navContext.pathStack;
        this.setFull(true);
        setTimeout(() => {
          this.pageInfos.pop();
        }, 2000);
      })
      .hideTitleBar(true)
      .systemTransition(NavigationSystemTransitionType.NONE)
      .height('100%')
      .width('100%')
      .backgroundColor(Color.White);
    }
  }
  ```
  src/main/resources/base/profile/router_map.json：
  ```
  {
    "routerMap": [
      {
        "name": "Splash",
        "pageSourceFile": "src/main/ets/pages/Splash.ets",
        "buildFunction": "SplashBuilder"
      }
    ]
  }
  ```
  src/main/module.json5文件中需添加"routerMap": "$profile:router_map"。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/El6Q2QwrRYSt5LBNOCiIjg/zh-cn_image_0000002658868495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD13CBE3BE719C286B198C90254BB6501740234ADC5DBC93D54DF4E0C3AC772F)
