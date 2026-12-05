---
title: "@ohos.arkui.uiMaterial (系统材质)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uimaterial
fileName: arkts-apis-uimaterial
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS API > UI界面"
updated: "2026-11-30 07:21:53"
---
# @ohos.arkui.uiMaterial (系统材质)

本模块提供系统材质的接口定义。不同的系统材质对应不同的UI效果，包括背景色[backgroundColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor)、边框颜色[borderColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor)、边框宽度[borderWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth)、阴影[shadow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow)、材质层滤镜[materialFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23)效果。当前提供的系统材质为沉浸式材质类型[ImmersiveMaterial](#immersivematerial)，其设备兼容性和算力分档表现，请参考[ImmersiveMaterial](#immersivematerial)的描述。

开发指导请参考[沉浸光感](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-immersive-light-sense-overview)指南文档。

**起始版本：** 26.0.0

#### 导入模块

```
import { uiMaterial } from '@kit.ArkUI';
```

#### ImmersiveMaterial

沉浸式材质类，继承自[Material](#material)。

组件上设置ImmersiveMaterial时，

- 指定弹窗类组件（AlertDialog、ActionSheet、CustomDialog、CalendarPickerDialog、DatePickerDialog、TimePickerDialog、TextPickerDialog、SelectionMenu、AlphabetIndexer弹窗、Text设置copyOption后长按或双击触发的文本菜单）的沉浸光感效果可在全页面生效。
- 指定弹窗类接口（PromptAction、ArkUI_NativeDialog、@ohos.promptAction (弹窗)、Popup控制、Tips控制、菜单控制、半模态转场）的沉浸光感效果可在全页面生效。
- Slider、Toggle、Select的沉浸光感效果可在全页面生效。
- 其他组件仅在Navigation/NavDestination标题栏或横向Tabs中barPosition为BarPosition.End的底部TabBar中生效。在其他区域中设置沉浸光感效果不生效。

沉浸式材质根据设备是否支持沉浸式材质和设备算力有分档表现：

- 判断支持的设备：可通过uiMaterial.isImmersiveMaterialSupported判断设备是否支持沉浸式材质。在不支持沉浸式材质的设备上可设置沉浸式材质但无效果。
- 获取算力等级：在支持沉浸式材质的设备上，可通过uiMaterial.getGlobalMaterialLevel获取设备的材质等级。
- 高算力和中算力设备：通过材质层滤镜属性materialFilter和阴影shadow属性实现材质效果。当systemMaterial属性生效后，已设置的背景色属性backgroundColor会被恢复为透明色，已设置的边框宽度borderWidth属性会被恢复为无边框效果。
- 低算力设备：通过背景色backgroundColor、边框颜色borderColor、边框宽度borderWidth、阴影shadow属性实现材质效果。
- 系统设置的影响：同一材质的效果，会受到系统设置应用中沉浸光感配置项的影响，不同强弱程度的沉浸光感配置下，材质的参数和效果存在差异。

#### constructor

constructor(options?: ImmersiveOptions)

ImmersiveMaterial的构造函数。创建的ImmersiveMaterial对象需通过组件的[systemMaterial](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial)通用属性设置到组件上才能生效，其设备兼容性和算力分档表现参考[ImmersiveMaterial](#immersivematerial)的描述。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| options | [ImmersiveOptions](#immersiveoptions) | 否 | 系统材质配置选项，包括材质样式、材质层赋色等。 默认值参考ImmersiveOptions接口各参数的默认值，即{style:uiMaterial.ImmersiveStyle.REGULAR, materialColor:undefined, colorInvert:false, applyShadow:true, interactive:false, lightEffect:undefined}。 |

#### Material

系统材质对象基类。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**卡片能力：** 从API版本26.0.0开始，该接口支持在ArkTS卡片中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

#### empty

static get empty(): Material

返回空材质对象，用于组件单独关闭沉浸式系统材质效果。使用方式为uiMaterial.Material.empty。

可通过设置systemMaterial(uiMaterial.Material.empty)来单独关闭某个组件的沉浸式系统材质效果。如果组件不支持组件级沉浸式系统材质接口，则无法通过此方法关闭材质效果。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [Material](#material) | 返回空材质对象，表示无材质效果。 |

#### MaterialType

系统材质类型枚举。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| IMMERSIVE | 2 | 沉浸式材质类型。仅用于[MaterialInfo](#materialinfo)接口的type属性标识当前配置的材质类型，不映射到底层功能。实际材质效果通过[ImmersiveMaterial](#immersivematerial)类实现。 |

#### MaterialState

材质使能状态枚举，表示应用级沉浸式系统材质配置的状态。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| DEFAULT | 0 | 默认模式。[弹出框Dialog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-base-dialog-overview)、[即时反馈（Toast）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-toast)、[AlphabetIndexer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-alphabet-indexer)在组件本身未设置背景颜色、模糊参数和阴影参数时默认开启沉浸式系统材质；[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)设置[copyOption](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#copyoption9)后长按或双击触发的文本菜单默认开启沉浸式系统材质；其他组件由应用主动设置。 |
| ENABLE | 1 | 使能模式。[弹出框Dialog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-base-dialog-overview)、[即时反馈（Toast）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-toast)、[AlphabetIndexer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-alphabet-indexer)、[ChipGroup](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup)、[ChipGroupV2](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chipgroupv2)、[Chip](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chip)、[ChipV2](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chipv2)、[Select](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-select)、[菜单控制](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-menu)、[Toggle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-toggle)、[SegmentButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton)、[SegmentButtonV2](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2)、[Slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider)、[SelectionMenu](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu)、[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)、[NavDestination](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination)组件默认开启沉浸式系统材质；[Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)设置[copyOption](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#copyoption9)后长按或双击触发的文本菜单默认开启沉浸式系统材质；[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)设置[barFloatingStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barfloatingstyle)并生效悬浮样式，页签栏Tabbar默认开启沉浸式系统材质。此模式下，沉浸式系统材质样式生效的优先级高于组件本身设置的背景色、模糊、阴影和边框样式。其他组件需开发者主动设置。 |
| DISABLE | 2 | 禁用模式。所有组件禁止开启沉浸式系统材质，即使主动为组件设置沉浸式系统材质参数也不会生效。 |

#### MaterialInfo

材质配置信息，包含材质使能状态和材质类型。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| state | [MaterialState](#materialstate) | 否 | 否 | 材质使能状态配置，决定当前应用沉浸式系统材质的使能模式。不同状态影响组件默认是否开启沉浸式系统材质效果，具体参考[MaterialState](#materialstate)枚举说明。 |
| type | [MaterialType](#materialtype) | 否 | 否 | 系统材质类型标识，表示当前配置对应的材质类型，开发者无需也无法通过配置文件设置。该值仅用于类型标识，不映射到底层功能。 |

#### uiMaterial.getMaterialInfo

getMaterialInfo(): MaterialInfo

获取当前应用的材质配置信息。在需要根据材质使能状态决定组件是否开启或关闭沉浸式系统材质效果时，可调用此方法获取配置信息。返回的配置信息来自应用在[module.json5](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中配置的metadata。只有在entry类型的module中配置的metadata才会生效。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [MaterialInfo](#materialinfo) | 返回当前应用的材质配置信息，包含材质使能状态和材质类型。 |

#### ImmersiveStyle

沉浸式材质样式枚举。不同的材质样式对应不同的材质参数，主要包括材质的模糊程度、高光效果等。开发者可根据UI场景需要选择合适的材质样式：悬浮按钮和轻量提示建议使用ULTRA_THIN或THIN样式，常规内容区域和卡片建议使用REGULAR样式，需要强调层次感或遮挡背景的场景建议使用THICK或ULTRA_THICK样式。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| ULTRA_THIN | 0 | 超薄样式。材质层超薄，具有很强的透明效果。 |
| THIN | 1 | 薄样式。材质层薄，具有较强的透明效果。 |
| REGULAR | 2 | 常规样式。材质层的厚度常规，具有适度的透明和模糊效果。 |
| THICK | 3 | 厚样式。材质层厚，模糊效果较强。 |
| ULTRA_THICK | 4 | 超厚样式。材质层超厚，模糊效果很强。 |

#### MaterialLevel

材质等级枚举，表示设备的算力等级。可通过[uiMaterial.getGlobalMaterialLevel](#uimaterialgetglobalmateriallevel)获取当前设备的材质等级。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| EXQUISITE | 0 | 高算力设备的材质等级。 |
| GENTLE | 1 | 中算力设备的材质等级。 |
| SMOOTH | 2 | 低算力设备的材质等级。 |

#### uiMaterial.getGlobalMaterialLevel

getGlobalMaterialLevel(): MaterialLevel

获取全局材质等级，与设备算力相关。该配置项由设备定义，不可修改。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [MaterialLevel](#materiallevel) | 返回设备的材质等级。 |

#### uiMaterial.isImmersiveMaterialSupported

isImmersiveMaterialSupported(): boolean

判断当前设备是否支持沉浸式系统材质[ImmersiveMaterial](#immersivematerial)。该配置项由设备定义，不可修改。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| boolean | 当前设备是否支持ImmersiveMaterial。true表示当前设备支持ImmersiveMaterial，false表示不支持。 |

#### LightEffectOptions

沉浸式材质的光感交互反馈配置。光感交互反馈是指组件在用户触摸交互时，材质表面呈现动态光感变化的视觉效果。用于自定义反馈光感的颜色。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) | 否 | 是 | 自定义交互反馈光感的颜色。设置后，交互反馈光感将使用该颜色作为显示颜色，替代默认的白色光感效果。 默认值：Color.White |

#### ImmersiveOptions

沉浸式材质参数。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| style | [ImmersiveStyle](#immersivestyle) | 否 | 是 | 材质样式。不同样式对应不同的材质参数，影响材质的厚度。 **说明**：该参数仅对支持沉浸式材质的高算力和中算力设备的显示效果生效。 默认值：uiMaterial.ImmersiveStyle.REGULAR |
| materialColor | [ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) | 否 | 是 | 材质层赋色。不同算力档位下生效方式不同： - 高算力和中算力设备：不设置该参数或该参数为undefined时，不额外混合纯色效果；设置为有效颜色值时，在材质层滤镜效果的基础上再混合一层纯色效果；若设置的颜色为纯不透明颜色，会遮挡材质层滤镜效果。 - 低算力设备：不设置该参数或该参数为undefined时，生效材质自带的背景色效果；设置为有效颜色值时，该颜色作为背景色[backgroundColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor)属性值生效。 **说明**：该参数对支持沉浸式材质的所有档位的算力设备的显示效果生效。 默认值：undefined |
| colorInvert | boolean | 否 | 是 | 设置了材质对象的节点的子树是否自动将颜色适配为材质背景色的反色。 若为false，则不会自动反色。 若为true，则当材质样式满足系统定义的反色条件时才会自动反色。具体的使用限制如下： - 自动反色仅在高算力和中算力设备上生效，低算力设备上设置colorInvert不会产生视觉效果差异。 - 自动反色与系统沉浸光感的强弱配置相关，沉浸式系统材质越薄、沉浸光感越强，越容易符合反色要求。 - 自动反色能力使用硬编码的颜色值（如Color.White、'#FFFFFFFF'）不会触发自动反色，仅对以下属性接口设置特殊资源（见下表1）值时生效： Text组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#fontcolor)，Button组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-button#fontcolor)，SymbolGlyph组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-symbolglyph#fontcolor)，Image组件的[fillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#fillcolor)，Search组件的[placeholderColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#placeholdercolor)、[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#fontcolor10)，[searchIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#searchicon10)中的图标颜色、[cancelButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#cancelbutton10)中的图标颜色、[caretStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#caretstyle10)中的光标颜色，[searchButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search#searchbutton) 中的按钮颜色，TabContent组件的[tabBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabcontent#tabbar)属性使用[BottomTabBarStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabcontent#bottomtabbarstyle9)，Chip组件的[prefixIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chip#prefixiconoptions)、suffixIcon属性的[fillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chip#iconcommonoptions)，[label](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chip#labeloptions)属性的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chip#labeloptions)，ChipGroup组件的[itemStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#chipitemstyle)的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#chipitemstyle)，TextArea组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textarea#fontcolor)、[placeholderColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textarea#placeholdercolor)，TextInput组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput#fontcolor)、[placeholderColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput#placeholdercolor)，SegmentButton组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#属性-1)、[selectedFontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#属性-1)，SegmentButtonV2组件的[itemFontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)、[itemSelectedFontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)、[itemIconFillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)、[itemSelectedIconFillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)、[itemSymbolFontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)、[itemSelectedSymbolFontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2)，Swiper组件的[fontColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#fontcolor)。 默认值：false |
| applyShadow | boolean | 否 | 是 | 是否添加材质的阴影效果。 当该参数为true时，材质中的阴影效果固定生效，优先于[shadow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow)通用属性。当该参数为false时，shadow通用属性生效，材质的阴影效果不生效。 **说明**：该参数对支持沉浸式材质的所有档位的算力设备的显示效果生效。 默认值：true |
| interactive | boolean | 否 | 是 | 是否启用交互形变效果。交互形变效果是指组件在用户交互时产生形变的视觉反馈效果。 当该参数为true时，启用交互形变效果。当该参数为false时，不启用交互形变效果。 **说明**：该参数对支持沉浸式材质的所有档位的算力设备的显示效果生效。 默认值：false |
| lightEffect | [LightEffectOptions](#lighteffectoptions) \| null | 否 | 是 | 光感交互反馈效果参数。传入LightEffectOptions对象时启用光感交互反馈；传入null时显式禁用光感交互反馈效果；不传入时默认为undefined，取决于组件是否默认有交互光感效果。 **说明**：该参数仅对支持沉浸式材质的高算力和中算力设备的显示效果生效。 默认值：undefined，跟随组件的默认效果。 |

**表1** 特殊资源值对应的深浅色值

| 特殊资源值 | 浅色 | 深色 |
| --- | --- | --- |
| $r('sys.color.brand') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.brand_font') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.warning') | #FFE84026 | #FFD94838 |
| $r('sys.color.font_on_primary') | #FFFFFFFF | #FFFFFFFF |
| $r('sys.color.font_primary') | #E5000000 | #E5FFFFFF |
| $r('sys.color.font_secondary') | #99000000 | #99FFFFFF |
| $r('sys.color.font_tertiary') | #66000000 | #66FFFFFF |
| $r('sys.color.font_fourth') | #33000000 | #33FFFFFF |
| $r('sys.color.font_emphasize') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.icon_primary') | #E5000000 | #E5FFFFFF |
| $r('sys.color.icon_secondary') | #99000000 | #99FFFFFF |
| $r('sys.color.icon_tertiary') | #66000000 | #66FFFFFF |
| $r('sys.color.icon_fourth') | #33000000 | #33FFFFFF |
| $r('sys.color.icon_emphasize') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.icon_sub_emphasize') | #660A59F7 | #665291FF |
| $r('sys.color.comp_background_primary_contrary') | #FFFFFFFF | #FFE5E5E5 |
| $r('sys.color.comp_background_primary_contrary_secondary') | #FFFFFFFF | #FF666666 |
| $r('sys.color.comp_background_secondary') | #19000000 | #19FFFFFF |
| $r('sys.color.comp_background_tertiary') | #0C000000 | #19FFFFFF |
| $r('sys.color.comp_background_emphasize') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.comp_emphasize_secondary') | #330A59F7 | #33317AF7 |
| $r('sys.color.comp_emphasize_tertiary') | #190A59F7 | #19317AF7 |
| $r('sys.color.comp_divider') | #33000000 | #33FFFFFF |
| $r('sys.color.interactive_hover') | #0C000000 | #19FFFFFF |
| $r('sys.color.interactive_focus') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.interactive_pressed') | #19000000 | #26FFFFFF |

#### 示例

#### 示例1（设置沉浸式系统材质）

本示例介绍如何将沉浸式材质的[ImmersiveMaterial](#immersivematerial)对象通过[systemMaterial](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial)属性设置给组件。

从API版本26.0.0开始，新增ImmersiveMaterial对象和systemMaterial属性。

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct SystemMaterialPage {
  @State currentStyle: uiMaterial.ImmersiveStyle = uiMaterial.ImmersiveStyle.ULTRA_THIN;
  private styles: uiMaterial.ImmersiveStyle[] = [
    uiMaterial.ImmersiveStyle.ULTRA_THIN,
    uiMaterial.ImmersiveStyle.THIN,
    uiMaterial.ImmersiveStyle.REGULAR,
    uiMaterial.ImmersiveStyle.THICK,
    uiMaterial.ImmersiveStyle.ULTRA_THICK,
  ];

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // $r('app.media.invert')需要替换为开发者所需的图像资源文件
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'ULTRA_THIN')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'THIN')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'REGULAR')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'THICK')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'ULTRA_THICK')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .animationDuration(400)
      .barFloatingStyle({
        systemMaterial: new uiMaterial.ImmersiveMaterial({
          style: this.currentStyle,
        }),
        maskColor: Color.Transparent,
      })
      .barOverlap(true)
      .onChange((index: number) => {
        this.currentStyle = this.styles[index];
      })
      .barWidth(500)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

在支持沉浸式材质的低算力设备上表现：

ULTRA_THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/_idGI2UDRwu5nxRtFjd6sA/zh-cn_image_0000002797993316.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=76C1BFC73C550EA950C1AB6F55DD53644012429C533D3478DFB1626873F79AFC)

THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/iVryF6F7RxK9jQq0pE3m7w/zh-cn_image_0000002826633187.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=322E9653C9061CEF7C1382F5E930E8985487B5A60019E7D07AFE3B00B2015A66)

REGULAR样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/hhtXZIpoTS-uGZ1hZltOEQ/zh-cn_image_0000002826513245.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B62758027B0D0D72AF2BCF77A64FA1D8F00D45F3F44A9C2E0731A9FC0A7E664)

THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/u086TRutTMKm1PrmdNHOsA/zh-cn_image_0000002798153246.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C2A888C41C8B36CE64FB04172FCF2490F306283154936EA9E855474E5954E29)

ULTRA_THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/7MeSrgR8RT-ldi2LDzMasQ/zh-cn_image_0000002797993318.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDAEE128EE2270765AC9BE588BF4F6877AD6735410D599691C654BCF2B314AFD)

在支持沉浸式材质的中算力设备上表现：

ULTRA_THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Kr505r7HSV2vaKzR4TuIUQ/zh-cn_image_0000002826633189.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=8346754B33E5659B854FEEA60F3A925E270BBFF11AAFED3F896E1E35004B022D)

THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/of6F4YfMR3a7LEeHueW27Q/zh-cn_image_0000002826513247.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=100B0659C75DE8B6869EBCF7F2EF06AB6ACABA11E93E16F289CF5F4A95947477)

REGULAR样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/GrW3oNdaTHu6xx2dQtnBRQ/zh-cn_image_0000002798153248.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBFCAA6549C372F30895B64E284975A3609718DDC8CE21CF4E7933FCF1BD5399)

THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/rCpQW6vQSaqO9ufgdeDN2w/zh-cn_image_0000002797993320.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=875D7F7ED4E2FF099AEB2A2A0F57E8F762E17EE44D8BC892E970E1F3C5A71CD5)

ULTRA_THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/Y0BwQvMZQ3GoHFNe9WsjRg/zh-cn_image_0000002826633191.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=C93D974D80C2B9CB4B426D7EEB1945FCAC0DF19DBB8CE429E576DF37D1E30554)

在支持沉浸式材质的高算力设备上表现：

ULTRA_THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/CY0PzM6YQJaJ3aujmBiH_Q/zh-cn_image_0000002826513249.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAE17AF98816FF1062FAFE99AAE05BE5D801FBDFFE064564B3D9344EC4559E38)

THIN样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/KVJ9Rb-GTreVeTdNwLRHiA/zh-cn_image_0000002798153250.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AE48A2C97B039865807D8D15F314C14A2B151CC95E6098ECB06B85A5CEF82C7)

REGULAR样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/L2wpZ0OGQbuY90kkyo4VeA/zh-cn_image_0000002797993322.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=81C7760ED562973AAD574A7F92AEE8DB04D6B5FD677D57C0DD88F16B28D0D4A3)

THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/gQGMCpKkTgOmlvoc8WFX5Q/zh-cn_image_0000002826633193.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=6569C6A9AB93F9668ACEEEFCE5AA6B33A8A743E9A060130C5D4C8630E79FCD9F)

ULTRA_THICK样式：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/y2jWoFJiSwmniviSDKHQwQ/zh-cn_image_0000002826513251.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=92743F2D95FA9E5CB4C91AA49C652DBEEBC1CB99E58F53A5D29D7E3DC8DC76E7)

#### 示例2（获取材质配置信息并使用空材质关闭沉浸式系统材质）

本示例介绍如何通过[uiMaterial.getMaterialInfo](#uimaterialgetmaterialinfo)获取当前应用的材质配置信息，并根据配置状态使用[empty](#empty)关闭特定组件的沉浸式系统材质效果。

从API版本26.0.0开始，新增uiMaterial.getMaterialInfo方法和empty方法。

首先在[module.json5](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)文件中配置开关信息，需注意只有在entry类型的module中配置才会生效。

```
{
  "module": {
    // ···
    "type": "entry", // 需注意只有在entry类型的module中配置才会生效。
    // ···
    "metadata": [{
      "name": "ohos.arkui.UIMaterial.state",
      "value": "enable"
    }],
    // ···
  }
}
```

然后按照如下内容编写示例代码。

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct MaterialInfoPage {
  // 获取材质配置信息
  private info: uiMaterial.MaterialInfo = uiMaterial.getMaterialInfo();

  build() {
    Column() {
      Column({ space: 20 }) {
        Column() {
          Text(`MaterialState: ${this.info.state}`)
            .fontSize(16)
          Text(`MaterialType: ${this.info.type}`)
            .fontSize(16)
        }
        .backgroundColor(Color.White)
        .padding(15)

        // 根据状态决定组件行为
        if (this.info.state === uiMaterial.MaterialState.ENABLE) {
          // Toggle组件默认开启沉浸式系统材质
          Toggle({ type: ToggleType.Switch })
            .width(100)
            .height(50)
          // 单独关闭Toggle组件的沉浸式系统材质
          Toggle({ type: ToggleType.Switch })
            .width(100)
            .height(50)
            .systemMaterial(uiMaterial.Material.empty)
        }
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
      // $r('app.media.img')需要替换为开发者所需的图像资源文件
      .backgroundImage($r('app.media.img'))

    }.width('100%').height('100%')
  }
}
```

在支持沉浸式材质的高算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/YQ33qUWzS6-rFEXT7dEqcg/zh-cn_image_0000002798153252.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4BFA89A3DBE713703596507C0A4037D36C48FD39D0D6720340B924956DE1F17)

在支持沉浸式材质的中算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/j7SBz4T3Qlu4seqR1khLLQ/zh-cn_image_0000002797993324.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=400C1A19F702FA6D4E91539ECAABDA56B212637AE0CA1D1999066A416F7FF46B)

在支持沉浸式材质的低算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/aPBVedeEQaGZeRy_chTyQQ/zh-cn_image_0000002826633195.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=273E533892341B527F4847DD200BFD760179C2C38FB97F098A5CB265B56793CC)

#### 示例3（设置组件材质的交互形变效果）

本示例介绍如何通过[ImmersiveOptions](#immersiveoptions)中的interactive接口使组件实现交互形变效果。

从API版本26.0.0开始，新增interactive接口。

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // $r('app.media.invert')需要替换为开发者所需的图像资源文件。
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab1')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .barFloatingStyle({
        systemMaterial: new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
          // 开启交互形变效果
          interactive: true,
        }),
        maskColor: Color.Transparent,
      })
      .barOverlap(true)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

在支持沉浸式材质的高算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/nwkV2SYLQuem1j_C-f2jSg/zh-cn_image_0000002826513253.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=B873C5C6932DE4B3E5B351FE201A0E31FAE0EA214D496E6408AA1C486EF0F38A)

在支持沉浸式材质的中算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/zP0IIKZjSK-5ac_RjB3pCA/zh-cn_image_0000002798153254.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC1B4233BD730BE33A436782B0DFA9EA534842E9EF68AE0F1743842C5FA20072)

在支持沉浸式材质的低算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/QWth58wXRbCR_urL6-cbRA/zh-cn_image_0000002797993326.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9612C016E03F3D41764E7B1CCC85C2EC1B224703A57E732E71D6947A0528C43)

#### 示例4（设置组件材质的光感交互反馈效果）

本示例介绍如何通过[ImmersiveOptions](#immersiveoptions)中的lightEffect接口使组件实现光感交互反馈效果。

从API版本26.0.0开始，新增lightEffect接口。

```
// xxx.ets
import { uiMaterial } from '@kit.ArkUI';

@Styles
function systemMaterialStyle() {
  .margin(5)
  .width(70)
  .height(70)
  .borderRadius(50)
}

@Entry
@Component
struct NavigationTitleMaterialDemo {
  @State myMaterial: uiMaterial.ImmersiveMaterial = new uiMaterial.ImmersiveMaterial({
    style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
    interactive: true,
    lightEffect: {},
  });
  @State titleHeight: number = 100;

  @Builder
  CustomMenuBuilder() {
    Stack() {
      Row() {
        Text('Title')
          .fontSize(30)
          .fontColor(Color.White)
          .margin({ right: 50 })

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)
      }
      .justifyContent(FlexAlign.End)
    }
    .width('100%')
    .height(this.titleHeight)
  }

  build() {
    Stack() {
      // $r('app.media.invert')需要替换为开发者所需的图像资源文件
      Image($r('app.media.invert'))
      Navigation() {
        // 页面内容
      }
      .title({ builder: this.CustomMenuBuilder(), height: this.titleHeight })
    }
    .width('100%')
    .height('100%')
  }
}
```

在支持沉浸式材质的高算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/1YoD_RBSTiq3GtFCQ9dFDg/zh-cn_image_0000002826633197.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6ABB2FB4F0ECB363869C707035AB428B3C348CC9D7A0AACD125A9C4113EE471)

在支持沉浸式材质的中算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/PFrv4DHdSOqtGCI30G7A3Q/zh-cn_image_0000002826513255.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=69653F472D06DEC44494135DD9D03E112463473873E1118DF2500A78DE6CC816)

在支持沉浸式材质的低算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/DQZ3c7G8RNmOCofnk4rzxg/zh-cn_image_0000002798153256.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D77CD9759D3C8146156688EFEF37055240183E997BD0A874DD44448CBEC6943)

#### 示例5（查询材质等级与是否支持沉浸式材质）

本示例介绍如何通过[getGlobalMaterialLevel](#uimaterialgetglobalmateriallevel)获取设备的材质等级，并通过[isImmersiveMaterialSupported](#uimaterialisimmersivematerialsupported)判断设备是否支持沉浸式材质，据此决定是否为组件设置沉浸式材质。通过此种适配方式，应用可以在支持和不支持沉浸式材质的不同设备上复用同一套代码，在不支持沉浸式材质的设备上自动降级为普通样式，无需为不同设备编写不同代码。

从API版本26.0.0开始，新增getGlobalMaterialLevel和isImmersiveMaterialSupported方法。

```
// xxx.ets
import { uiMaterial } from '@kit.ArkUI';

@Styles
function systemMaterialStyle() {
  .margin(5)
  .width(70)
  .height(70)
  .borderRadius(50)
}

@Entry
@Component
struct NavigationTitleMaterialDemo {
  private materialLevel: uiMaterial.MaterialLevel = uiMaterial.getGlobalMaterialLevel(); // 材质档位由设备决定，应用运行后不会改变
  private isSupported: boolean = uiMaterial.isImmersiveMaterialSupported(); // 是否支持沉浸式材质由设备决定，应用运行后不会改变
  @State titleHeight: number = 100;

  @Builder
  CustomMenuBuilder() {
    Stack() {
      Row() {
        Text('Title')
          .fontSize(30)
          .fontColor(Color.White)
          .margin({ right: 50 })

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor(this.isSupported ? Color.Transparent :
          '#f2f1f3f5') // 背景色写到systemMaterial之前，在支持沉浸式材质的低算力设备上，沉浸式材质中包含的背景色效果最终生效
        // 在支持沉浸式材质的设备上，设置透明的背景色和沉浸式材质，沉浸式材质后设置生效；在不支持沉浸式材质的设备上，设置'#f2f1f3f5'的背景色和undefined的无材质效果，'#f2f1f3f5'的背景色属性生效
        .systemMaterial(this.isSupported ? new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
        }) : undefined)

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor(this.isSupported ? Color.Transparent :
          $r('sys.color.comp_background_emphasize')) // 背景色写到systemMaterial之前，在支持沉浸式材质的低算力设备上，沉浸式材质中包含的背景色效果最终生效
        // 在支持沉浸式材质的设备上，设置透明的背景色和带赋色的沉浸式材质，带赋色的沉浸式材质后设置生效；在不支持沉浸式材质的设备上，设置资源值的背景色和undefined的无材质效果，资源值的背景色属性生效
        .systemMaterial(this.isSupported ? new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
          materialColor: $r('sys.color.comp_background_emphasize'),
        }) : undefined)

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor($r('sys.color.comp_background_emphasize')) // 背景色写到systemMaterial之前，在支持沉浸式材质的低算力设备上，沉浸式材质中包含的背景色效果最终生效
        // 在支持沉浸式材质的设备上，如果是高算力或中算力设备，后设置的沉浸式材质会清除背景色效果为透明色，使用材质效果；如果是低算力设备，后设置的沉浸式材质中包含的背景色效果覆盖了backgroundColor属性的效果，使用材质颜色
        // 在不支持沉浸式材质的设备上，设置systemMaterial无作用，资源值的背景色属性生效
        .systemMaterial(new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
          materialColor: $r('sys.color.comp_background_emphasize')
        }))
      }
      .justifyContent(FlexAlign.End)
    }
    .backgroundColor('#99000000')
    .width('100%')
    .height(this.titleHeight)
  }

  build() {
    Stack() {
      // $r('app.media.invert')需要替换为开发者所需的图像资源文件
      Image($r('app.media.invert'))

      Navigation() {
        Column() {
          Text(`MaterialLevel: ${this.materialLevel}`)
            .fontSize(16)

          Text(`IsImmersiveMaterialSupported: ${this.isSupported}`)
            .fontSize(16)
        }
        .backgroundColor(Color.White)
        .margin({ top: 100 })
        .padding(15)
      }
      .title({ builder: this.CustomMenuBuilder(), height: this.titleHeight })
    }
    .width('100%')
    .height('100%')
  }
}
```

在支持沉浸式材质的高算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/Zq1B4l9FRCqpmnppiFmV9Q/zh-cn_image_0000002797993328.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=73E7BA234BEDA894737B1FB8750E747F4389BEBEAE702BAAB658E08A32FD77B2)

在支持沉浸式材质的中算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/iyjszzwwSdat8Km_TMK3yw/zh-cn_image_0000002826633199.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=6072098D4A39008DDB3D8CBAC29895E0B7DE031ECAF349D5CCB8B0899E05188E)

在支持沉浸式材质的低算力设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/zGSze27iQOyrjZQLryO7pw/zh-cn_image_0000002826513257.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=B60480FAB543F51E8C3A5ADC64595FA46F24FF586353CA9791204D510DCF12E2)

在不支持沉浸式材质的设备上表现：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/IqQ87kDEQXuTHlsXE5hbig/zh-cn_image_0000002798153258.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121226Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DCD904527EB689E4EF4D2607D3644CF92698F27E40B92538B276DA2C5F437B8)
