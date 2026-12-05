---
title: "Navigator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-navigator
fileName: ts-container-navigator
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Deprecated Components and APIs"
updated: "2026-12-02 11:57:09"
---
# Navigator

The **Navigator** component provides redirection.

This component is no longer maintained since API version 13. You are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component for page routing.

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Supported

#### APIs

#### Navigator(deprecated)

Navigator(value?: {target: string, type?: NavigationType})

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [NavPathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathinfo10) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| target | string | Yes | Path of the target page to be redirected to. |
| type | [NavigationType](#navigationtypedeprecated) | No | Navigation type. Default value: **NavigationType.Push** |

#### Navigator(deprecated)

Navigator()

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [NavigationAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#attributes) instead. **NavigationAttribute** is an attribute of the **Navigation** component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### NavigationType(deprecated)

Navigation type.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Push | 1 | Navigates to the specified page in the application. **NOTE** This API is supported since API version 7 and deprecated since API version 13. You are advised to use [pushPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpath10) instead. |
| Replace | 2 | Replaces the current page with another one in the application and destroys the current page. **NOTE** This API is supported since API version 7 and deprecated since API version 13. You are advised to use [replacePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepath11) instead. |
| Back | 3 | Returns to the specified page. If the specified page does not exist in the stack, no response is returned. If no page is specified, the previous page is returned to. **NOTE** This API is supported since API version 7 and deprecated since API version 13. You are advised to use [pop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pop10) instead. |

#### Attributes

#### active(deprecated)

active(value: boolean)

Sets whether the **Navigator** component is activated. If the component is activated, the corresponding navigation takes effect.

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the **Navigator** component is activated. The value **true** means that the component is activated, and **false** means the opposite. |

#### params(deprecated)

params(value: object)

Sets the data that needs to be passed to the target page during redirection.

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [param](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#properties-1) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | object | Yes | Data that needs to be passed to the target page during redirection. You can use [router.getParams()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router#routergetparamsdeprecated) to obtain the data on the target page. |

#### target(deprecated)

target(value: string)

Sets the path of the target page to be redirected to. The target page must be added to the **main_pages.json** file.

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | Yes | Path of the target page to be redirected to. |

#### type(deprecated)

type(value: NavigationType)

Sets the navigation type.

This API is supported since API version 7 and deprecated since API version 13. You are advised to use [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NavigationType](#navigationtypedeprecated) | Yes | Navigation type. Default value: **NavigationType.Push** |

#### Example

```
// code.ets
export interface NameObject {
  name: string;
}

export class TextObject {
  text: NameObject;

  constructor(text: NameObject) {
    this.text = text;
  }
}
```

```
import { NameObject, TextObject } from '../../code';

@Entry
@Component
struct NavigatorExample {
  @State active: boolean = false
  @State name: NameObject = { name: 'news' }

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start, justifyContent: FlexAlign.SpaceBetween }) {
      Navigator({ target: 'pages/container/navigator/Detail', type: NavigationType.Push }) {
        Text('Go to ' + this.name.name + ' page')
          .width('100%').textAlign(TextAlign.Center)
      }.params(new TextObject(this.name)) // Pass parameters to the Detail page.

      Navigator() {
        Text('Back to previous page').width('100%').textAlign(TextAlign.Center)
      }.active(this.active)
      .onClick(() => {
        this.active = true
      })
    }.height(150).width(350).padding(35)
  }
}
```

```
import { NameObject } from '../../code';

@Entry
@Component
struct DetailExample {
  // Receive the input parameters of Navigator.ets.
  params: Record<string, NameObject> = this.getUIContext().getRouter().getParams() as Record<string, NameObject>
  @State name: NameObject = this.params.text

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start, justifyContent: FlexAlign.SpaceBetween }) {
      Navigator({ target: 'pages/container/navigator/Back', type: NavigationType.Push }) {
        Text('Go to back page').width('100%').height(20)
      }

      Text('This is ' + this.name.name + ' page')
        .width('100%').textAlign(TextAlign.Center)
    }
    .width('100%').height(200).padding({ left: 35, right: 35, top: 35 })
  }
}
```

```
// Back.ets
@Entry
@Component
struct BackExample {
  build() {
    Column() {
      Navigator({ target: 'pages/container/navigator/Navigator', type: NavigationType.Back }) {
        Text('Return to Navigator Page').width('100%').textAlign(TextAlign.Center)
      }
    }.width('100%').height(200).padding({ left: 35, right: 35, top: 35 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/m5EYrxzeTLqswb6pLn3Sfg/en-us_image_0000002800271562.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=B211FA6CBFE36C273D155AAD3079FA9BE978C0ED88A989FF653CED25EA9BAA66)
