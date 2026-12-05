---
title: "Setting the Message Reminder"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-navigation-message-reminder
fileName: ui-design-navigation-message-reminder
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Component Navigation"
updated: "2026-12-02 11:49:57"
---
# Setting the Message Reminder

#### Use Case

The navigation component supports the message reminder capability in the menu bar since version 5.1.0 (18).

To add a message reminder to the upper right corner of a menu item, set the [badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#hdsnavigationbadgeiconoptions) attribute in menu item settings of the title bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/6TI-HlZuTmSMLTDsBAbCKg/en-us_image_0000002800269688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=84DD8D251787EEB5FA3018566B29BB80A150BA3D0DE9BA8A8DDA08944BCA1147)

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, refer to the "Modules to Import" section of the HdsNavigation reference document.
  import { HdsNavigation, HdsNavigationAttribute, HdsNavigationTitleMode } from '@kit.UIDesignKit';
  ```
2. Create a level-1 navigation component, and set the **badge** attribute under **menu** in **titleBar** to define the message reminder style.
  ```
  @Entry
  @Component
  struct Index {
    build() {
      HdsNavigation() { // Create the **HdsNavigation** component.
      }
      .titleBar({
        content: {
          // Set the title bar content.
          menu: {
            // Set the menu area content of the title bar.
            value: [{
              content: {
                // Set the first menu item.
                label: 'menu1',
                icon: $r('sys.symbol.AI_search'),
                isEnabled: true
              },
              badge: {
                // Set the reminder badge for the first menu item.
                count: 1
              }
            }, {
              content: {
                // Configure the second menu item as a common text icon.
                label: 'menu2',
                icon: $r('sys.symbol.wifi'),
                isEnabled: true,
                componentId: 'menu_1',
                action: () => {
                }
              },
              badge: {
                // Set the reminder badge for the second menu item.
                value: 'Message'
              }
            }]
          },
          title: { mainTitle: 'MainTitle' },
        }
      })
      .titleMode(HdsNavigationTitleMode.MINI)
      .hideBackButton(true)
    }
  }
  ```
