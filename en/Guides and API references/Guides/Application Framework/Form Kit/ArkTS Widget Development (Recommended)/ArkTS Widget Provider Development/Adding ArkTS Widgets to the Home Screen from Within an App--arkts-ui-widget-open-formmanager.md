---
title: "Adding ArkTS Widgets to the Home Screen from Within an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-open-formmanager
fileName: arkts-ui-widget-open-formmanager
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development"
updated: "2026-12-02 11:51:04"
---
# Adding ArkTS Widgets to the Home Screen from Within an App

Since API version 18, Form Kit provides the capability of adding ArkTS widgets to the home screen in an application, allowing users to conveniently view information or quickly access the application.

#### How to Develop

The following demonstrates how to add a widget to the home screen by tapping the **Add to home screen** button within the application. Users can navigate to the Widget Manager page, tap the button, and the widget will be added to the home screen automatically.

1. [Create a widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation).
2. Add a button for opening the Widget Manager page in the application using the [openFormManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formprovideropenformmanager18) method.
  ```
  // entry/src/main/ets/pages/Index.ets
  import { formProvider } from '@kit.FormKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { Want } from '@kit.AbilityKit';
  import { promptAction } from '@kit.ArkUI';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const DOMAIN = 0x0000;
  
  @Entry
  @Component
  struct Index {
    build() {
      Row() {
        Column() {
          // Add a button for opening the Widget Manager page.
          Button($r('app.string.open_form_manager_button'))
            .onClick(() => {
              const want: Want = {
                bundleName: "com.samples.formmanagerdemo",
                abilityName: 'EntryFormAbility',
                parameters: {
                  'ohos.extra.param.key.form_dimension': 2,
                  'ohos.extra.param.key.form_name': 'widget',
                  'ohos.extra.param.key.module_name': 'entry'
                },
              };
              try {
                // Add a button and call the openFormManager method to start the widget management page.
                formProvider.openFormManager(want);
              } catch (error) {
                promptAction.openToast({ message: (error as BusinessError).message });
                hilog.info(DOMAIN, 'testTag', 'catch error ', 'code:', (error as BusinessError).code, 'message:',
                  (error as BusinessError).message);
              }
            })
            .margin({ top: 10, bottom: 10 })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  The resource file is as follows:
  ```
  // entry/src/main/resources/base/element/string.json
  {
    "string": [
      {
        "name": "open_form_manager_button",
        "value": "Add the widget to the home screen"
      }
    ]
  }
  ```
3. Users can navigate to the Widget Manager page, tap **Add to home screen** or **Add to Assistant·TODAY**, and the widget will be added to the home screen or Assistant·TODAY. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/j33FuNwTQP-au_oXnZ6l3Q/en-us_image_0000002800269632.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DFFC6AE5AC901BEBA261ABBD43C26929F60853B129A9DEF37C855ABE714A512)
