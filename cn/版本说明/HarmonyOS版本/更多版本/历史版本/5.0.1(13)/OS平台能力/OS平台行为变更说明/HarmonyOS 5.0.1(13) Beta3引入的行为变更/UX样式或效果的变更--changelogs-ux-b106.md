---
title: "UX样式或效果的变更"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-ux-b106
fileName: changelogs-ux-b106
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > OS平台行为变更说明 > HarmonyOS 5.0.1(13) Beta3引入的行为变更"
updated: "2026-11-30 09:44:26"
---
# UX样式或效果的变更

#### QRCode深浅色适配修改

**变更原因**

QRCode在深色模式下使用默认颜色生成的二维码无法被正常识别。

**变更影响**

此变更涉及应用适配。

变更前:在深色模式下，QRCode生成的二维码背景颜色为黑色，图案颜色为白色。

变更后:在深色模式下，QRCode生成的二维码背景颜色为白色，图案颜色为黑色，与浅色模式相同。

**起始API Level**

12

**变更的接口/组件**

QRcode组件

**适配指导**

默认效果变更，按需适配。若需反色二维码（背景颜色为黑色，图案颜色为白色），请自定义设置color、backgroundColor实现。

#### 属性动画onFinish结束回调在UIAbility退后台时因有限循环动画被终止而提前触发

**变更原因**

属性动画在UIAbility退后台时不会停止而是继续步进，此时动画不显示但持续请求Vsync，造成了不必要的功耗浪费，故而需要变更动画行为。变更为，在UIAbility退后台时，其包含的有限循环动画会立即结束，无限循环动画依旧不结束。

**变更影响**

此变更涉及应用适配。

变更前：onFinish接口在相应属性动画结束时触发回调。动画不感知UIAbility的前后台状态，UIAbility退后台后，动画仍按照所设时长和循环次数步进至完成，并触发结束回调。

变更后：onFinish接口在相应属性动画结束时触发回调。动画感知UIAbility的前后台状态，UIAbility退后台时，如果此时有限循环动画还未结束，该动画会被停止至终点态并触发onFinish结束回调。无限循环动画不受退后台影响，不会停止。

**起始API Level**

7

**变更的接口/组件**

AnimateParam和KeyframeAnimateParam的onFinish接口。

**适配指导**

默认行为变更，应注意变更后的行为是否对整体应用逻辑产生影响。

#### TextInput组件在非标准字体场景下showCounter接口布局变更

**变更原因**

在大字体时，showCounter所属的TextInput组件的下侧Margin空间不足。

**变更影响**

此变更涉及应用适配。

变更前：在设置showCounter后，TextInput组件的下侧Margin大小为固定的22vp，showCounter的垂直偏移量为字体高度。

变更后：在设置showCounter后，标准字体下，TextInput组件的下侧Margin以及垂直偏移量和变更前保持一致。非标准字体设置下，TextInput组件的下侧Margin大小为16vp加上showCounter的字体高度，垂直偏移量为8vp。

设置非标准字体时，变更前后对比效果如下图所示：

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/xRjzjSEQTHe0jqMl34KPZw/zh-cn_image_0000002117643785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A149D6BFC02C63F31A3B4281E624D940A4674C541437D48E3E51326C1CC1D15) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/hqulJ_-SSjaCSqEPA0UOHA/zh-cn_image_0000002117728853.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=113A98DFCF14FD940A43383F411F6CB03D58F21993B0A7BA3007DABD03C5BA58) |

示例：

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    Column() {
      TextInput({text: "输入文字1"})
        .showCounter(true)
        .maxLength(10)
      TextInput({text: "输入文字2"})
    }
    .height('100%')
    .width('100%')
  }
}
```

**起始API Level**

11

**变更的接口/组件**

TextInput组件showCounter接口。

**适配指导**

默认效果变更，无需适配，但应注意变更后的默认效果是否符合开发者预期，如不符合则应自定义修改效果控制变量以达到预期。

#### MenuItem组件在非PC/2in1设备上超长文本布局由缩略显示变更为换行显示

**变更原因**

对于使用超长文本的MenuItem组件场景，默认布局效果优化，UX体验更佳。

**变更影响**

此变更不涉及应用适配。

此变更已做版本隔离，变更仅在应用的targetSdkVersion设置为大于等于5.0.1(13)时生效。

变更前：MenuItem组件含有超长文本时，文本缩略显示。

变更后：API13开始，MenuItem组件含有超长文本时，在PC/2in1设备上不换行，其余设备无限换行。

| 变更前长文本缩略 | 变更后非PC/2in1设备长文本换行 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/sBBciL5RRHqmKPost7bAfw/zh-cn_image_0000002082049838.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCBAEA17C3CD3DF5D084E7A2011CD276958A8C07E35D5A951E33026265FE0E63) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/5MPkHL7MRI2ks-FmHA9KWA/zh-cn_image_0000002082204590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CA71108AA7151373884D673C5F7D0CE85AE40A6563F1F227C78439BA57668AE) |

**起始API Level**

11

**变更的接口/组件**

MenuItem组件。

**适配指导**

MenuItem UX默认布局效果变更，应用无需适配。

#### Tabs组件barOverlap接口默认效果变更

**变更原因**

优化Tabs组件barOverlap属性设置为true时，TabBar的模糊效果和渲染性能。

**变更影响**

此变更涉及应用适配。

变更前：设置barOverlap属性为true时，TabBar默认背景色修改为'#F2F1F3F5'并添加模糊效果。

变更后：设置barOverlap属性为true时，TabBar默认模糊材质的BlurStyle值修改为'BlurStyle.COMPONENT_THICK'。

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/XY_pFmpjTSiV-W07gl913A/zh-cn_image_0000002117643789.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6ECBFEE15248A51BE17AF7F691CFFDCD842EB1A71A02184E2E3C452BBDBC344) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/RdjcmufFR4GPWjWd-LmdEg/zh-cn_image_0000002117728857.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=46641904AE391ABB0F0150983BA4143E0A6A8E3E14BEA1F44358B97581A16C89) |

**起始API Level**

10

**变更的接口/组件**

barOverlap接口

**适配指导**

当barOverlap设置为true时，开发者若期望无模糊效果，设置barBackgroundBlurStyle为BlurStyle.NONE。示例如下：

```
@Entry
@Component
struct barHeightTest {
  @State arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          Column() {
            List({ space: 10 }) {
              ForEach(this.arr, (item: number) => {
                ListItem() {
                  Text("item" + item).width('80%').height(200).fontSize(16).textAlign(TextAlign.Center).backgroundColor('#fff8b81e')
                }
              }, (item: string) => item)
            }.width('100%').height('100%')
            .lanes(2).alignListItem(ListItemAlign.Center)
          }.width('100%').height('100%')
          .backgroundColor(Color.Pink)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), "测试0"))

        TabContent() {
          Column() {
            List({ space: 10 }) {
              ForEach(this.arr, (item: number) => {
                ListItem() {
                  Text("item" + item).width('80%').height(200).fontSize(16).textAlign(TextAlign.Center).backgroundColor('#fff8b81e')
                }
              }, (item: string) => item)
            }.width('100%').height('100%')
            .lanes(2).alignListItem(ListItemAlign.Center)
          }.width('100%').height('100%')
          .backgroundColor(Color.Blue)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), "测试1"))
      }
      .barOverlap(true)
      .barBackgroundBlurStyle(BlurStyle.NONE) // 关闭TabBar模糊效果
    }
  }
}
```
