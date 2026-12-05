---
title: "Tab组件内Navigation跳转，TabBar导航栏隐藏失败如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-904
fileName: faqs-arkui-904
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:00"
---
# Tab组件内Navigation跳转，TabBar导航栏隐藏失败如何解决

#### 问题现象

在“我的”页面点击“跳转设置页”按钮跳转到设置页面，底部的TabBar导航栏仍然存在。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/byVzUIx4R-Wd1O_6LmaDvA/zh-cn_image_0000002658918977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C2484A49442D1D9F583B88FBEA928D7863608B6FCE2D1D066B0592ED6CB265F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/2uh3MueAQDi6amfVNwfA8w/zh-cn_image_0000002628399756.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CFF5F14A50DD844B4CC11577652FDD13D7BF92E92462175CE01B0E0F7CDF106)

主页面有“首页”、“我的”两个Tab页面，部分代码如下：

```
@Entry
@Component
struct TabsNavPage {
  build() {
    Tabs() {
      TabContent() {
        MinePage()
      }
      .tabBar(BottomTabBarStyle.of($r('sys.media.ohos_app_icon'), '我的'))

      TabContent() {
        Text('首页')
      }
      .tabBar(BottomTabBarStyle.of($r('sys.media.ohos_app_icon'), '首页'))
    }
    .barPosition(BarPosition.End)
  }
}

@Component
struct MinePage {
  @Provide('pathStack') pathStack: NavPathStack = new NavPathStack();

  @Builder
  PagesMap(name: string) {
    if (name === 'Settings') {
      Settings();
    }
  }

  build() {
    Navigation(this.pathStack) {
      Row(){
        Column() {
          Button('跳转设置页')
            .onClick(() => {
              this.pathStack.pushPathByName('Settings', null);
            })
        }
      }
    }
    .hideTitleBar(true)
    .navDestination(this.PagesMap)
  }
}

@Component
struct Settings {
  @Consume('pathStack') pathStack: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Button('返回')
        .onClick(() => {
          this.pathStack.pop();
        });
    }.title('设置')
  }
}
```

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/fx0FehJRTkWJV4K0sp_zRQ/zh-cn_image_0000002658799025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121427Z&HW-CC-Expire=31536000000&HW-CC-Sign=14C4255E827BF9BCECBAD2A18CC27491DD13C733A8DF507813FE9A3AD9470F2F)

#### 背景知识

- Navigation组件是路由导航的根视图容器，一般作为Page页面的根容器使用，其内部默认包含了标题栏、内容区和工具栏，其中内容区默认首页显示导航内容（Navigation的子组件）或非首页显示（NavDestination的子组件），首页和非首页通过路由进行切换。
- @Provide装饰器和@Consume装饰器：应用于与后代组件的双向数据同步、状态数据在多个层级之间传递的场景。

#### 解决方案

问题现象中是用Tab组件包裹Navigation组件，跳转Navigation子组件并不会影响到外层的Tab组件。

将Navigation组件作为根容器包括Tab组件，为保证子组件都共享一个NavPathStack实例，可以使用@Provide和@Consume装饰器将导航控制器对象[NavPathStack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10)传递给Tabs内的子组件使用。

```
@Entry
@Component
struct TabsNavPage {
  // 使用@Provide将路由栈对象传递给TabContent内的组件
  @Provide('pathStack') pathStack: NavPathStack = new NavPathStack();

  @Builder
  PagesMap(name: string) {
    if (name === 'Settings') {
      Settings();
    }
  }

  build() {
    // 使用Navigation包裹Tabs，Tabs子页使用同一个路由栈对象
    Navigation(this.pathStack) {
      Tabs() {
        TabContent() {
          MinePage();
        }
        .tabBar(BottomTabBarStyle.of($r('sys.media.ohos_app_icon'), '我的'))

        TabContent() {
          Text('首页').fontColor('40fp');
        }
        .tabBar(BottomTabBarStyle.of($r('sys.media.ohos_app_icon'), '首页'))
      }
      .barPosition(BarPosition.End);
    }
    .hideTitleBar(true)
    .navDestination(this.PagesMap)
  }
}

@Component
struct MinePage {
  // 获取Navigation的路由栈对象
  @Consume('pathStack') pathStack: NavPathStack;

  build() {
    Column() {
      Button('跳转设置页')
        .onClick(() => {
          this.pathStack.pushPathByName('Settings', null);
        });
    };
  }
}

@Component
struct Settings {
  @Consume('pathStack') pathStack: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Button('返回')
        .onClick(() => {
          this.pathStack.pop();
        });
    }.title('设置')
  }
}
```
