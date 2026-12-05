---
title: "对象引用错误导致UI无法刷新"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-516
fileName: faqs-arkui-516
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:08"
---
# 对象引用错误导致UI无法刷新

#### 问题现象

在onTouchDown方法中改变状态变量的值后无法引起UI刷新，代码和运行效果如下：

```
@Component
struct ContainerView {
  @BuilderParam child: () => void
  onTouchDown = () => {
  } 
  onTouchUp = () => {
  }

  build() {
    Column() {
      Button('长按按钮')
        .onTouch((event) => {
          if (event.type === TouchType.Down) {
            this.onTouchDown()
          } else if (event.type === TouchType.Up) {
            this.onTouchUp()
          }
        })
      this.child()
    }
  }
}

@Entry
@Component
struct MainPage {
  @State title: string = '未点击'

  build() {
    Column() {
      ContainerView(
        {
          onTouchDown: this.onTouchDown,
          onTouchUp: () => {
            this.title = 'onTouchUp'
          }
        }
      ) {
        Text(this.title)
          .fontSize(20)
      }
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
    .justifyContent(FlexAlign.Center)
  }

  onTouchDown() {
    this.title = 'onTouchDown'
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/qg9MPTn9RsmJi0uEQBqZ0g/zh-cn_image_0000002628391164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=132422DDF611F24AEE097E4CFEA9268669304538D9E32EFC50BEB15A9A02D70D)

#### 背景知识

- this是HarmonyOS中的一个关键字，代表当前对象的上下文，它指向调用该函数的对象。
- bind方法允许明确设置函数运行时的this值。当this的指向不符合预期时，可以使用bind将this设置为指定的值。

#### 问题定位

1. 当直接使用this.onTouchDown时，此时this指针指向的是子组件ContainerView，实际调用的是该组件的onTouchDown空方法。
2. 使用官网提供的适配方案，即利用lambda函数形式，参考链接如下：bind适配指导案例。

#### 分析结论

this所指向的对象错误，实际需要调用的方法没有被调用。

#### 修改建议

修改onTouchDown函数，具体代码和运行效果如下：

```
@Component
struct ContainerView {
  @BuilderParam child: () => void;
  // 实际调用的onTouchDown方法
  onTouchDown = () => {
  };
  onTouchUp = () => {
  };

  build() {
    Column() {
      Button('长按按钮')
        .onTouch((event) => {
          if (event.type === TouchType.Down) {
            this.onTouchDown();
          } else if (event.type === TouchType.Up) {
            this.onTouchUp();
          }
        });
      this.child();
    };
  }
}

@Entry
@Component
struct TouchDownCustom {
  @State title: string = '未点击';

  build() {
    Column() {
      ContainerView(
        {
          // 修改后的代码
          onTouchDown: (): void => this.onTouchDown(),
          onTouchUp: () => {
            this.title = 'onTouchUp';
          }
        }
      ) {
        Text(this.title)
          .fontSize(20);
      };
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
    .justifyContent(FlexAlign.Center);
  }

  onTouchDown() {
    this.title = 'onTouchDown';
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/TnNhfZo9THq61BCh65QuOQ/zh-cn_image_0000002658790415.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=8857D64425C61B23C5F628D1FD55799EBEEC069118420C0595AC5141CB417163)

#### 常见FAQ

Q：为什么在HarmonyOS开发者文档中没有找到bind关键字的详细说明？

A：ArkTS是一种面向HarmonyOS的开发语言，它基于TypeScript扩展而来，专为HarmonyOS的分布式特性和高性能需求进行了优化，可以在TypeScript相关文档中找到bind方法的详细使用说明。
