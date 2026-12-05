---
title: "如何实现Flex组件的宽高自适应子组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1493
fileName: faqs-arkui-1493
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:21"
---
# 如何实现Flex组件的宽高自适应子组件

#### 问题现象

问题1：Flex方向为Column时，默认高度会撑满Flex的父容器。如何让Flex的高度自适应子组件的高度？

问题2：Flex方向为Row时，默认宽度会撑满Flex的父容器，如何让Flex宽度自适应子组件的宽度？

问题1效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/-kq87c8HSbyKAFPkLRnh1Q/zh-cn_image_0000002658845079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=62C7512CD0A2B71290686E6FC3112D0C45BC6FD34B2191FDC6050B15B0F03FA2)

问题2效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Bdd0mNkQROuj6MqP93CUVw/zh-cn_image_0000002628765708.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB63C2BD60B65231D02B39583936C31FFF321575C24978541CDBAEA03E804A85)

#### 背景知识

- Flex是以弹性方式布局子组件的容器组件，提供更加有效的方式对容器内的子元素进行排列、对齐和分配剩余空间。
- Flex主轴不设置长度时默认撑满父容器。主轴长度可设置为auto使Flex自适应子组件布局，自适应时，Flex长度受constraintSize属性以及父容器传递的最大最小长度限制，且constraintSize属性优先级更高。
- 组件区域变化事件，组件显示的尺寸、位置等发生变化时触发onAreaChange，仅会响应由布局变化所导致的组件大小、位置发生变化时的回调，可以获取组件位置和尺寸信息。
- 组件尺寸变化事件，组件显示的尺寸发生变化时触发onSizeChange，仅会响应由布局变化所导致的组件尺寸发生变化时的回调，可以获取组件尺寸信息。

#### 解决方案

- 方案一：参考背景知识，Flex组件主轴方向设置长度为auto时，Flex自适应子组件布局。
  问题1：Flex方向为Column，可以将Flex组件高度设置为auto，使Flex自适应子组件布局的高度。
  ```
  @Entry
  @Component
  struct FlexExample1 {
    build() {
      Column({ space: 10 }) {
        Text('Flex方向为Column');
        Flex({ direction: FlexDirection.Column }) {
          Text('Flex的子组件\nHello World!')
            .backgroundColor('#330a59f7')
            .textAlign(TextAlign.Center)
            .borderRadius(30)
            .padding(20);
        }
        .backgroundColor('#f1f3f5')
        .height('auto');
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/H8VpZFikShS3YaPJKvgCXg/zh-cn_image_0000002658965033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=A05D475B1E4BDD5A592C480DB9269F51615003DFE5A4FCC409E9D130ABC596DE)
  问题2：Flex方向为Row时同理，设置宽度为auto，使Flex自适应子组件布局的宽度。
  ```
  @Entry
  @Component
  struct FlexExample2 {
    build() {
      Column({ space: 10 }) {
        Text('Flex方向为Row');
        Flex({ direction: FlexDirection.Row }) {
          Text('Flex的子组件\nHello World!')
            .backgroundColor('#330a59f7')
            .textAlign(TextAlign.Center)
            .borderRadius(30)
            .padding(20);
        }
        .backgroundColor('#f1f3f5')
        .width('auto');
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/qTskJD9iSmm6DjVTRQcpVA/zh-cn_image_0000002628605828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAE3074CD169624057FF860A034539AB86C119418D6B27F8F9984AC0DB1949E9)
- 方案二：Flex主轴方向长度默认设置'100%'，子组件布局完成时通过onSizeChange/onAreaChange获取尺寸信息，根据子组件尺寸设置Flex主轴方向长度。
  问题1：Flex方向为Column时，通过onSizeChange获取子组件高度，设置Flex高度。
  ```
  @Entry
  @Component
  struct FlexExample3 {
    @State flexHeight: number | string = '100%'; // 默认情况主轴占满
  
    build() {
      Column({ space: 10 }) {
        Text('Flex方向为Column');
        Flex({ direction: FlexDirection.Column }) {
          Text('Flex的子组件\nHello World!')
            .backgroundColor('#330a59f7')
            .textAlign(TextAlign.Center)
            .borderRadius(30)
            .padding(20)
            .onSizeChange((oldSize, newSize) => { // 也可以使用onAreaChange
              this.flexHeight = newSize.height as number; // 获取子组件高
            });
        }
        .backgroundColor('#f1f3f5')
        .height(this.flexHeight);
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/1zCagtmzSKC7Cphtz5il2A/zh-cn_image_0000002658845081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F1A9EACC3714B70D9A4E239EFC27709908AD2C53A0C8BB6A7C5BEB443C5288C)
  问题2：Flex方向为Row时，通过onSizeChange获取子组件宽度，设置Flex宽度。
  ```
  @Entry
  @Component
  struct FlexExample4 {
    @State flexWidth: number | string = '100%'; // 默认情况主轴占满
  
    build() {
      Column({ space: 10 }) {
        Text('Flex方向为Row');
        Flex({ direction: FlexDirection.Row }) {
          Text('Flex的子组件\nHello World!')
            .backgroundColor('#330a59f7')
            .textAlign(TextAlign.Center)
            .borderRadius(30)
            .padding(20)
            .onSizeChange((oldSize, newSize) => { // 也可以使用onAreaChange
              this.flexWidth = newSize.width as number; // 获取子组件宽
            });
        }
        .backgroundColor('#f1f3f5')
        .width(this.flexWidth);
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/LFYm7BQyThG8RKy1L5iPZg/zh-cn_image_0000002628765710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=81435B5F7605B74EEF1DD87E7ACCC6CF9631F53C3FB15E04F929089E5178F997)
