---
title: "如何解决单个状态变量绑定多个@Watch监听器时部分监听器失效的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1579
fileName: faqs-arkui-1579
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:26"
---
# 如何解决单个状态变量绑定多个@Watch监听器时部分监听器失效的问题

#### 问题现象

在HarmonyOS开发中，当一个状态变量@State绑定了两个@Watch监听器时，观察到其中一个监听器生效，而另一个监听器未生效。

问题代码示例参考如下：

```
@Entry
@Component
struct S20250403171354570182 {
  @State @Watch('change1') @Watch('change2') num: number = 0;

  // 监听不生效
  change1() {
    console.info('watch1 ');
  }

  // 监听生效
  change2() {
    console.info('watch2');
  }

  build() {
    RelativeContainer() {
      Text(this.num.toString())
        .id('HelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          this.num++;
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

change1()函数未执行，change2()函数被执行，问题现象如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/AcBDaqO4QjWUItAMN4bSyQ/zh-cn_image_0000002628770192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121423Z&HW-CC-Expire=31536000000&HW-CC-Sign=4884134DA2C643311D5417D5830DB53E4DB60F5D6C6F10B48F163FB070452654)

#### 解决方案

状态变量的变化无法被多个[@Watch](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-watch)监听器同时监听。因此，需要将所有需要在状态变量变化时执行的操作合并到一个@Watch回调方法中，删除多余的@Watch和回调方法。

#### 总结

多个@Watch不能用于一个状态变量，如果使用多个会导致后面的监听器覆盖前面，导致出现多余的代码。如果想要使用一个监听器监听多个变量可以使用状态管理V2中的[@Monitor](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-monitor)装饰器，其差异详见官方文档[@Monitor与@Watch对比](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-monitor#monitor与watch对比)。
