---
title: "Scroll滚动回弹获取偏移位置不准确"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1428
fileName: faqs-arkui-1428
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:14"
---
# Scroll滚动回弹获取偏移位置不准确

#### 问题现象

设置edgeEffect为Spring的时候，在onWillScroll里面监听滑动的距离，快速滑动到边缘触发物理回弹时，回调的滑动距离不为0，即使最后通过惯性回到初始状态，滑动的距离也不为0。

参考问题代码如下：

```
@Entry
@Component
struct ScrollerTest {
  arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14];

  build() {
    Scroll() {
      Column() {
        ForEach(this.arr, (item: number) => {
          Column() {
            Text(`item${item}`)
              .fontSize(16)
              .height(90)
              .width('100%')
              .border({ width: 1 })
              .fontColor(Color.Black);
          };
        }, (item: string) => item);
      };
    }
    .edgeEffect(EdgeEffect.Spring)
    .friction(0.6)
    .onWillScroll((offsetX: number, offsetY: number, state: ScrollState) => {
      console.info(`滚动偏移量Y:${offsetY.toString()},X:${offsetX.toString()},state:${state.toString()}`);
    })
    .backgroundColor(Color.White)
    .width('100%')
    .height('100%');
  }
}
```

滚动到边缘无法判定为0，现象如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/ytq2f135RXqDG4Q6BqZwFw/zh-cn_image_0000002628763648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=A72E1A5F399857BC9DD144283EDA21F824C2A1BE491FD450B4AE4B82424BB3EC)

#### 背景知识

[onWillScroll事件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll#onwillscroll12)：滚动事件回调，Scroll滚动前触发。该事件能回调组件下一步将要滚动的偏移量、当前滚动状态以及滚动操作来源，其中回调的偏移量为计算得到的将要滚动的偏移量值，并非最终实际滚动偏移。可以通过该回调返回值指定Scroll将要滚动的偏移。

#### 问题定位

onWillScroll是滚动前触发的事件，滑动到边缘，触发弹性回弹也会触发该事件。也就是说最后打印的滚动位置信息是滑动停止后的前一帧位置到最后停止位置将要滑动的距离。最后打印的信息也就不为0。

延伸知识：当edgeEffect为None的时候能打印出0的原因是滑动组件不滑动的时候也能触发onWillScroll事件。意思是不滚动时，上下滑动滚动组件，将要偏移0。

设置edgeEffect为None，效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/HWFizH_RQIyUJdQDYswQ2w/zh-cn_image_0000002658962963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E69242269908D563DE4BC6297EC434A5BBDDD785749A3F6945723DBD8A2BAAE)

#### 分析结论

onWillScroll是滚动前触发的事件，不是滚动时或滚动后触发的事件，所以，在edgeEffect为Spring的时候，以onWillScroll事件的偏移量为0作为判定滚动组件滚动到边缘的条件会失效。

#### 修改建议

- 方案一：采用onDidScroll事件判定是否滚动到边缘，当偏移量为0时代表滚动到边缘。
  ```
  @Entry
  @Component
  struct OptionOne {
    arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14];
  
  
    build() {
      Scroll() {
        Column() {
          ForEach(this.arr, (item: number) => {
            Column() {
              Text(`item${item}`)
                .fontSize(16)
                .height(90)
                .width('100%')
                .border({ width: 1 })
                .fontColor(Color.Black);
            };
          }, (item: string) => item);
        };
      }
      .edgeEffect(EdgeEffect.Spring)
      .friction(0.6)
      .onDidScroll((offsetX: number, offsetY: number, state: ScrollState) => {
        console.info(`滚动偏移量Y:${offsetY.toString()},X:${offsetX.toString()},state:${state.toString()}`);
      })
      .backgroundColor(Color.White)
      .width('100%')
      .height('100%');
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/mqP9SvG_RuykmoWIA-YhuA/zh-cn_image_0000002628603748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE3D22CFC40A8A95639A014004E7E42FF57B22DC045C9E26BCFE84BD72A97B50)
- 方案二：通过onScrollEdge事件与onScrollStop事件判定是否滚动到边缘并停止：
  ```
  @Entry
  @Component
  struct OptionTwo {
    arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14];
  
  
    build() {
      Scroll() {
        Column() {
          ForEach(this.arr, (item: number) => {
            Column() {
              Text(`item${item}`)
                .fontSize(16)
                .height(90)
                .width('100%')
                .border({ width: 1 })
                .fontColor(Color.Black);
            };
          }, (item: string) => item);
        };
      }
      .edgeEffect(EdgeEffect.Spring)
      .friction(0.6)
      .onScrollEdge(() => {
        console.info('To the top');
      })
      .onScrollStop(() => {
        console.info('Scroll Stop');
      })
      .backgroundColor(Color.White)
      .width('100%')
      .height('100%');
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/qnH7RkPTRAagEwz_KJC4JA/zh-cn_image_0000002658843015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D8E2E8F3E781CCACAE5A8E2447C2B83E65EC009EEF026069CE8A26F3534C520)
