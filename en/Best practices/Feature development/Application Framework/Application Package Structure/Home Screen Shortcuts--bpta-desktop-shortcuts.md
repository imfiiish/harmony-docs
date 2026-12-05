---
title: "Home Screen Shortcuts"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-desktop-shortcuts
fileName: bpta-desktop-shortcuts
lang: en
section: "Best practices > Feature development > Application Framework > Application Package Structure"
updated: "2026-11-23 13:48:45"
---
# Home Screen Shortcuts

#### Overview

With apps getting more feature-packed, it becomes tougher for users to find and use specific features. To make things smoother, you can create home screen shortcuts for popular features in your app, allowing for quick app launch and direct access to these features. Typical feature shortcuts include "Quick Photo" in camera apps, "Create Note" in note apps, and "Frequent places" in map apps. All of these shortcuts enable users to quickly access specific feature pages, greatly improving operation efficiency and making users more reliant on the app. You can also create shortcuts to meet personalized workflow and preference needs.

#### Use Cases

This section uses navigation as an example. When using a map app for navigation, users usually search for a destination and then start navigation. To make this process more efficient and user-friendly, you can add navigation shortcuts for regular destinations like work or home within the map app. Once these shortcuts are set up, users can touch and hold the app icon to display the shortcut list and quickly start navigation.

After shortcuts are created, users can use any of the following methods to start navigation:

- Touch Go home in the shortcut list to quickly open the map app and select a route from their current location to home.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/1Ax_xr8WTBqTBZbiirBbnA/en-us_image_0000002795564596.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE1F75E1E13BABB0317A0DE340FD9354FFCA0336C0123B365D3708F2AC8921E4)
- Touch and hold Go home in the shortcut list, drag it to the home screen, and touch the icon displayed on the home screen to select a route from their current location to home.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/B9KkamMiR168QZGl7je3_g/en-us_image_0000002795404652.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C527A30354BFC623B6BB0E96C716A29845B74624823E83372B0D1950158A1C1)

This topic uses a single [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) as an example to describe how to implement a shortcut. The procedure is the same when there are multiple [HAPs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package). The major action is to create **shortcuts_config.json** in the **entry** folder and configure **module.json5**.

#### How to Implement

#### Key Technologies

Use [shortcuts](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts) to configure an app shortcut. Its configuration value is an array holding four subtags: **shortcutId**, **label**, **icon**, and **wants**.

- shortcutId: ID of the shortcut. The value is a string with a maximum of 63 bytes.
- label: label of the shortcut, that is, the text description displayed by the shortcut. The value is a string with a maximum of 255 bytes. It can be descriptive content or a resource index.
- icon: icon of the shortcut. The value is the index of the icon resource file.
- wants: wants to which the shortcut points. The following parameters can be configured in wants.
  | Name | Description |
  | --- | --- |
  | bundleName | Target bundle name of the shortcut. |
  | moduleName | Target module name of the shortcut. |
  | abilityName | Target ability name of the shortcut. |
  | parameters | Custom data when the shortcut is started. The data must be strings. A key can contain a maximum of 1024 characters. |

Configure the [metadata](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#metadata) field in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file to specify the shortcut configuration file of the app.

A shortcut configured in this manner is essentially a link that provides swift access to an app or a specific feature. Unlike [widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/formkit-overview), a shortcut can only be used to redirect users to a specific UIAbility and cannot be used to directly jump to a non-entry page.

#### Implementation Process

To add navigation shortcuts for regular destinations within the map app, perform the following steps:

1. Create a page and configure route information for the page. Specifically, create a shortcut page, decorate the page component with @Entry, and add the route information of the shortcut page to the main_pages.json file in resources/base/profile.
  ```
  {
    "src": [
      "pages/Index",
      "pages/GoHouse",
      "pages/GoCompany"
    ]
  }
  ```
2. Create the shortcuts_config.json file in the /resources/base/profile/ directory and define the shortcut configuration in the file. In the file, shortcutId represents an ID of the shortcut, label represents the text description externally displayed by the shortcut, icon represents the icon of the shortcut, and wants is a set of target wants defined in the shortcut. In wants, parameters is used to specify the custom data when the shortcut is started.
  ```
  {
    "shortcuts": [
      {
        "shortcutId": "id_company",
        "label": "$string:Go_to_the_Company",
        "icon": "$media:company",
        "wants": [
          {
            "bundleName": "com.example.desktopshortcuts",
            "moduleName": "entry",
            "abilityName": "EntryAbility",
            "parameters": {
              "shortCutKey": "CompanyPage"
            }
          }
        ]
      },
      {
        "shortcutId": "id_house",
        "label": "$string:Go_to_House",
        "icon": "$media:house",
        "wants": [
          {
            "bundleName": "com.example.desktopshortcuts",
            "moduleName": "entry",
            "abilityName": "EntryAbility",
            "parameters": {
              "shortCutKey": "HousePage"
            }
          }
        ]
      }
    ]
  }
  ```
3. In metadata under abilities in the module.json5 file, set resource to $profile:shortcuts_config to specify the shortcut configuration file of the app, that is, to use the shortcut configuration in the shortcuts_config.json file.
  ```
  {
    "module": {
      // ...
      "abilities": [
        {
          "name": "EntryAbility",
          "srcEntry": "./ets/entryability/EntryAbility.ets",
          // ...
          "skills": [
            {
              "entities": [
                "entity.system.home"
              ],
              "actions": [
                "ohos.want.action.home"
              ]
            }
          ],
          "metadata": [
            {
              "name": "ohos.ability.shortcuts",
              "resource": "$profile:shortcuts_config"
            }
          ]
        }
      ],
      // ...
    }
  }
  ```
4. Define the method for page redirection. In step 2, parameters is used to specify the custom data when the shortcut is started, for example, "shortCutKey": "HousePage". By accessing shortCutKey from parameters in want, you can determine the shortcut activated for corresponding page redirection. For example, if the user initiates navigation through the shortcut "Go home", the value of shortCutKey obtained is HousePage.
  ```
  export function goToSpecifyPage(context: UIContext, want?: Want) {
    let shortCutKey = want?.parameters?.shortCutKey;
  
    if (shortCutKey && shortCutKey === 'CompanyPage') {
      context.getRouter().pushUrl({
        url: 'pages/GoCompany'
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Failed to push url. Code is ${err.code}, message is ${err.message}`);
      });
    }
    if (shortCutKey && shortCutKey === 'HousePage') {
      context.getRouter().pushUrl({
        url: 'pages/GoHouse'
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Failed to push url. Code is ${err.code}, message is ${err.message}`);
      });
    }
  }
  ```
5. Define the newWantChange() method in the Index.ets file, then call the goToSpecifyPage() method (from Step 4) within newWantChange() and pass want as a parameter. The want object must be stored in AppStorage in the onNewWant() method of EntryAbility.ets, and subsequently retrieved in the newWantChange() method.
  ```
  newWantChange(): void {
    if (this.isNewWant && AppStorage.has('want')) {
      let want: Want | undefined = AppStorage.get('want');
      if (want?.parameters?.shortCutKey) {
        this.isNewWant = false;
        goToSpecifyPage(this.getUIContext(), want);
      }
    }
  }
  ```

#### Sample Code

- Configuring the Application Shortcut Mode in the module.json5 File
