---
title: "NavRouter"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navrouter
fileName: ts-basic-components-navrouter
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Deprecated Components and APIs"
updated: "2026-12-02 11:56:52"
---
# NavRouter

The **NavRouter** component provides default processing logic for responding to clicks, eliminating the need for manual logic definition.

This component is deprecated since API version 13. You are advised to use [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) in conjunction with the **navDestination** attribute for page routing.

This component is supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

This component must contain two child components, the second of which must be [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination).

1. If there is only one child component, the navigation to the NavDestination component does not work.
2. If there is only the NavDestination child component, the navigation does not work.
3. If there are more than two child components, the excess child components are not displayed.
4. If the second child component is not NavDestination, the navigation does not work.

#### APIs

#### NavRouter(deprecated)

NavRouter()

This API is supported since API version 9 and deprecated since API version 13. You are advised to use [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) and [navDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navdestination10) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### NavRouter(deprecated)

NavRouter(value: RouteInfo)

Provides route information so that clicking the **NavRouter** component redirects the user to the specified navigation destination page.

This API is supported since API version 10 and deprecated since API version 13. You are advised to use [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) and [navDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navdestination10) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [RouteInfo](#routeinfodeprecated) | Yes | Route information. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### mode(deprecated)

mode(mode: NavRouteMode)

Sets the route mode used for redirecting the user from the **NavRouter** component to the specified navigation destination page.

This API is supported since API version 10 and deprecated since API version 13. You are advised to use [LaunchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#launchmode12) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [NavRouteMode](#navroutemodedeprecated) | Yes | Route mode used for redirection. Default value: **NavRouteMode.PUSH_WITH_RECREATE** |

#### RouteInfo(deprecated)

Route information.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Name of the navigation destination page to be redirected to. **NOTE** This API is supported since API version 10 and deprecated since API version 13. You are advised to use [name](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#properties-1) instead. |
| param | unknown | No | Yes | Parameter transferred during redirection. **NOTE** This API is supported since API version 10 and deprecated since API version 13. You are advised to use [param](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#properties-1) instead. |

#### NavRouteMode(deprecated)

Defines the routing policy.

This API is supported since API version 10 and deprecated since API version 13. You are advised to use [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) and [navDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navdestination10) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| PUSH_WITH_RECREATE | The new navigation destination page replaces the current one. The current page is destroyed, but the information about this page is retained in the navigation stack. |
| PUSH | The new navigation destination page overwrites the current one. The current page is not destroyed, and the information about this page is retained in the navigation stack. |
| REPLACE | The new navigation destination page replaces the current one. The current page is destroyed, and the information about this page is removed from the navigation stack. |

#### Events

#### onStateChange(deprecated)

onStateChange(callback: (isActivated: boolean) => void)

Called when the component activation status changes. **onStateChange(true)** is called when the **NavRouter** component is activated and its **NavDestination** child component is loaded. **onStateChange(false)** is called when the **NavDestination** child component is not displayed.

This API is supported since API version 9 and deprecated since API version 13. You are advised to use [onShown](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onshown10) and [onHidden](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onhidden10) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isActivated | boolean | Yes | Component activation status. The value **true** means that component is activated, and **false** means the opposite. |

#### Example

```
// xxx.ets
@Entry
@Component
struct NavRouterExample {
  @State isActiveWLAN: boolean = false
  @State isActiveBluetooth: boolean = false

  build() {
    Navigation() {
      NavRouter() {
        Row() {
          Row()
            .width(30)
            .height(30)
            .borderRadius(30)
            .margin({ left: 3, right: 10 })
            .backgroundColor(Color.Pink)
          Text(`WLAN`)
            .fontSize(22)
            .fontWeight(500)
            .textAlign(TextAlign.Center)
        }
        .width('90%')
        .height(60)

        NavDestination() {
          Flex({ direction: FlexDirection.Row }) {
            Text('No WLAN available.').fontSize(30).padding({ left: 15 })
          }
        }.title("WLAN")
      }
      .margin({ top: 10, bottom: 10 })
      .backgroundColor(this.isActiveWLAN ? '#ccc' : '#fff')
      .borderRadius(20)
      .mode(NavRouteMode.PUSH_WITH_RECREATE)
      .onStateChange((isActivated: boolean) => {
        this.isActiveWLAN = isActivated
      })

      NavRouter() {
        Row() {
          Row()
            .width(30)
            .height(30)
            .borderRadius(30)
            .margin({ left: 3, right: 10 })
            .backgroundColor(Color.Pink)
          Text(`Bluetooth`)
            .fontSize(22)
            .fontWeight(500)
            .textAlign(TextAlign.Center)
        }
        .width('90%')
        .height(60)

        NavDestination() {
          Flex({ direction: FlexDirection.Row }) {
            Text('No Bluetooth device available.').fontSize(30).padding({ left: 15 })
          }
        }.title("Bluetooth")
      }
      .margin({ top: 10, bottom: 10 })
      .backgroundColor(this.isActiveBluetooth ? '#ccc' : '#fff')
      .borderRadius(20)
      .mode(NavRouteMode.REPLACE)
      .onStateChange((isActivated: boolean) => {
        this.isActiveBluetooth = isActivated
      })
    }
    .height('100%')
    .width('100%')
    .title('Settings')
    .backgroundColor("#F2F3F5")
    .titleMode(NavigationTitleMode.Free)
    .mode(NavigationMode.Auto)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/P4M1yi5oQVCT6edKWVFKiw/en-us_image_0000002828671451.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=263862386EBF59A3C9327C124F091CAAC147538FE72ADF5F37E376B5284D6BF9)
