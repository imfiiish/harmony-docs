---
title: "Z序控制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-z-order
fileName: ts-universal-attributes-z-order
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 通用属性 > 基础属性"
updated: "2026-11-30 07:23:49"
---
# Z序控制

组件的Z序，设置同一容器中兄弟组件的堆叠顺序。

从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### zIndex

zIndex(value: number): T

设置组件的堆叠顺序。

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | number | 是 | 同一容器中兄弟组件显示层级关系。zIndex值越大，显示层级越高，即zIndex值大的组件会覆盖在zIndex值小的组件上方；不同容器内的组件无法根据zIndex值改变跨容器显示层级。当不涉及新增或减少兄弟节点，动态改变zIndex时会在zIndex改变前层级顺序的基础上进行稳定排序；涉及新增或减少兄弟节点时，zIndex值越大，显示层级越高，zIndex值相等时将按声明顺序显示，即后声明的组件会覆盖在先声明的组件上方。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，用于链式调用。 |

#### 示例

#### 示例1（设置组件堆叠顺序）

该示例通过zIndex设置组件堆叠顺序。

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  build() {
    Column() {
      Stack() {
        // Stack会重叠组件，默认后定义的在最上面，具有较高zIndex值的元素在zIndex较小的元素前面
        // Text1设置zIndex值为2
        Text('1, zIndex(2)')
          .size({ width: '40%', height: '30%' }).backgroundColor(0xbbb2cb)
          .zIndex(2)
        // Text2设置zIndex值为1
        Text('2, zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
        // Text3设置zIndex值为0
        Text('3, zIndex(0)')
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(0)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

Stack容器内子组件不设置zIndex时，默认按照声明顺序显示，后声明的组件会覆盖在先声明的组件上方。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/iNPRdltlStuuFINg823uVg/zh-cn_image_0000002797993402.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F01324F4E9FA57B388261E65545D25DFA4BEABF68C9B8D95E3761162D80296A)

Stack容器子组件设置zIndex后的效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/xWrP1K3eSyuN7WbgZO8fUA/zh-cn_image_0000002826633273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=905B1563D93D380D095C876773F08C8CA87281022BB0E72052788F2A2AFDF673)

#### 示例2（动态修改zIndex属性）

该示例使用Button组件动态修改zIndex属性。

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  @State zIndex_: number = 0;

  build() {
    Column() {
      // 点击Button改变zIndex后，在点击Button前的层级顺序上根据zIndex进行稳定排序。
      Button('change Text2 zIndex')
        .onClick(() => {
          this.zIndex_ = (this.zIndex_ + 1) % 3;
        })
      Stack() {
        // Text1设置zIndex值为1
        Text('1, zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
        // Text2设置zIndex默认值为0
        Text('2, default zIndex(0), now zIndex:' + this.zIndex_)
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(this.zIndex_)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

不点击Button修改zIndex值的效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Ns0wi5T0QIqWTImaHJN2Jw/zh-cn_image_0000002826513333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=B567895CCC65EBAA1C6A238915A0278F8FEC2F50F9A81A5C8034BECA4B8FFD8B)

点击Button动态修改zIndex，使Text1和Text2的zIndex相等，因为在点击Button前的层级顺序上根据zIndex进行稳定排序，层级顺序不发生改变。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/gwKYd8VxQ5Kejp8gqoAmwA/zh-cn_image_0000002798153334.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=B801B034BAF12050D03DF797C251E5D73A60CA095A6EE8B40ADFA7C0808D4163)

点击Button动态修改zIndex，使Text2的zIndex大于Text1，层级顺序发生改变。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/S21k41-CR42FRrKzT2i4lg/zh-cn_image_0000002797993404.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4C160A6D2506AB6983895766CD39AA17EF7B8DF05BE996C3774B3CAED31E9DA)

#### 示例3（设置不同容器内组件的zIndex属性）

该示例在不同容器内设置zIndex属性。其中，Text1、Text2在同一个Stack容器内，Text3在另一个Stack容器内。虽然Text3的zIndex值最小，但Text1、Text2仍无法根据zIndex值显示在Text3的上方。

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  build() {
    Stack() {
      Stack() {
        // Text1设置zIndex值为2
        Text('1, zIndex(2)')
          .size({ width: '40%', height: '30%' }).backgroundColor(0xbbb2cb)
          .zIndex(2)
        // Text2设置zIndex值为1
        Text('2, zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
      }.width('100%').height(200)

      Stack() {
        // zIndex在不同容器的组件中无法生效，Text3会显示在最上方
        // Text3设置zIndex值为0
        Text('3, zIndex(0)')
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(0)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/BCE4GxfnRaKrALOu-HF_cQ/zh-cn_image_0000002826633275.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C71CD6FCD1165F261392FD69FACDB460A314E11E5FB1FFEF964D62EA06B2A86)
