---
title: "ArkUI复杂嵌套对象属性更新失效问题定位"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-uimana-troubleshooting-0002
fileName: arkui-uimana-troubleshooting-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面 > 故障排查"
updated: "2026-10-27 03:21:49"
---
# ArkUI复杂嵌套对象属性更新失效问题定位

#### 问题现象

当页面数据使用的复杂嵌套类型时，涉及的不刷新的原因较多，应该如何排查复杂嵌套对象属性更新失效的问题？

#### 修改建议

针对以上排查的各步骤可能会出现的问题，对应的解决方案如下：

| 场景 | 违反的规则 | 解决方案 |
| --- | --- | --- |
| 场景一 | 违背装饰器作用规则第一点，未使用new创建可深度观测的嵌套对象，导致复杂嵌套对象不刷新。 | 方案一：使用new操作符创建。 |
| 方案二：使用makeV1Observed方法代替@Observed装饰器。 |  |  |
| 场景二 | 违背装饰器作用规则第二点和第三点，@Observed/@ObjectLink搭配使用不正确，导致复杂嵌套对象不刷新。 | 参考官网链接[复杂嵌套对象属性更改失效](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-observed-and-objectlink#复杂嵌套对象属性更改失效)。 |
| 场景三 | 违背控制渲染规则，以ForEach为例，参数更新时，key值未改变，导致复杂嵌套对象不刷新。 | 详情可参考官网行业常见问题，[如何解决使用@State修饰对象数组，数据变化时页面不刷新问题](https://developer.huawei.com/consumer/cn/doc/architecture-guides/common-v1_26-ts_c203-0000002528014942)场景三。 |
| 场景四 | 违反参数传递规则，在进行复杂嵌套对象属性更新时，由于内部自定义组件使用了@Builder/@LocalBuilder自定义构建函数，且使用的值传递的方式，导致复杂嵌套对象不刷新。 | 在不违反其它上述使用规则的前提下，[按回调传递参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builder#按回调传递参数)、[按引用传递参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builder#按引用传递参数)即可刷新自定义构建函数内的UI。 |

在状态管理V2中深度观测的装饰器为[@ObservedV2/@Trace](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-observedv2-and-trace)，其装饰器规则与V1版本@Observed/@ObjectLink存在一定差异，其它排查步骤一致。

- 场景一：违背装饰器作用规则第一点，未使用new创建可深度观测的嵌套对象，导致复杂嵌套对象不刷新。
  - 方案一：参考官网行业常见问题，如何解决使用@State修饰对象数组，数据变化时页面不刷新问题场景一，使用new创建即可。
  - 方案二：状态管理V1中，为了应对某些三方包中的类等无法被状态管理装饰器装饰，从而导致UI无法刷新的问题，在V1版本中推出了makeV1Observed接口，实现普通变量的深层监听。使用方式如下：
    ```
    @State items: Item[] = [
        UIUtils.makeV1Observed({ name: '张三', num: 18 }),
        UIUtils.makeV1Observed({ name: '李四', num: 20 })
      ];
    ```
  完整的代码参考如下：
  ```
  import { UIUtils } from '@kit.ArkUI';
  
  @Observed
  class Item {
    name: string = '';
    num: number = 0;
  }
  
  @Component
  @Entry
  struct SceneOneOptionTwo {
    @State items: Item[] = [
      UIUtils.makeV1Observed({ name: '张三', num: 18 }),
      UIUtils.makeV1Observed({ name: '李四', num: 20 })
    ];
  
    build() {
      Column() {
        ForEach(this.items, (item: Item) => {
          MyItem({ item: item });
        });
      };
    }
  }
  
  @Component
  struct MyItem {
    @ObjectLink item: Item;
  
    build() {
      Row() {
        Text(this.item.name);
        Row() {
          Button('+').onClick(() => {
            this.item.num++;
          });
          Row() {
            Text(`${this.item.num}`);
          }
          .width(50)
          .justifyContent(FlexAlign.Center);
  
          Button('-').onClick(() => {
            this.item.num--;
          });
        };
      }
      .margin({
        top: 20
      })
      .justifyContent(FlexAlign.SpaceAround)
      .width('100%');
    }
  }
  ```
  实现效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/KF35G7zzRxC3CLFVHYXtpg/zh-cn_image_0000002760048578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=F00F1B7C9D1526F95E7A21D0D7F44B354AFADA795537CE2AB3EAA764F66A040A)
- 场景二：违背装饰器作用规则第二点和第三点，@Observed/@ObjectLink搭配使用不正确，导致复杂嵌套对象不刷新。
  @ObjectLink装饰器仅能观察其代理的属性，无法观察到代理属性的嵌套对象属性，所以每一层被嵌套的对象都需要封装一个子组件并用@ObjectLink接收。详情可参考官网链接：[复杂嵌套对象属性更改失效](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-observed-and-objectlink#复杂嵌套对象属性更改失效)。
- 场景三：违背控制渲染规则，以ForEach为例，参数更新时，key值未改变，导致复杂嵌套对象不刷新。
  在ForEach组件进行非首次渲染时，它会检查新生成的键值是否在上次渲染中已经存在。如果键值不存在，则会创建一个新的组件；如果键值存在，则不会创建新的组件，而是直接渲染该键值所对应的组件。此时，若未注意控制渲染组件刷新规则，则可能造成UI不刷新的情况。
- 场景四：违反参数传递规则，在进行复杂嵌套对象属性更新时，由于内部自定义组件使用了@Builder/@LocalBuilder自定义构建函数，且使用的值传递的方式，导致复杂嵌套对象不刷新。
  在@Builder/@LocalBuilder自定义构建函数传参过程中，如果使用的是值传递的方式，会导致自定义构建函数中的UI不会刷新，建议使用引用传递与回调传递，详情可参考官网：[按回调传递参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builder#按回调传递参数)、[按引用传递参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builder#按引用传递参数)。此时，需要注意深层嵌套的数据需要是被@ObjectLink装饰器接收的，否则依旧不会刷新。完整示例代码如下：
  ```
  @Observed
  class ItemFour {
    name: string = '';
    num: number = 0;
  
    constructor(name: string, num: number) {
      this.name = name;
      this.num = num;
    }
  }
  
  interface BuilderItem {
    name: string;
    num: number;
  }
  
  @Component
  @Entry
  struct SceneFour {
    @State items: ItemFour[] = [new ItemFour('张三', 18), new ItemFour('李四', 20)];
  
    build() {
      Column() {
        ForEach(this.items, (item: ItemFour) => {
          Column() {
            Text('Builder传递的是@ObjectLink接收的参数(可以刷新)：');
            MyItemFour({ item: item });
            Text('Builder传递的参数未经过@ObjectLink接收（无法刷新）：');
            Row() {
              Text(`${item.name}`);
              Row() {
                Button('+').onClick(() => {
                  item.num++;
                });
                builderFunctionTwo({ name: item.name, num: item.num }); // 引用传递可以刷新
                Button('-').onClick(() => {
                  item.num--;
                });
              };
            }
            .margin({
              top: 20
            })
            .justifyContent(FlexAlign.SpaceAround)
            .width('100%');
          }.width('90%');
        });
      }.width('100%');
    }
  }
  
  @Builder
  function builderFunctionTwo(item: BuilderItem) {
    Row() {
      Text(`${item.num}`);
    }
    .width(50)
    .justifyContent(FlexAlign.Center);
  }
  
  @Builder
  function builderFunction(item: BuilderItem) {
    Row() {
      Text(`${item.num}`);
    }
    .width(50)
    .justifyContent(FlexAlign.Center);
  }
  
  @Component
  struct MyItemFour {
    @ObjectLink item: ItemFour;
  
    build() {
      Row() {
        Text(`${this.item.name}`);
        Row() {
          Button('+').onClick(() => {
            this.item.num++;
          });
          builderFunction({ name: this.item.name, num: this.item.num }); // 引用传递可以刷新
          Button('-').onClick(() => {
            this.item.num--;
          });
        };
      }
      .margin({
        top: 20
      })
      .justifyContent(FlexAlign.SpaceAround)
      .width('100%');
    }
  }
  ```
  实现效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/LaYPCTF-SQOYhiwRomDIfA/zh-cn_image_0000002789287511.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=F32624DB00BD0FDC3953704731266394CEAB86270C0CAC3D3FC7D5103B536FB4)
  除引用传递与回调传递外，还可以通过以下方式避免@Builder值传递导致的UI不刷新：传单个对象参数而非多个普通参数、传整个[RepeatItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-rendering-control-repeat#repeatitemt)，或使用[UIUtils.makeBinding](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-statemanagement#makebinding20)绑定可变值。
