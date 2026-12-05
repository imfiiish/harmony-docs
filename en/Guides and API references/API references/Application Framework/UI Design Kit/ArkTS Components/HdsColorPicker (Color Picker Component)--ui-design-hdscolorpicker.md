---
title: "HdsColorPicker (Color Picker Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdscolorpicker
fileName: ui-design-hdscolorpicker
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:56"
---
# HdsColorPicker (Color Picker Component)

The color picker component featuring color selection and favorites management, supports three modes: Grid, Spectrum, and Sliders.

**Since**: 26.0.0

#### Modules to Import

```
import { HdsColorPicker, HdsColorPickerTabType, HdsColorPickerOptions } from '@kit.UIDesignKit';
```

#### Child Components

None

#### Attributes

[Universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are not supported.

#### Events

[Universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### HdsColorPicker

HdsColorPicker({initialColor?: string, onColorSelected: HdsColorSelectedCallback, initialFavoriteColors?: Array<string>, onFavoriteColorsUpdate?: HdsFavoritesUpdateCallback, options?: HdsColorPickerOptions, isColorPickerShow?: boolean, onShowStatusChanged?: HdsColorPickerShowStatusChangeEvent})

Defines the color picker component.

**Decorator**: @ComponentV2

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since**: 26.0.0

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| initialColor | string | No | @Param | Initial color of the color picker. The color value can be in hexadecimal ARGB format, for example, **'#FFFF0000'**. The default value is **undefined**. |
| onColorSelected | [HdsColorSelectedCallback](#hdscolorselectedcallback) | Yes | @Event | Callback invoked when a color is selected. |
| initialFavoriteColors | Array<string> | No | @Param @Once | Initial list of favorite colors of the color picker. The color value can be in hexadecimal ARGB format, for example, **'#FFFF0000'**. **Note**: The @Once decorator takes effect only when the component is rendered for the first time. Subsequent updates will not trigger re-rendering. |
| onFavoriteColorsUpdate | [HdsFavoritesUpdateCallback](#hdsfavoritesupdatecallback) | No | @Event | Callback triggered when the list of favorite colors changes. A maximum of 72 colors can be added to the list and displayed. |
| options | [HdsColorPickerOptions](#hdscolorpickeroptions) | No | @Param | Options of the color picker component. |
| isColorPickerShow | boolean | No | @Param | Display status of the color picker. If this parameter is set to **false**, the color picker is hidden. If this parameter is set to **true**, the color picker is displayed. The default value is **false**. **Since:** 26.0.1 |
| onShowStatusChanged | [HdsColorPickerShowStatusChangeEvent](#hdscolorpickershowstatuschangeevent) | No | @Event | Callback used to return the display status change of the color picker component. This callback is triggered when the display status changes. **Since:** 26.0.1 |

#### HdsColorPickerOptions

Defines options of the color picker component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since**: 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| circleRadius | number | No | Yes | Radius of the circular element of the color picker, in vp. Default value: **12vp** **NOTE** The value must be an integer. If the value is less than **10**, the value **10** is used. |
| tabs | [HdsColorPickerTabType](#hdscolorpickertabtype)[] | No | Yes | List of tab types for the color picker. Default value: [HdsColorPickerTabType.GRID, HdsColorPickerTabType.SPECTRUM, HdsColorPickerTabType.SLIDERS] |

#### HdsColorPickerTabType

Defines the tab types for the color picker.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since**: 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| GRID | 0 | Mesh style, which provides a mesh of preset colors for quick selection. |
| SPECTRUM | 1 | Spectrum style, which provides hue and saturation spectrum for quick selection. |
| SLIDERS | 2 | Slider style, which provides hue, saturation, and brightness sliders for adjustment. |

#### HdsColorSelectedCallback

type HdsColorSelectedCallback = (selectedColor: string) => void

Defines the callback function type for color selection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since**: 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| selectedColor | string | Yes | Color value selected by the user. The color value can be in hexadecimal ARGB format, for example, **'FFFF0000'**. |

#### HdsFavoritesUpdateCallback

type HdsFavoritesUpdateCallback = (favoritesList: Array<string>) => void

Defines the callback function type for updating the favorite colors.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since**: 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| favoritesList | Array<string> | Yes | Updated list of favorite colors. The color value can be in hexadecimal ARGB format, for example, **'FFFF0000'**. |

#### HdsColorPickerShowStatusChangeEvent

type HdsColorPickerShowStatusChangeEvent = (isShow: boolean) => void

Defines the callback function type for the color picker display status change.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isShow | boolean | Yes | Indicates whether the color picker is displayed. **true**: yes; **false**: no. |

#### Example

**HdsColorPicker** provides the complete color selection and favorite color management functions.

```
import { HdsColorPicker, HdsColorPickerTabType } from '@kit.UIDesignKit';

@Entry
@ComponentV2
struct ColorPickerExample {
  // Selected color.
  @Local selectedColor: string = '#FF0000';
  // Favorite color list.
  @Local favoriteColors: Array<string> = ['#FF0000', '#00FF00', '#0000FF'];
  // Display status of the color picker.
  @Local isColorPickerShow: boolean = false;

  build() {
    Column({space: 10}) {
      // Display the selected color.
      Text('Selected color: ' + this.selectedColor)
        .fontSize(16)

      // Color preview area.
      Row() {
        Column()
          .width(100)
          .height(100)
          .backgroundColor(this.selectedColor)
          .borderRadius(12)
      }
      .width('100%')
      .justifyContent(FlexAlign.Center)

      // Display the favorite colors.
      Text('Favorite color: ' + this.favoriteColors.join(', '))
        .fontSize(14)

      // HdsColorPicker component.
      HdsColorPicker({
        initialColor: this.selectedColor,
        initialFavoriteColors: this.favoriteColors,
        isColorPickerShow: this.isColorPickerShow,
        options: {
          circleRadius: 12,
          tabs: [HdsColorPickerTabType.GRID, HdsColorPickerTabType.SPECTRUM, HdsColorPickerTabType.SLIDERS]
        },
        onColorSelected: (color: string) => {
          this.selectedColor = color;
          console.info('Select color: ' + color);
        },
        onFavoriteColorsUpdate: (favorites: Array<string>) => {
          this.favoriteColors = favorites;
          console.info('Update favorite color: ' + favorites.join(', '));
        },
        onShowStatusChanged: (isShow: boolean) => {
          this.isColorPickerShow = isShow;
          console.info('Color picker display status: ' + isShow);
        }
      })
        .alignSelf(ItemAlign.Center)

      // Button for controlling the display of the color picker.
      Button(this.isColorPickerShow ? 'Hide color picker': 'Show color picker')
        .onClick(() => {
          this.isColorPickerShow = !this.isColorPickerShow;
        })
    }
    .width('100%')
    .height('100%')
    .padding(20)
  }
}
```

#### Final Effect

Run the code in the preceding example to select a color. The effect is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Mmgi3jlsSCKTYID5tadoFg/en-us_image_0000002800271934.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECE2038E652FFA8C0180406B28C9F42133B68236FDF5B78270578B868D240AFA)
