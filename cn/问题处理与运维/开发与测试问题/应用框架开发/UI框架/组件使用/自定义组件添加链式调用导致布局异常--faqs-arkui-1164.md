---
title: "自定义组件添加链式调用导致布局异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1164
fileName: faqs-arkui-1164
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:50"
---
# 自定义组件添加链式调用导致布局异常

#### 问题现象

在使用自定义组件时，发现设置背景色的自定义组件与无背景色的自定义组件在布局定位上存在偏差，导致组件显示位置不一致。

问题代码示例参考如下：

```
@Entry
@Component
struct Index {
  build() {
    Stack({ alignContent: Alignment.Center }) {
      ChildComponent({
        x: 0,
        y: 0,
        pointColor: '#0A59F7'
      })
        .backgroundColor('#c7c7cc'); // 是否设置背景色
    }
    .width('100%')
    .height('100%')
    .backgroundColor('#eeee')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
  }
}

@Component
struct ChildComponent {
  @Prop x: number;
  @Prop y: number;
  @Prop pointColor: string;

  build() {
    Stack({ alignContent: Alignment.Center }) {
      Circle()
        .width(100)
        .height(100)
        .fill(this.pointColor);
    }
    .width(100)
    .height(100)
    .position({ x: this.x, y: this.y });
  }
}
```

添加背景色：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/1ycJEfRhRDyd2o_2rNdkug/zh-cn_image_0000002658929085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C84D082A27E121542C84EEF86874A7BE0A28F5971F488720C2EABEBE2C8DB25)

不添加背景色：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/NsZLT4yDSQiOJSBHUMeAvA/zh-cn_image_0000002658809135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=6352AD4EDC83912F7FEDC572D7ECA84797D2C2DDA1CC5A8D517FF43BFACB0C03)

#### 背景知识

ArkUI给[自定义组件设置样式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components#自定义组件通用样式)时，相当于给ChildComponent套了一个不可见的容器组件，这些样式是设置在容器组件上，而非直接设置给ChildComponent的Stack组件。

#### 问题定位

打开DevEco Studio中的ArkUI Inspector工具，对比设置背景色与无背景色的自定义子组件的节点树。发现设置背景色的自定义子组件外层嵌套了一层容器组件。左图设置背景色，右图无背景色。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/C0UdZwuoQmuPmpwFZWyE-w/zh-cn_image_0000002628569774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=196C23AA7A8649C91F45CE72C4A4C9781184EE728DB6088A40F8A221207D6571) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/MaSWuKhUQ9eQBN14Gap5Hg/zh-cn_image_0000002628409870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=51205D4937DD775D52B708FC2C1183F390168705FE88844C90C4D2F5B84C88FF)

#### 分析结论

ArkUI给自定义组件设置样式时，会给子组件嵌套一个不可见的容器组件，这些样式是设置在容器组件上，导致自定义组件在布局定位上存在偏差。

#### 修改建议

将width和height设置为auto表示尺寸会自动适应子组件。建议将自定义组件的宽高设置为auto，以实现灵活的自适应布局。若需要给自定义组件设置背景色，建议在封装自定义组件时添加背景色，使背景色跟随子组件。

```
@Entry
@Component
struct CustomCompLayoutStyle {
  build() {
    Stack({ alignContent: Alignment.Center }) {
      ChildComponent({
        x: 0,
        y: 0,
        pointColor: '#0A59F7',
        bgcolor: '#c7c7cc' // 建议在封装自定义组件时设置背景色
      })
        .height('auto')
        .width('auto');
    }
    .width('100%')
    .height('100%')
    .backgroundColor('#F1F3F5')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
  }
}

@Component
struct ChildComponent {
  @Prop x: number;
  @Prop y: number;
  @Prop w: number = 100;
  @Prop h: number = 100;
  @Prop pointColor: string;
  @Prop bgcolor: ResourceColor = Color.Transparent;

  build() {
    Stack({ alignContent: Alignment.Center }) {
      Circle()
        .width(this.w)
        .height(this.h)
        .fill(this.pointColor);
    }
    .width(this.w)
    .height(this.h)
    .position({ x: this.x, y: this.y })
    .backgroundColor(this.bgcolor); // 封装组件时添加背景色
  }
}
```
