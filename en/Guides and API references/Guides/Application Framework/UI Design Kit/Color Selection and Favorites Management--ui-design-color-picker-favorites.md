---
title: "Color Selection and Favorites Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-color-picker-favorites
fileName: ui-design-color-picker-favorites
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit"
updated: "2026-12-02 11:49:47"
---
# Color Selection and Favorites Management

#### Use Case

The color selection and favorites management functions are supported since version 26.0.0.

The [HdsColorPicker (color picker component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdscolorpicker) supports complete color selection and favorites management. The **HdsColorPicker** component can be used to provide functions such as color selection, theme configuration, and brush color setting for users. This component provides three color selection modes:

- GRID: provides a grid of preset colors for quick selection.
- SPECTRUM: provides hue and saturation spectrums for fine color adjustment.
- SLIDERS: provides HSB sliders to precisely adjust the color in terms of hue, saturation, and brightness.

In addition, the component supports the color favorites function, allowing you to add frequently used colors to the favorites list for quick selection.

#### Constraints

The [HdsColorPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdscolorpicker#hdscolorpicker) component is supported on phones and tablets. The color picker capability is subject to the [global color picker capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-image-feature-picker) of the Pen Kit.

#### Development Procedure

1. Import required modules.
  ```
  import { HdsColorPicker, HdsColorPickerTabType } from '@kit.UIDesignKit';
  ```
2. Create a page component and define state variables to store the currently selected color and the list of favorite colors. In the **build** method, create the **HdsColorPicker** component, set the initial color and favorite color, and listen for color selection and favorite update events.
  ```
   @Entry
   @ComponentV2
   struct ColorPickerExample {
     // Selected color.
     @Local selectedColor: string = '#FFFF0000';
     // Favorite color list.
     @Local favoriteColors: Array<string> = ['#FFFF0000', '#FF00FF00', '#FF0000FF'];
  
     build() {
       Column() {
         // Display the selected color.
         Text('Selected color: ' this.selectedColor)
           .fontSize(16)
           .margin({ bottom: 10 })
  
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
         .margin({ bottom: 20 })
  
         // Display the favorite colors.
         Text('Favorite color: ' this.favoriteColors.join(', '))
           .fontSize(14)
           .margin({ bottom: 10 })
  
         // HdsColorPicker component.
         HdsColorPicker({
           initialColor: this.selectedColor,
           initialFavoriteColors: this.favoriteColors,
           options: {
             circleRadius: 12,
             tabs: [HdsColorPickerTabType.GRID, HdsColorPickerTabType.SPECTRUM, HdsColorPickerTabType.SLIDERS]
           },
           onColorSelected: (color: string) => {
             this.selectedColor = color;
             console.info('Select color: ' color);
           },
           onFavoriteColorsUpdate: (favorites: Array<string>) => {
             this.favoriteColors = favorites;
             console.info('Update favorite color: ' favorites.join(', '));
           }
         })
           .width('100%')
           .height(500)
       }
       .width('100%')
       .height('100%')
       .padding(20)
     }
   }
  ```
3. (Optional) Use [HdsColorPickerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdscolorpicker#hdscolorpickeroptions) to configure the custom color picker options.
  Example: Display only the **GRID** and **SLIDERS** modes.
  ```
  options: {
    circleRadius: 16,
    tabs: [HdsColorPickerTabType.GRID, HdsColorPickerTabType.SLIDERS]
  }
  ```
