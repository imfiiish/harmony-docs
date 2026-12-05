---
title: "Configuring the List Card Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-set-listitem-style
fileName: ui-design-set-listitem-style
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > List Style"
updated: "2026-12-02 11:49:57"
---
# Configuring the List Card Style

#### Use Case

The function of configuring the list card style is available since version 6.0.0(20).

Your app can leverage the [HdsListItemCard (list item card)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitemcard) component to implement the system list style across multiple devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/UWArJMGcSSyZ0f3cFhNMKg/en-us_image_0000002828549659.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=75C649C0EA62483A11927C6DDBACDD768B53EE10C57249A7705CB495CE03E6B8)

#### Development Procedure

1. Import required modules.
  ```
  import { HdsListItemCard, PrefixImage, SuffixSwitch} from '@kit.UIDesignKit';
  import { promptAction } from '@kit.ArkUI';
  ```
2. Create the **HdsListItemCard** component and configure the layout as displaying an image on the left, text in the middle, and the switch on the right.
  ```
  @Entry
  @Component
  struct Index {
    private scroller: ListScroller = new ListScroller();
  
    build() {
      Column() {
        List({ space: 10, scroller: this.scroller }) {
          ListItem() {
            HdsListItemCard({
              // Image in area A
              prefixItem: new PrefixImage({
                image: $r('app.media.background'),
                onClick: () => {
                  promptAction.openToast({ message: 'left image' });
                }
              }),
              // Text in area B
              textItem: {
                primaryText: {
                  text: 'Primary Text'
                },
                secondaryText: {
                  text: 'Secondary Text'
                },
                description: {
                  text: 'Description Text'
                }
              },
              // Switch in area C
              suffixItem: new SuffixSwitch({
                isCheck: false,
                onChange: (num: boolean) => {
                  if (num) {
                    promptAction.openToast({ message: 'switch is true' });
                  } else {
                    promptAction.openToast({ message: 'switch is false' });
                  }
                }
              }),
              onClick: () => {
                promptAction.openToast({ message: 'hdslistitem' });
              }
            })
          }
        }
        .width('100%')
        .height('100%')
        .margin(10)
      }.backgroundColor(0x1a0a59f7).height('100%')
    }
  }
  ```
