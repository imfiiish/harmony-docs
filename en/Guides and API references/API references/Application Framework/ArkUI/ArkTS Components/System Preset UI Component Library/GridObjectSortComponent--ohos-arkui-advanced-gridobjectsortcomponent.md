---
title: "GridObjectSortComponent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-gridobjectsortcomponent
fileName: ohos-arkui-advanced-gridobjectsortcomponent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:40"
---
# GridObjectSortComponent

**GridObjectSortComponent** is a grid object organizer that you can use to edit, drag to sort, add, and delete grid objects.

- This component is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **GridObjectSortComponent** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **GridObjectSortComponent** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **GridObjectSortComponent** component.

#### Modules to Import

```
import { GridObjectSortComponent, GridObjectSortComponentItem, GridObjectSortComponentOptions, GridObjectSortComponentType , SymbolGlyphModifier } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### GridObjectSortComponent

GridObjectSortComponent({options: GridObjectSortComponentOptions, dataList: Array<GridObjectSortComponentItem>, onSave: (select: Array<GridObjectSortComponentItem>, unselect: Array<GridObjectSortComponentItem>) => void, onCancel: () => void })

Creates a **GridObjectSortComponent** component.

**Decorator**: @Component

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| options | [GridObjectSortComponentOptions](#gridobjectsortcomponentoptions) | Yes | @Prop | Component configuration. |
| dataList | Array<[GridObjectSortComponentItem](#gridobjectsortcomponentitem)> | Yes | - | Data to pass. The maximum data length is 50 characters. If it is exceeded, only the first 50 characters are used. |
| onSave | (select: Array<[GridObjectSortComponentItem](#gridobjectsortcomponentitem)>, unselect: Array<[GridObjectSortComponentItem](#gridobjectsortcomponentitem)>) => void | Yes | - | Callback invoked when changes are saved. The data after the changes is returned. |
| onCancel | () => void | Yes | - | Callback invoked when changes are canceled. |

#### GridObjectSortComponentOptions

Provides configuration options for the **GridObjectSortComponent** component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [GridObjectSortComponentType](#gridobjectsortcomponenttype) | No | Yes | Component display type: text only or\|image with text. Default value: **GridObjectSortComponentType.TEXT** |
| imageSize | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Image size, in vp. The value must be greater than or equal to 0. Default value: **56vp**. |
| normalTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Title displayed in the non-editing state. Default value: **Channel** |
| showAreaTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | First subtitle of the display area. Default value: **Drag to sort** |
| addAreaTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Second subtitle of the display area. Default value: **Tap to add** |
| editTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Title displayed in the editing state. Default value: **Edit** |

#### GridObjectSortComponentType

Enumerates display types for nodes in the **GridObjectSortComponent** component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Value | Description |
| --- | --- | --- |
| IMAGE_TEXT | "image_text" | Image with text. |
| TEXT | "text" | Text only. |

#### GridObjectSortComponentItem

Provides data item configuration for the **GridObjectSortComponent** component.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number \| string | No | No | Data ID, which must be unique. The default value is an empty string. **Atomic service API**: This API can be used in atomic services since API version 12. |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text information. **Atomic service API**: This API can be used in atomic services since API version 12. |
| selected | boolean | No | No | Whether the grid object has been added. The value **true** means that the grid object has been added, and **false** means the opposite. **Atomic service API**: This API can be used in atomic services since API version 12. |
| url | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | URL of the image. Required when **GridObjectSortComponentType** is set to **IMAGE_TEXT**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| symbolStyle18+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | Yes | Symbol resource of the image. Required when **GridObjectSortComponentType** is set to **IMAGE_TEXT**. The priority of this property is higher than that of **url**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| order | number | No | No | Sequence number. The value must be greater than or equal to 0. Default value: **0**. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Example

This example illustrates the basic usage of the **GridObjectSortComponent** component, involving component configuration initialization, data initialization, and the use of the save and cancel APIs.

```
import { GridObjectSortComponent, GridObjectSortComponentItem, GridObjectSortComponentOptions, GridObjectSortComponentType, SymbolGlyphModifier } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  // Initialize the component data.
  @State dataList: GridObjectSortComponentItem[] = [
    {
      id: 0,
      url: $r('sys.media.ohos_save_button_filled'),
      text: 'Download',
      selected: true,
      order: 3
    },
    {
      id: 1,
      url: $r('sys.media.ohos_ic_public_web'),
      text: 'Network',
      selected: true,
      order: 9
    },
    {
      id: 2,
      url: $r('sys.media.ohos_ic_public_video'),
      text: 'Video',
      selected: false,
      order: 1
    },
    {
      id: 3,
      symbolStyle: new SymbolGlyphModifier($r('sys.symbol.record_circle')),
      text: 'Record',
      selected: false,
      order: 4
    }
  ]

  // Initialize the component configuration information.
  @State option: GridObjectSortComponentOptions = {
    type: GridObjectSortComponentType.IMAGE_TEXT,
    imageSize: 45,
    normalTitle: 'Menu',
    editTitle: 'Edit',
    showAreaTitle: 'Drag to sort',
    addAreaTitle: 'Tap to add'
  }

  build() {
    Column() {
      GridObjectSortComponent({
        options: this.option,
        dataList: this.dataList,
        // Callback invoked when changes are saved. The data after the changes is returned.
        onSave: (
          select: Array<GridObjectSortComponentItem>,
          unselect: Array<GridObjectSortComponentItem>
        ) => {
          // save ToDo
        },
        // Callback invoked when changes are canceled.
        onCancel: () =>{
          // cancel ToDo
        }
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/A2d_GOIFSKCvgANsS-lijQ/en-us_image_0000002828671401.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0131A54BEE6FD463022771EECFAFC1198DA2251E0C9B5FE4E1566D0C283DF46)
