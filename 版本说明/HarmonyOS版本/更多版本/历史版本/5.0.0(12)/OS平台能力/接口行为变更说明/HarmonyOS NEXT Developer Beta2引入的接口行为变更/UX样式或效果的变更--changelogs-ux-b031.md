---
title: "UX样式或效果的变更"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-ux-b031
fileName: changelogs-ux-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > 接口行为变更说明 > HarmonyOS NEXT Developer Beta2引入的接口行为变更"
updated: "2026-11-30 09:44:31"
---
# UX样式或效果的变更

#### TextInput、TextArea 设置TextAlign.Center且显示PlaceHolder文字时，光标位置的变更

**变更原因**

UX规范变更

**变更影响**

变更前：TextAlign.Center，显示PlaceHolder文字时，光标在文字中间，输入文字后光标在末尾

变更后：TextAlign.Center，显示PlaceHolder文字时，光标在文字前面，输入文字后光标在末尾

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/z4KMojxVQB6x2JhZy2JTdA/zh-cn_image_0000001987311621.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=207B5D00BE223D9750B89BB211B72A9622DE1231FBA51A118F9D31DA48354D0D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/eN9HPVdeSXWEt854qDpkAg/zh-cn_image_0000001987151773.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=19F6274312E57DD87C516ED32D2BC20D0B3786EDB22204ED1FCC102165D7A0F2) |

**适配指导**

光标显示效果变化，无需适配。

#### bindSheet半模态组件横屏支持设置档位与高度

**变更原因**

手机横屏时，bindSheet支持开发者设置档位和高度

**变更影响**

API version 11及以前：bindSheet在手机横屏时不支持设置档位和高度，默认高度距离横屏窗口顶部8vp。

API version 12及以后：bindSheet在手机横屏时支持开发者设置档位和高度，最大高度距离横屏窗口顶部8vp。

**适配指导**

默认效果变更，需应用适配。横竖屏设置档位规则保持一致，参考detents属性的设置请查阅[半模态组件](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-universal-attributes-sheet-transition-V5)文档进行适配。

#### bindSheet支持嵌套滚动

**变更原因**

为满足应用诉求，半模态面板嵌套滚动组件，且在滚动组件上设置嵌套模式时，需要实现联动效果。

**变更影响**

此变更涉及应用适配。

单档位模式下半模态仅可设置一档高度。多档位模式下半模态可以设置三档高度，内容位于半模态面板顶部时，通过上下滑动可以自由切换档位。

API version 12之前，半模态面板嵌套滚动组件，且在滚动组件上设置嵌套模式时，无法实现联动。内容位于顶部，多档位时上下滑动无法切换档位，单档位时下滑无法关闭半模态。

API version 12及以后，半模态面板嵌套滚动组件，且在滚动组件上设置嵌套模式时，可以实现联动。内容位于顶部，多档位时上下滑动可以切换档位；单档位时下滑可以关闭半模态。

在滚动组件上设置嵌套的情况下：

| 多档位变更前 | 多档位变更后 |
| --- | --- |
| 无法通过上下滑动切换档位，在最低档下滑无法关闭半模态 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Q91oWD0STFKKkmq96OKeKA/zh-cn_image_0000001953232354.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D3726207E8DB5ADB45EFB293C260084347A26A3878EB092270E8E49C90A1A53) | 可以通过上下滑动切换档位，在最低档下滑可以关闭半模态 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Aksgj4NhRoSv8AkScQWKKQ/zh-cn_image_0000001987311625.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9351E89629F705CC82BE5190D0C3BBE176AC67767517BF1CC22DCB728FC4F8F) |

| 单档位变更前 | 单档位变更后 |
| --- | --- |
| 无法通过下滑关闭半模态 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/10m_BV5ZSq6tVrvL-ZiceA/zh-cn_image_0000001987151777.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E8153EE372F005063F8C59D9CD1B664290DE3D08A7459A8F9546205B99CD206) | 可以通过下滑关闭半模态 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/_Iwf1Mf2QX21GGzPKcUp1A/zh-cn_image_0000001953232358.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F716996050981DCC5DBC6E3691B7C29BF6EAB9261E458D32C81733A4B35D24) |

**变更的接口/组件**

bindSheet组件

**适配指导**

需要开发者适配。例如，在半模态面板中嵌套List组件场景，@Builder内容可以参考如下示例。

```
private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
@Builder
myBuilder() {
  Column() {
    List({ space: 20, initialIndex: 0 }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
        }, (item: string) => item)
      }
      .listDirection(Axis.Vertical) // 排列方向
      .edgeEffect(EdgeEffect.None)
      .nestedScroll({
        scrollForward: NestedScrollMode.PARENT_FIRST,
        scrollBackward: NestedScrollMode.SELF_FIRST
      }) // 嵌套模式
      .backgroundColor(Color.Gray)
      .width('90%')
      .height('100%')
  }
}
```

#### ListItem横滑跟手比变更

**变更原因**

ListItem横滑动态跟手比计算公式，需要与其他场景（例如：List拖动过界）的公式一致。

**变更影响**

此变更涉及应用适配。

ListItem横滑动态跟手比按新实现后，手指滑动相同距离，组件滑动距离会变大。

**适配指导**

默认效果变更，无需适配。

#### DrawableDescriptor显示效果

**访问级别**

公开接口

**变更原因**

对原来非标准288x288图标的裁切行为做统一变更，提高用户体验。

**变更影响**

对于非288x288尺寸前景图片，当前生成的分层图标按照缩放后裁剪显示，288x288尺寸前景图片保持原规格。

**适配指导**

默认效果变更，无需适配，但应注意变更后的默认效果是否符合开发者预期，如不符合则应自定义修改效果控制变量以达到预期。

#### TimePickerDialog、DatePickerDialog支持设置前导零

**变更原因**

修改时间日期选择器的样式规范，给TimePickerDialog、DatePickerDialog设置是否需要前导零。

**变更影响**

此变更涉及应用适配，只影响TimePickerDialog、DatePickerDialog组件的默认样式。

- 变更前： TimePickerDialog、DatePickerDialog组件12小时制小时默认有前置零。
- 变更后： TimePickerDialog、DatePickerDialog组件12小时制小时默认没有前置零。
  如下图所示为变更前后效果对比：

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/ftSHq-exRZ2nPfBDp4juZQ/zh-cn_image_0000001987311629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5479712F410F83527A3D884136BEAD978B2E6C71A0AF823E2509E34A2D5FA9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/xcaE89JrRfSYIQTKIUcAjw/zh-cn_image_0000001987151781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=19014D82B60EFC0933D22DA0452BDC968E99CD3C46ABDFB69050858040D4717B) |

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/KLHM1LPrSXeotHfgkkw4ow/zh-cn_image_0000001953232362.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=118A47B0AA747ED0DF8B299482576CAD224B4AE5F264B2D904DAE4F15ED6304F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/XF1QrST0T8GV-iiODvxHAA/zh-cn_image_0000001987311637.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=C252EA76C19CFF50ED3B978376C494F07595104592E8E87E507F7E8C6BF5999D) |

**适配指导**

默认行为变更，应注意时间窗口是否按照设置显示前导零。

#### AlphabetIndexer组件popupPosition属性设置为undefined时重置为默认值

**变更原因**

popupPosition属性设置为undefined时应该重置为默认值，但当前实际上会保持现有状态不发生变化，导致开发者不能重置该属性，变更后开发者可通过对该属性设置undefined重置该属性。

**变更影响**

此变更涉及应用适配。

API version 12之前，popupPosition属性设置为undefined时会保持现有状态，提示弹窗位置不发生变化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/kWWotZwCT7KjrjUcOmhmzw/zh-cn_image_0000001987151785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AEAA42EAE26BA5E501EBAF936194783CA4F1386DE08A7B26DEA1C38DA9CDE3C)

API version 12及以后，popupPosition属性设置为undefined时会重置为默认值，提示弹窗位置会发生变化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/Rge3XP7HSuuKDue1EssBcQ/zh-cn_image_0000001953232366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=4462EC5B3E4528DC1ADA010C8ACA59894B64968653CFAC1F0AF5B8A40A21C558)

**变更的接口/组件**

AlphabetIndexer组件

**适配指导**

开发者需要判断变更后popupPosition属性设置undefined时重置为默认值的效果是否符合预期，如不符合可通过改变[AlphabetIndexer组件](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-container-alphabet-indexer-V5)popupPosition属性传入参数以达到预期。

#### bindContentCover动效参数变更

**变更原因**

为满足应用述求和UX规格，全模态动效参数改为与半模态一致。

**变更影响**

变更前，全模态动效参数为interpolatingSpring(velocity:n, mass:1, stiffness:100, damping:20)，动效时长约为1200ms。

变更后，全模态动效参数为interpolatingSpring(velocity:n, mass:1, stiffness:328, damping:36)，动效时长约为800ms。

**变更的接口/组件**

bindContentCover组件

**适配指导**

默认行为变更，应注意变更后的默认效果是否符合开发者预期，如不符合则自定义修改效果控制变量以达到预期，可通过transition接口自定义动效。

#### RichEditor长按交互调整

**变更原因**

为满足应用述求和UX规格，RichEditor组件长按交互效果需要进行调整。

**变更影响**

变更前，长按文本内容，直接触发选词，展示选中背板、手柄以及文本选择菜单。

变更后，长按文本内容不松手，触发选词并展示选中背板，继续拖动变更选中区域，松手后展示手柄及文本选择菜单。如果不继续拖动，则松手时直接展示手柄和文本选择菜单。

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/JWf7VahKSVyYyboiEgn9gg/zh-cn_image_0000001987311641.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E70D33A8A9AC3013B052F033FEBB6747374217F73F16E6CBF9CCA0453526F86) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/DjN6gck9S4aSfzbBMB_t3A/zh-cn_image_0000001987151789.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F426B1E1849BD07DA92D3E6DC3BBE5D4896CF1508E2BAA9346EFEBB995DB8B8) |

**变更的接口/组件**

RichEditor组件

**适配指导**

默认行为变更，应注意变更后的默认效果是否符合开发者预期，如不符合则自定义修改事件效果以达到预期。

#### 滚动类组件（List、Grid、WaterFlow、Scroll）Friction接口默认值变更

**变更原因**

为了优化功耗，将滚动类组件（List、Grid、WaterFlow、Scroll）friction接口默认值改为0.75。

**变更影响**

此变更涉及应用适配。

变更前，滚动类组件（List、Grid、WaterFlow、Scroll）的friction接口默认值为0.7。

变更后，滚动类组件（List、Grid、WaterFlow、Scroll）的friction接口默认值为0.75。相较变更之前，用同样力度抛滑，抛滑时间更短、抛滑距离更近。

**变更的接口/组件**

滚动类组件（List、Grid、WaterFlow、Scroll）的friction接口。

**适配指导**

开发者如果需要使用变更之前的抛滑效果，可以将friction接口的参数设置为0.7。

```
@Entry
@Component
struct FrictionExample {
  build() {
    List() {
      ForEach([1, 2, 3, 4, 5], (item: number) => {
        ListItem() {
          Text('' + item)
            .width('100%').height(200).fontSize(16)
            .textAlign(TextAlign.Center).borderRadius(10).backgroundColor(0xFFFFFF)
        }
      }, (item: string) => item)
    }
    .height(500)
    .friction(0.7)
  }
}
```

#### ListItem卡片样式行为变更

**变更原因**

原本ListItem在LazyForEach下使用时，ListItem设置卡片样式不生效，需要调整为可以生效。

**变更影响**

此变更涉及应用适配。

变更前：ListItem在LazyForEach下使用时，卡片样式设置不生效。

变更后：ListItem在LazyForEach下使用时，卡片样式设置可以生效。

```
// Basic implementation of IDataSource to handle data listener
abstract class BasicDataSource<T> implements IDataSource {
  private listeners: DataChangeListener[] = []

  public totalCount(): number {
    return 0
  }
  abstract getData(index: number): T;

  registerDataChangeListener(listener: DataChangeListener): void {
    if (this.listeners.indexOf(listener) < 0) {
      this.listeners.push(listener)
    }
  }
  unregisterDataChangeListener(listener: DataChangeListener): void {
   const pos = this.listeners.indexOf(listener);
   if (pos >= 0) {
     this.listeners.splice(pos, 1)
   }
  }

  notifyDataReload(): void {
    this.listeners.forEach(listener => {
      listener.onDataReloaded()
    })
  }
  notifyDataAdd(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataAdd(index)
    })
  }
  notifyDataChange(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataChange(index)
    })
  }
  notifyDataDelete(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataDelete(index)
    })
  }
  notifyDataMove(from: number, to: number): void {
    this.listeners.forEach(listener => {
      listener.onDataMove(from, to)
    })
  }
}

class MyDataSource<T> extends BasicDataSource<T> {
  public dataArray: T[] = [];

  public totalCount(): number {
    return this.dataArray.length
  }
  public getData(index: number): T {
    return this.dataArray[index]
  }

  public addData(index: number, data: T): void {
    this.dataArray.splice(index, 0, data)
    this.notifyDataAdd(index)
  }
  public popFirstData(): void {
    this.dataArray.shift()
    this.notifyDataDelete(0)
  }
  public pushData(data: T): void {
    this.dataArray.push(data)
    this.notifyDataAdd(this.dataArray.length - 1)
  }
  public popData(): void {
    this.dataArray.pop()
    this.notifyDataDelete(this.dataArray.length)
  }
}

@Entry
@Component
struct Index {
  arr:MyDataSource<number> = new MyDataSource<number>();
  aboutToAppear(): void {
    for (let i = 0; i < 10; i++) {
      this.arr.pushData(i)
    }
  }

  build() {
    List() {
      ListItemGroup({ style: ListItemGroupStyle.CARD }) {
        LazyForEach(this.arr, (item: number) => {
          ListItem({ style: ListItemStyle.CARD }) {
            Text("item" + item.toString())
          }
        })
      }
    }.backgroundColor("#DCDCDC")
    .height("100%")
  }
}
```

| 变更前效果 | 变更后效果 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/4IXxTiQkTNmte0qP5BU2JA/zh-cn_image_0000001953232370.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0FF83F0534FC0E36DA0BE849ADFDD86BD2267014D2B00EFD5BE5383285A7AFE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/oOAJpNCgQL2HskN97A0cJw/zh-cn_image_0000001987311645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C64D66109865D73B2B2E4BFF4D38921A2C675D3AAA37DF18066F51368B56848) |

**变更的接口/组件**

涉及的组件：ListItem组件ListItemStyle接口。

**适配指导**

如果ListItem在LazyForEach下使用，设置了卡片样式没有生效，变更后生效卡片样式导致显示界面变化，可以删除卡片样式的设置。

如下代码变更前设置卡片样式不生效，变更后生效卡片样式导致显示界面变化。

```
build() {
  List() {
    ListItemGroup({ style: ListItemGroupStyle.CARD }) {
      LazyForEach(this.arr, (item: number) => {
        ListItem({ style: ListItemStyle.CARD }) {
          Text("item" + item.toString())
            .height(64)
        }
      })
    }
  }.backgroundColor("#DCDCDC")
  .height("100%")
}
```

删除ListItem卡片样式可以恢复变更前效果。

```
build() {
  List() {
    ListItemGroup({ style: ListItemGroupStyle.CARD }) {
      LazyForEach(this.arr, (item: number) => {
        ListItem() {
          Text("item" + item.toString())
            .height(64)
        }
      })
    }
  }.backgroundColor("#DCDCDC")
  .height("100%")
}
```

#### List的constraintSize设置生效

**变更原因**

List的布局行为和当前通用的布局约束优先的规格不一致。

**变更影响**

此变更涉及应用适配。

变更前，List不设置Height时，constraintSize的minHeight设置不生效。

变更后，List不设置Height时，constraintSize的minHeight设置会生效。

```
@Entry
@Component
struct ListExample {
  build() {
    List({ space: 5 }) {
      ForEach([1, 2, 3, 4, 5], (item: number) => {
        ListItem() {
          Text('' + item)
            .width('100%').height(50)
            .textAlign(TextAlign.Center).backgroundColor(0xFFFFFF)
        }
      }, (item: string) => item)
    }
    .padding(5)
    .constraintSize({ minHeight: 500 })
    .backgroundColor(0xDCDCDC)
  }
}
```

如下是以上示例代码变更前后效果对比：

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/Iy0Kit4kRHiXOU9-D8Dg_Q/zh-cn_image_0000001987151793.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4CB0365BCF04C5AD9FF9030993B61995AE96260298E79090C93BFB4E593004) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/Syqb41n_Ti20ErcU2Wi0Mw/zh-cn_image_0000001953232374.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=D48B2C7335650A60246B09CA34166D9475DBBAFC78C591915F820CA4A9B4DBB3) |

**变更的接口/组件**

List组件的constraintSize接口。

**适配指导**

如果List没有设置height属性，且设置了constraintSize的minHeight属性。变更后minHeight属性生效，导致布局界面变化，如果需要保持之前的布局界面，可以删除constraintSize的minHeight属性。

如下代码，变更前constraintSize的minHeight属性不生效，变更后constraintSize的minHeight属性生效导致显示界面变化。

```
@Entry
@Component
struct ListExample {
  build() {
    List({ space: 5 }) {
      ForEach([1, 2, 3, 4, 5], (item: number) => {
        ListItem() {
          Text('' + item)
            .width('100%').height(50)
            .textAlign(TextAlign.Center).backgroundColor(0xFFFFFF)
        }
      }, (item: string) => item)
    }
    .padding(5)
    .constraintSize({ minHeight: 500, maxHeight: 1000 })
    .backgroundColor(0xDCDCDC)
  }
}
```

删除constraintSize接口minHeight设置可以恢复之前的效果。

```
@Entry
@Component
struct ListExample {
  build() {
    List({ space: 5 }) {
      ForEach([1, 2, 3, 4, 5], (item: number) => {
        ListItem() {
          Text('' + item)
            .width('100%').height(50)
            .textAlign(TextAlign.Center).backgroundColor(0xFFFFFF)
        }
      }, (item: string) => item)
    }
    .padding(5)
    .constraintSize({ maxHeight: 1000 })
    .backgroundColor(0xDCDCDC)
  }
}
```

#### AlphabetIndexer组件autoCollapse属性默认值由false改为true

**变更原因**

自适应折叠模式使用场景更广，显示效果更加灵活，默认开启自适应折叠模式更符合开发者期望。

**变更影响**

此变更涉及应用适配。

API version 12之前：autoCollapse属性默认值为false，当AlphabetIndexer组件高度不足时，不会折叠显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/SS3vE7cyTF-g-2ZHKT-m-Q/zh-cn_image_0000001987311653.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CD00496498C03172B3D2D917EDAADB41958F8D86AC603BD030178EDC9DB8EC4)

API version 12及之后：autoCollapse属性默认值为true，当AlphabetIndexer组件高度不足时，会折叠显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/D-9vQ7rqSX611rf9T7zrMA/zh-cn_image_0000001987151797.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=78769D9695A0267F923704E5DFD4D329D8BFD306414B5C5DDD4572892CDDD9EE)

**变更的接口/组件**

AlphabetIndexer组件

**适配指导**

默认行为变更，默认开启自适应折叠模式，若要关闭自适应折叠模式，可通过设置[autoCollapse](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-container-alphabet-indexer-V5#autocollapse11)属性进行适配。

#### 光标默认样式变更

**变更原因**

默认UX样式变更。

**变更影响**

此变更涉及应用适配。

变更前：光标小圆圈默认直径为20vp。

变更后：光标小圆圈默认直径为16vp。

变更前后对比效果，如下表所示

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/d8tQXhkFSzCrYgsy6jVXnQ/zh-cn_image_0000001953232378.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=E147790B7839D61C6ACA3F1CF1B10181CEDD877755A05647CF361D8FE1E6117C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/JsNt665nTACAPKRBV2Arvg/zh-cn_image_0000001987311657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8D1831D6FF254E86BBF2860CB0249F3818501E2DF468B163779BE94ACBE5537) |

**变更的接口/组件**

涉及光标的组件：TextInput、TextArea、Search、RichEditor。

**适配指导**

默认UX样式变更，无需适配。

#### 高级组件SelectionMenu默认样式变更

**变更原因**

默认UX样式变更。

**变更影响**

此变更涉及应用适配。

变更前：自定义文本选择菜单点击“更多”后展开菜单会显示内置的置灰项分享翻译搜索。

变更后：自定义文本选择菜单点击“更多”后展开菜单去除内置的置灰项分享翻译搜索。

变更前后对比效果，如下表所示：

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/lDHvT4DbTH2HOIcJsiJHeQ/zh-cn_image_0000001987151801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=505BB4CEA1BD42CD2FA32DA0D4EDE1F896F97CE109F99E3B8274A451EFF18CD6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/0ajB7AbjRnaEJFGAJzUiLg/zh-cn_image_0000001953232382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=89634AC0689FD24A50E735EF6646455DE35D77209D6B392AE3EB4F2F59259070) |

**变更的接口/组件**

高级组件SelectionMenu。

**适配指导**

默认UX样式变更，无需适配。

#### SVG根节点视窗外图片内容裁剪

**访问级别**

公开接口

**变更原因**

修正视觉效果以符合SVG标准。

**变更影响**

此变更涉及应用适配。

```
<svg width="100" height="100" viewBox="0 0 300 300" version="1.1">
    <defs>
        <circle id = "circleId" cx="100" cy="50" r="40"  fill="red"/>
    </defs>
    <polygon points="220,100 300,210 170,250 123,234" style="fill:#cccccc;stroke:#000000;stroke-width:1"/>
    <use href="#circleId" x = "300" y= "150" width="50" height="50"/>
</svg>
```

| 变更前 | 变更后 |
| --- | --- |
| 绘制内容超出根节点视窗区域会显示 | 绘制内容超出根节点视窗区域不显示 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/FvgNs7jSTviDGLTKWZ5u-w/zh-cn_image_0000001987311661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C0DABD06C2179FCC369CADBC574A30BD631FDF2D4E7D5C01385E446F114ED10) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/75oanwv9S8uwOQvqmjUSfw/zh-cn_image_0000001987151805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=D903C8E12722BD008BB07D0505D81AFD5F5ADC8E462C03CD1C44E7BB6934A7DD) |

**变更的接口/组件**

涉及的组件：Image、ImageSpan、Canvas。

**适配指导**

默认效果变更，无需适配，但应注意变更后的行为是否对整体应用显示效果产生影响。

#### Symbol系统资源变更

**变更原因**

默认UX样式变更。

**变更影响**

此变更涉及应用适配。

```
@Extend(SymbolSpan) function style() {
  .fontWeight(FontWeight.Lighter)
  .fontSize(96)
}
@Entry
@Component
struct Index {
  build() {
    Column() {
      Text() {
        SymbolSpan($r('sys.symbol.ohos_wifi')).style()
        SymbolSpan($r('sys.symbol.ohos_trash')).style()
        SymbolSpan($r('sys.symbol.ohos_trash_circle')).style()
        SymbolSpan($r('sys.symbol.ohos_photo')).style()
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus')).style()
        SymbolSpan($r('sys.symbol.ohos_lungs')).style()
        SymbolSpan($r('sys.symbol.ohos_mic')).style()
        SymbolSpan($r('sys.symbol.ohos_circle')).style()

        SymbolSpan($r('sys.symbol.ohos_lock')).style()
        SymbolSpan($r('sys.symbol.ohos_star')).style()
        SymbolSpan($r('sys.symbol.ohos_arrow_up')).style()
      }
    }.width('100%')
  }
}
```

下表例举资源变更前后对比效果：

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/hQHAAGPGSM-VW_3OJtuciw/zh-cn_image_0000001953232386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFCC8B942976A27F340DCBA435F5124E7D53EAE0470A53EB81F0F6F263F34321) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/_3pVaCVbRvWExaccOb3pnA/zh-cn_image_0000001987311665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D026D4A0005698CFFDE78D499E9AB71CD350433E5D1BB28BC955CEC88C74FD) |

**变更的接口/组件**

涉及Symbol资源的组件：SymbolSpan、SymbolGlyph。

**适配指导**

默认UX样式变更，无需适配。

#### 安全控件的背景板变更

**变更原因**

安全控件可设置背景板的属性为不可见或透明，应用可利用此配置将安全控件对用户隐藏，若用户在不知情的情况下触发点击授权，应用就会获取用户的位置、剪切板等敏感信息。

**变更影响**

此变更涉及应用适配。

变更前:

1. 安全控件按钮在构造函数中不设置背景板时，安全控件不展示背景板。
2. 安全控件按钮背景色高八位的α值低于0x1A（例如0x1800ff00）时,安全控件的背景板透明度显示和开发者的设置值一致。

变更后:

1. 安全控件按钮在构造函数中不设置背景板时，安全控件默认展示背景板。
2. 安全控件按钮背景色高八位的α值低于0x1A（例如0x1800ff00）时,安全控件按钮背景色高八位的α值会被系统强制调整为0xff。

**变更的接口/组件**

@internal/component/ets/location_button.d.ts中 LocationButton接口。

@internal/component/ets/save_button.d.ts中 SaveButton接口。

@internal/component/ets/paste_button.d.ts中 PasteButton接口。

**适配指导**

接口使用的示例代码可参考:

[LocationButton接口指导](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-security-components-locationbutton-V5#接口)

[SaveButton接口指导](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-security-components-savebutton-V5#接口)

[PasteButton接口指导](https://developer.huawei.com/consumer/cn/doc/harmonyos-references-V5/ts-security-components-pastebutton-V5#接口)
