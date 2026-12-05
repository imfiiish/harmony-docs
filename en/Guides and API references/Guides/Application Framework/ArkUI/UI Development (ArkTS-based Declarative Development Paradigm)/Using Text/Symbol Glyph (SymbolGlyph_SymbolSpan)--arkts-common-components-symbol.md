---
title: "Symbol Glyph (SymbolGlyph/SymbolSpan)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-symbol
fileName: arkts-common-components-symbol
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:50:59"
---
# Symbol Glyph (SymbolGlyph/SymbolSpan)

SymbolGlyph is an icon symbol component that facilitates the use of exquisite icons, such as rendering multicolor icons and using animated icons. SymbolSpan, as a child component of the Text component, allows icon symbols to be interspersed within text. For details about how to use them, see the API documentation for [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph) and [SymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan).

#### Creating a Symbol Glyph

You create a symbol glyph by referencing a resource through $r. Currently, only the preset symbol resources are supported.

For details about related resources, see [System Icons](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-icons-0000001929854962).

```
SymbolGlyph($r('sys.symbol.ohos_folder_badge_plus'))
  .fontSize(96)
  .renderingStrategy(SymbolRenderingStrategy.SINGLE)
  .fontColor([Color.Black, Color.Green, Color.White])
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/gEUHeflHT5SzKO1-_NenKw/en-us_image_0000002828668975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BB55D342720275C3B453A3B2B1CA1D5328C9B579C4DBBDC5982988FE00D3A9D)

#### Adding to Text

To embed a symbol glyph within a text string, use [SymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan) as a child of the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. You can nest multiple **SymbolSpan** components to display a series of symbol glyphs.

- Create a **SymbolSpan** component.
  A **SymbolSpan** component is only visible when embedded within a **Text** component. Using a **SymbolSpan** independently displays no content.
  ```
  Text() {
    SymbolSpan($r('sys.symbol.ohos_trash'))
      .fontWeight(FontWeight.Normal)
      .fontSize(96)
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/B9lO_iEzSH63MALDFrdAKA/en-us_image_0000002800269092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB3B0EBEC7B67C957001FD23D3D3BDC5C3076E4EA58E6FCCD73067565A88EBCD)
- Set the size of the **SymbolSpan** component through [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontsize).
  ```
  Row() {
    Column() {
      Text('48')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(48)
          .renderingStrategy(SymbolRenderingStrategy.SINGLE)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  
    Column() {
      Text('72')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(72)
          .renderingStrategy(SymbolRenderingStrategy.SINGLE)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  
    Column() {
      Text('96')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .renderingStrategy(SymbolRenderingStrategy.SINGLE)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/cisAPiv5SX61gEjoj7V7_w/en-us_image_0000002800109154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=26FBF2DE263F966FCF4DC8C2109142A69BA7BB7820B51DDCBF2A5DBB645D9902)
- Set the weight of the **SymbolSpan** component through [fontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontweight).
  ```
  Row() {
    Column() {
      Text('Light')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_trash'))
          .fontWeight(FontWeight.Lighter)
          .fontSize(96)
      }
    }
  
    Column() {
      Text('Normal')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_trash'))
          .fontWeight(FontWeight.Normal)
          .fontSize(96)
      }
    }
  
    Column() {
      Text('Bold')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_trash'))
          .fontWeight(FontWeight.Bold)
          .fontSize(96)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/nQdSwRZ5SCCGfy9zGCAsmA/en-us_image_0000002828549049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1133FFDEDBA1659E414512723934A58F7EF7EB96F320132235DFF232905BA1E0)
- Set the color of the **SymbolSpan** component through [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontcolor).
  ```
  Row() {
    Column() {
      Text('Black')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .fontColor([Color.Black])
      }
    }
  
    Column() {
      Text('Green')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .fontColor([Color.Green])
      }
    }
  
    Column() {
      Text('Pink')
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .fontColor([Color.Pink])
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/JIlzfj3mRNqQUmRynjMflg/en-us_image_0000002828668977.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=31CA46AC558D43F475F4D33BB08DE960D118B703AE6C69DDA80C8981BA284250)
- Set the rendering strategy of the **SymbolSpan** component through [renderingStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#renderingstrategy).
  ```
  Row() {
    Column() {
      // Replace $r('app.string.single_color') with the actual resource file. In this example, the value in the resource file is "Single-color mode."
      Text($r('app.string.single_color'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .renderingStrategy(SymbolRenderingStrategy.SINGLE)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  
    Column() {
      // Replace $r('app.string.multi_color') with the actual resource file. In this example, the value in the resource file is "Multi-color mode."
      Text($r('app.string.multi_color'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .renderingStrategy(SymbolRenderingStrategy.MULTIPLE_COLOR)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  
    Column() {
      // Replace $r('app.string.hierarchical') with the actual resource file. In this example, the value in the resource file is "Layered mode."
      Text($r('app.string.hierarchical'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_folder_badge_plus'))
          .fontSize(96)
          .renderingStrategy(SymbolRenderingStrategy.MULTIPLE_OPACITY)
          .fontColor([Color.Black, Color.Green, Color.White])
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/inQIJ5P4R8m4BI28fQuHAg/en-us_image_0000002800269094.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=709414E457D64212EE0F1ABB0BD8B33E95E6B282D4120558BD8693F7899F84F6)
- Set the effect strategy of the **SymbolSpan** component through [effectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#effectstrategy).
  ```
  Row() {
    Column() {
      // Replace $r('app.string.no_action') with the actual resource file. In this example, the value in the resource file is "No effect."
      Text($r('app.string.no_action'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_wifi'))
          .fontSize(96)
          .effectStrategy(SymbolEffectStrategy.NONE)
      }
    }
  
    Column() {
      // Replace $r('app.string.overall_scaling_animation_effect') with the actual resource file. In this example, the value in the resource file is "Overall scale effect."
      Text($r('app.string.overall_scaling_animation_effect'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_wifi'))
          .fontSize(96)
          .effectStrategy(SymbolEffectStrategy.SCALE)
      }
    }
  
    Column() {
      // Replace $r('app.string.hierarchical_animation') with the actual resource file. In this example, the value in the resource file is "Hierarchical effect."
      Text($r('app.string.hierarchical_animation'));
      Text() {
        SymbolSpan($r('sys.symbol.ohos_wifi'))
          .fontSize(96)
          .effectStrategy(SymbolEffectStrategy.HIERARCHICAL)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Fi3_OmA0TZm0k0Og8HOE1g/en-us_image_0000002800109156.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=457821DB9C81CEAE1FBBE4086321E33328EB37AF21E04A00E9FEC663DEDF3880)
- **SymbolSpan** does not support universal events.

#### Customizing Symbol Glyph Animations

In addition to using the **effectStrategy** attribute, which triggers an animation once it is activated, you can control the animation playback and choose from a variety of effect strategies using the following two methods.

For details about how **effectStrategy** works with **symbolEffect**, see [SymbolGlyph.symbolEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#symboleffect12-1).

- By setting the **symbolEffect** attribute, you can configure both the effect strategy and the playback state of SymbolGlyph.
  ```
  @State isActive: boolean = true;
  ```
  ```
  Column() {
    // Replace $r('app.string.variable_color_animation') with the actual resource file. In this example, the value in the resource file is "Variable color effect."
    Text($r('app.string.variable_color_animation'));
    SymbolGlyph($r('sys.symbol.ohos_wifi'))
      .fontSize(96)
      .symbolEffect(new HierarchicalSymbolEffect(EffectFillStyle.ITERATIVE), this.isActive)
    // Replace $r('app.string.off') with the actual resource file. In this example, the value in the resource file is "Off."
    // Replace $r('app.string.on') with the actual resource file. In this example, the value in the resource file is "Play."
    Button(this.isActive ? $r('app.string.off') : $r('app.string.on')).onClick(() => {
      this.isActive = !this.isActive;
    })
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/ZAagJ3ZeQ46WjlA1BWuhbw/en-us_image_0000002828549051.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6415E1723C8AA039A56B1B7F3755CA9E53C1C355E2B5769A7301DD717884ECB5)
- By setting the **symbolEffect** attribute, you can specify both the animation effect strategy and the playback trigger condition of SymbolGlyph.
  ```
  @State triggerValueReplace: number = 0;
  ```
  ```
  Column() {
    // Replace $r('app.string.bounce_animation') with the actual resource file. In this example, the value in the resource file is "Bounce effect."
    Text($r('app.string.bounce_animation'));
    SymbolGlyph($r('sys.symbol.ellipsis_message_1'))
      .fontSize(96)
      .fontColor([Color.Gray])
      .symbolEffect(new BounceSymbolEffect(EffectScope.WHOLE, EffectDirection.UP),
                    this.triggerValueReplace)
    Button('trigger').onClick(() => {
      this.triggerValueReplace = this.triggerValueReplace + 1;
    })
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/VCf6QaIlT3aWkiB351VOew/en-us_image_0000002828668979.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C30A78BE935CD5FA593591290EE559BD0CB868A9517612E7357D2200B619FCAE)
- Starting from API version 20, you can set the **symbolEffect** attribute to [ReplaceSymbolEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#replacesymboleffect12) and set [ReplaceEffectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#replaceeffecttype20) to ReplaceEffectType.SLASH_OVERLAY to specify the disabled animation effect and its playback trigger condition for **SymbolGlyph**.
  ```
  @State triggerValueReplace: number = 0;
  replaceFlag: boolean = true;
  @State renderMode: number = 1;
  ```
  ```
  Column() {
    // Replace $r('app.string.disable_animation') with the actual resource file. In this example, the value in the resource file is "Slash overlay."
    Text($r('app.string.disable_animation'));
    SymbolGlyph(this.replaceFlag ? $r('sys.symbol.eye_slash') : $r('sys.symbol.eye'))
      .fontSize(96)
      .renderingStrategy(this.renderMode)
      .symbolEffect(new ReplaceSymbolEffect(EffectScope.LAYER, ReplaceEffectType.SLASH_OVERLAY),
                    this.triggerValueReplace)
    Button('trigger').onClick(() => {
      this.replaceFlag = !this.replaceFlag;
      this.triggerValueReplace = this.triggerValueReplace + 1;
    })
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/KKlkKYwUTNe-SuTcwHAIDA/en-us_image_0000002800269096.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D26847B3E1DE39FA34C44FB9F2AD908964ADA9643F42C380A21BAC8061482312)
- Starting from API version 20, you can set the **symbolEffect** attribute to [ReplaceSymbolEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#replacesymboleffect12) and set [ReplaceEffectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#replaceeffecttype20) to ReplaceEffectType.CROSS_FADE to specify the quick replacement animation effect and its playback trigger condition for SymbolGlyph.
  ```
  @State triggerValueReplace: number = 0;
  replaceFlag: boolean = true;
  ```
  ```
  Column() {
    // Replace $r('app.string.quick_replacement_animation') with the actual resource file. In this example, the value in the resource file is "Cross-fade transition."
    Text($r('app.string.quick_replacement_animation'));
    SymbolGlyph(this.replaceFlag ? $r('sys.symbol.checkmark_circle') : $r('sys.symbol.repeat_1'))
      .fontSize(96)
      .symbolEffect(new ReplaceSymbolEffect(EffectScope.WHOLE, ReplaceEffectType.CROSS_FADE),
                    this.triggerValueReplace)
    Button('trigger').onClick(() => {
      this.replaceFlag = !this.replaceFlag;
      this.triggerValueReplace = this.triggerValueReplace + 1;
    })
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/ujOkIZHESsKIu4qhOC4AzQ/en-us_image_0000002800109158.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=918B22CA1663CACD0AD5EE25971286B8F077B54D81804A02AD648D4802AD1DFC)

#### Setting Shadow and Gradient Color Effects

- Starting from API version 20, the [symbolShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#symbolshadow20) API enables you to set a shadow effect for the **SymbolGlyph** component.
  ```
  @State isActive: boolean = true;
  
  options: ShadowOptions = {
    radius: 10.0,
    color: Color.Blue,
    offsetX: 10,
    offsetY: 10,
  };
  ```
  ```
  Column() {
    // Replace $r('app.string.shadow_ability') with the actual resource file. In this example, the value in the resource file is "Shadow effect."
    Text($r('app.string.shadow_ability'));
    SymbolGlyph($r('sys.symbol.ohos_wifi'))
      .fontSize(96)
      .symbolEffect(new HierarchicalSymbolEffect(EffectFillStyle.ITERATIVE), !this.isActive)
      .symbolShadow(this.options)
    // Replace $r('app.string.off') with the actual resource file. In this example, the value in the resource file is "Off."
    // Replace $r('app.string.on') with the actual resource file. In this example, the value in the resource file is "Play."
    Button(!this.isActive ? $r('app.string.off') : $r('app.string.on')).onClick(() => {
      this.isActive = !this.isActive;
    })
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/HxqJl1rxT1OjMG2ZB4KNEQ/en-us_image_0000002828549053.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D673332FFAC1338562A6FB3610B138A2B797B4DC029A993677A9CEA6EE96463)
- Starting from API version 20, the [shaderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#shaderstyle20) API enables you to set a gradient color effect for the **SymbolGlyph** component.
  ```
  radialGradientOptions: RadialGradientOptions = {
    center: ['50%', '50%'],
    radius: '20%',
    colors: [[Color.Red, 0.0], [Color.Blue, 0.3], [Color.Green, 0.5]],
    repeating: true,
  };
  ```
  ```
  Column() {
    // Replace $r('app.string.radial_gradient') with the actual resource file. In this example, the value in the resource file is "Radial gradient."
    Text($r('app.string.radial_gradient'))
      .fontSize(18)
      .fontColor(0xCCCCCC)
      .textAlign(TextAlign.Center)
    SymbolGlyph($r('sys.symbol.ohos_folder_badge_plus'))
      .fontSize(96)
      .shaderStyle([new RadialGradientStyle(this.radialGradientOptions)])
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/0qyPTOdvQre_IYMr_t9XFA/en-us_image_0000002828668981.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2C6521F876F6C46A12DEF6FC8936AC991B8E2FE81C300BBEC3E7EBFB769B289)

#### Adding Events

You can add universal events, such as [onClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick) and [onTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#ontouch), to the **SymbolGlyph** component to handle user interactions.

```
@State wifiColor: ResourceColor = Color.Black;
```

```
SymbolGlyph($r('sys.symbol.ohos_wifi'))
  .fontSize(96)
  .fontColor([this.wifiColor])
  .onClick(() => {
    this.wifiColor = Color.Gray;
  })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/UsxMoucRQz2soJ8P6newvg/en-us_image_0000002800269098.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=585209F0BED98EA0BCAFFCAD4A245A0DC7A94E1E25373264F4AC9347CDF6F0AD)

#### Example

This example shows how to implement a playlist with the use of **symbolEffect**, **fontSize**, and **fontColor**.

```
// resourceGetString is a utility function for retrieving string resources from the application's resource directory.
import resourceGetString from '../../common/resource';

@Entry
@Component
struct SymbolMusicDemo {
  @State triggerValueReplace: number = 0;
  @State symbolSources: Resource[] =
    [$r('sys.symbol.repeat'), $r('sys.symbol.repeat_1'), $r('sys.symbol.arrow_left_arrow_right')];
  @State symbolSourcesIndex: number = 0;
  @State symbolText: string[] = [
    // Replace $r('app.string.play_in_order') with the actual resource file. In this example, the value in the resource file is "Play in order."
    resourceGetString.resourceToString($r('app.string.play_in_order')),
    // Replace $r('app.string.play_in_single_repeat') with the actual resource file. In this example, the value in the resource file is "Loop song."
    resourceGetString.resourceToString($r('app.string.play_in_single_repeat')),
    // Replace $r('app.string.shuffle_play') with the actual resource file. In this example, the value in the resource file is "Shuffle."
    resourceGetString.resourceToString($r('app.string.shuffle_play')),
  ];
  @State symbolTextIndex: number = 0;
  @State fontColorValue: ResourceColor = Color.Grey;
  @State fontColorValue1: ResourceColor = '#E8E8E8';

  build() {
    Column({ space: 10 }) {
      Row() {
        Text() {
          // Replace $r('app.string.current_playlist') with the actual resource file. In this example, the value in the resource file is "Playlist."
          Span(resourceGetString.resourceToString($r('app.string.current_playlist')))
            .fontSize(20)
            .fontWeight(FontWeight.Bolder)
          Span('(101)')
        }
      }

      Row() {
        Row({ space: 5 }) {
          SymbolGlyph(this.symbolSources[this.symbolSourcesIndex])
            .symbolEffect(new ReplaceSymbolEffect(EffectScope.WHOLE), this.triggerValueReplace)
            .fontSize(20)
            .fontColor([this.fontColorValue])
          Text(this.symbolText[this.symbolTextIndex])
            .fontColor(this.fontColorValue)
        }
        .onClick(() => {
          this.symbolTextIndex++;
          this.symbolSourcesIndex++;
          this.triggerValueReplace++;
          if (this.symbolSourcesIndex > (this.symbolSources.length - 1)) {
            this.symbolSourcesIndex = 0;
            this.triggerValueReplace = 0;
          }
          if (this.symbolTextIndex > (this.symbolText.length - 1)) {
            this.symbolTextIndex = 0;
          }
        })
        .width('75%')

        Row({ space: 5 }) {
          Text() {
            SymbolSpan($r('sys.symbol.arrow_down_circle_badge_vip_circle_filled'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }

          Text() {
            SymbolSpan($r('sys.symbol.heart_badge_plus'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }

          Text() {
            SymbolSpan($r('sys.symbol.ohos_trash'))
              .fontColor([this.fontColorValue])
              .fontSize(20)
          }
        }
        .width('25%')
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.song') with the actual resource file. In this example, the value in the resource file is "Song 1."
          Text($r('app.string.song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.song_again') with the actual resource file. In this example, the value in the resource file is "Song 2."
          Text($r('app.string.song_again'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.again_song') with the actual resource file. In this example, the value in the resource file is "Song 3."
          Text($r('app.string.again_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.song_repeat') with the actual resource file. In this example, the value in the resource file is "Song 4."
          Text($r('app.string.song_repeat'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.repeat_song') with the actual resource file. In this example, the value in the resource file is "Song 5."
          Text($r('app.string.repeat_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.song_play') with the actual resource file. In this example, the value in the resource file is "Song 6."
          Text($r('app.string.song_play'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().color(this.fontColorValue1).width('98%')
      Row() {
        Row() {
          // Replace $r('app.string.play_song') with the actual resource file. In this example, the value in the resource file is "Song 7."
          Text($r('app.string.play_song'))
        }.width('82%')

        Row({ space: 5 }) {
          SymbolGlyph($r('sys.symbol.play_arrow_triangle_2_circlepath'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
          SymbolGlyph($r('sys.symbol.trash'))
            .fontColor([this.fontColorValue])
            .fontSize(20)
        }
      }

      Divider().width(5).color(this.fontColorValue1).width('98%')
      Column() {
        // Replace $r('app.string.off') with the actual resource file. In this example, the value in the resource file is "Close."
        Text($r('app.string.off'))
      }
      .alignItems(HorizontalAlign.Center)
      .width('98%')
    }
    .alignItems(HorizontalAlign.Start)
    .width('100%')
    .height(400)
    .padding({
      left: 10,
      top: 10
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Zo8l0QGMQw-Te17FqvrZdg/en-us_image_0000002800109160.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2214FDB8E321192B6FF1A532D939A160FC5F0E4678DC882EB40CE5C21F82C9D)
