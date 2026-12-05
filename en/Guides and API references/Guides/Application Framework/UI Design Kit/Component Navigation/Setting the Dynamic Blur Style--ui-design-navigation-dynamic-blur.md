---
title: "Setting the Dynamic Blur Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-navigation-dynamic-blur
fileName: ui-design-navigation-dynamic-blur
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Component Navigation"
updated: "2026-12-02 11:49:51"
---
# Setting the Dynamic Blur Style

#### Use Case

The navigation component supports the [common blur style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#scrolleffecttype) (applicable to non-immersive list scenarios) for the title bar since version 5.1.0(18).

The navigation component supports the [transition blur style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#scrolleffecttype) (applicable to immersive text-and-image scenarios) and [gradient blur style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#scrolleffecttype) (applicable to enhanced immersive page scenarios) since version 6.0.0(20).

If you need to use a navigation component whose title bar style dynamically changes with the scrolling of the content area, set [style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#hdsnavigationtitlebaroptions) attribute in the **titleBar** attribute to customize the title bar style that changes linearly with the scrolling distance. Generally, the navigation component needs to be used together with the scrollable container component. You are advised to use the **bindToScrollable** or **bindToNestedScrollable** attribute to bind the navigation component to the scrollable container component.

The following shows the default style of each blur type:

#### Common Blur Style

Using this style, the background of the title bar can also be uniformly blurred with consistent intensity and sharp boundaries, emphasizing the hierarchical division between controls and content. As content slides into or out of the title bar area, the blurred background and divider line will gradually fade in or out. This style is applicable to non-immersive scenarios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/jdSUKOF3RlinXIIuT6qEQA/en-us_image_0000002800109750.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF5BF74E4A723ECAC0D7AF0933B035B2BEFEE7861BFE51CE35DEA592713AFDC)

#### Transition Blur Style

Using this style, the background of the title bar can also be uniformly blurred with consistent intensity and sharp boundaries, emphasizing the hierarchical division between controls and content. As content scrolls, the title bar undergoes color and state changes, which linearly animate synchronously with the scrolling motion. This style is applicable only to immersive pages where the title bar style changes with the scrolling of the content area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/ZAaw9fQMTq2rFCMHNTAtKg/en-us_image_0000002828549643.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA97C3AA5DFE8884E01F645B23E5D2ADE7B3ED65371E7E90B0F6F8C54C0E82B5)

#### Gradient Blur Style

This blur effect gradually intensifies or lessens across the screen, featuring soft, seamless edges to create a more immersive page experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/EcmF6VkORQOGCxmyRxknYw/en-us_image_0000002828669571.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=96AD3F6864CC36B04AD05A45CDCBBD8896451F2805A9E500382F462EF18911EA)

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, refer to the "Modules to Import" section of the HdsNavigation reference document.
  import { HdsNavigation, HdsNavigationTitleMode, ScrollEffectType, HdsNavigationAttribute } from '@kit.UIDesignKit';
  import { LengthMetrics } from '@kit.ArkUI';
  ```
2. When creating a level-1 navigation component, you can set the **scrollEffectType** attribute of **titleBar** to configure the common blur, transition blur, or gradient blur effect. In addition, you can set the **originalStyle** and **scrollEffectStyle** attributes of **titleBar** to dynamically adjust the color before and after scrolling.
  ```
  @Entry
  @Component
  struct Index {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
  
    build() {
      HdsNavigation() { // Create the **HdsNavigation** component.
        List({ space: 12, initialIndex: 0, scroller: this.scroller }) {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Column() {
                Row({ space: 8 }) {
                  Button() {
                    SymbolGlyph($r('sys.symbol.wifi'))
                      .fontColor([$r('sys.color.icon_on_primary')])
                      .fontSize(24)
                  }
                  .width(35)
                  .height(35)
  
                  Text('list_' + item)
                    .width('100%')
                    .height(72)
                    .fontSize(16)
                    .fontWeight(500)
                }
  
                Divider().margin({ left: 40 })
              }
            }
            .height(56)
          }, (item: number) => item.toString())
        }
        .margin({ left: 16, right: 16 })
        .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
        .cachedCount(3, true) // Set the number of preloaded ListItem/ListItemGroup components in the list. The list does not disappear when it is displayed below the title bar.
        .scrollBar(BarState.Off)
        .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true })
      }
      .titleBar({
        enableComponentSafeArea: true, // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
        style: {
          // Set the title bar style of the navigation component. The default style is recommended.
          // Set the dynamic blur style for the title bar, including whether to enable dynamic blur during content scrolling, dynamic blur type, and the scrolling distance for the dynamic blur to take effect.
          scrollEffectOpts: {
            enableScrollEffect: true,
            scrollEffectType: ScrollEffectType.COMMON_BLUR,
            blurEffectiveStartOffset: LengthMetrics.vp(0),
            blurEffectiveEndOffset: LengthMetrics.vp(20)
          },
          // Set the initial style of the content area before scrolling. If this style is not set, each blur type has a default style.
          originalStyle: {
            backgroundStyle: {
              // Set the background style of the title bar.
              backgroundColor: $r('sys.color.ohos_id_color_background')
            },
            contentStyle: {
              // Set the style of the content area of the title bar, including the title area, menu area, and back button area.
              titleStyle: {
                mainTitleColor: $r('sys.color.font_primary'),
                subTitleColor: $r('sys.color.font_secondary')
              },
              menuStyle: {
                backgroundColor: $r('sys.color.comp_background_tertiary'),
                iconColor: $r('sys.color.icon_primary')
              },
              backIconStyle: {
                backgroundColor: $r('sys.color.comp_background_tertiary'),
                iconColor: $r('sys.color.icon_primary')
              }
            }
          },
          // Set the style of the content area when the scroll position exceeds blurEffectiveEndOffset. If this style is not set, each blur type has a default style.
          scrollEffectStyle: {
            backgroundStyle: {
              backgroundColor: $r('sys.color.ohos_id_color_background_transparent')
            },
            contentStyle: {
              titleStyle: {
                mainTitleColor: $r('sys.color.font_primary'),
                subTitleColor: $r('sys.color.font_secondary')
              },
              menuStyle: {
                backgroundColor: $r('sys.color.comp_background_tertiary'),
                iconColor: $r('sys.color.icon_primary')
              },
              backIconStyle: {
                backgroundColor: $r('sys.color.comp_background_tertiary'),
                iconColor: $r('sys.color.icon_primary')
              }
            }
          }
        },
        content: {
          // Set the title bar content.
          title: { mainTitle: 'MainTitle' },
        }
      })
      .hideBackButton(true)
      .bindToScrollable([this.scroller]) // Bind the navigation component to the scrollable container component.
      .titleMode(HdsNavigationTitleMode.MINI)
    }
  }
  ```
