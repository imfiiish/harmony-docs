---
title: "Card Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-introduction-0000001225444856
fileName: card-introduction-0000001225444856
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Card Introduction

#### **1. File Structure**

With the quick app technology, you can develop ability cards and their data processing and display logic. A card can be standalone or a part of a quick app. A card ability can contain multiple cards, each of which has only one page. A card is defined by the widget fields in the **manifest.json** file. The following table describes these fields. To completely define the page of a card, namely, associate the **path** field of a card with its counterpart on the page. For details, visit [Quick App > API > Router](https://developer.huawei.com/consumer/en/doc/development/quickApp-References/quickapp-manifest#h1-1578399066500).

#### **1.1 Description of Widget Fields**

| Attribute | Type | Mandatory (M)/Optional (O) | Description |
| --- | --- | --- | --- |
| name | String | M | Card name. |
| id | String | M | Unique identifier of a card in the quick app package. It consists of up to 255 letters or digits. |
| path | String | M | Path to the page of a card, which is the same as the value of the **path** field in **router.page**. One card has only one page. |
| component | String | M | Name of the page of a card. |
| targetManufactorys | Array | M | Vendors to which a card applies. This field is required when each vendor has their own UI style requirements and an app developer may provide different cards for different vendors. This helps prevent unnecessary reviews and rejections. Example: ["xx", "yy"], where *xx* and *yy* indicate the English names of the vendors' brands in lowercase. |
| desc | String | O | Detailed description of a card, including its functions and input parameters. |
| params | Array | O | Information about the input parameters required for card running. With the information, operations personnel or automated testing tools can run the card or verify its functions. The following table entitled "Description of params" provides the details. |
| minPlatformVersion | Integer | O | Minimum platform version number. If this parameter is left empty, the RPK version number will be adopted as the minimum version number. |

#### **1.2 Description of params**

| Attribute | Type | Mandatory (M)/Optional (O) | Description |
| --- | --- | --- | --- |
| name | String | M | Parameter name. |
| mandatory | Boolean | O | Indicates whether a parameter is mandatory or not. The default value is **Yes**. |
| valueSample | String | M | Sample value, which is used by operations personnel to guide testing and verification and used by automated testing tools. |
| desc | String | M | Parameter description. |

Example

```
"widgets":[
{
"name":"Show logistics information",
"serviceCatalog": "SF Express",
"path":"/widget1",
"component":"Widget1",
"targetManufactorys":["xx", "yy"],
"params": [{"name":"keyName1","mandatory":true,"valueSample”: "BMW X5", "desc":"Parameter description"},
{“name”:”keyName2”,“mandatory”:true,“valueSample”:“Shenzhen”,“desc”:”Parameter description"}]
}，
{
"name": "Real-time order display",
"serviceCatalog": "SF Express",
"path":"/widget2",
"component":"Widget2",
"targetManufactorys":["xx", "yy"],
"uses-permission":["ACCESS_FINE_LOCATION"]
}
]
```

In addition to attributes of its own, a widget, as part of the quick app, shares some common information with the quick app as follows.

#### **1.3 Common Information**

| Attribute | Type | Default Value | Mandatory (M)/Optional (O) | Description |
| --- | --- | --- | --- | --- |
| package | String | - | M | Unique name of an app package. The **com.company.module** format is recommended, for example, **com.deviceunion.demo**. |
| name | String | - | M | Name of an app, which is displayed on the desktop as part of the app icon or in a pop-up window. |
| icon | String | - | M | Icon of an app, with a size of 192 mm x 192 mm. |
| versionName | String | - | O | App version name. |
| versionCode | Integer | - | M | App version number. |

#### **2. Capability Description**

A card is a segment of an executable page script embedded in other apps. The card must be independently runnable and renderable. Capabilities owned by a card are a subset of capabilities provided by quick app pages and are controlled by means of a negative list.

General principles for card development:

1. Do not use the common capability components as defined in **app.ux** or reference a local image resource file. This ensures that the .jsbundle file generated after card compilation is independently rendered.

2. The main program of a quick app must not be routed to a card page. However, the main program obtains input parameters from a card page in the same way as it does from a common page, namely, it obtains the parameter value through **this.paramName**, where **paramName** indicates the name of the input parameter.

3. Card-related permission is granted through pre-authorization (such as notifying users when a card is added). In this case, when an API is called (such as obtaining location information) during card running, the permission will be granted by default and no pop-up window will be displayed to request authorization.

4. In extreme situations, for example, when the card being used is provided by quick app version 1, which has been upgraded to version 2 before a user could redirect to a specific page from the card, ensure that the quick app is compatible with the redirection path of at least one earlier version.

5. Do not use a global object for card data storage because the global object can be accessed by other cards. This poses security threats.

6. To allow a user to redirect from a card to a quick app or an APK, use **router.push**, rather than **schema:internal://** or filter mode.

#### **2.1 Framework Constraints**

For details, please refer to [Here](https://developer.huawei.com/consumer/cn/service/hms/catalog/fastapp.html?page=fastapp_fastapp_devguide_file_organization).

**(1) Restrictions on Common Objects**

For details, please refer to [Here](https://developer.huawei.com/consumer/cn/service/hms/catalog/fastapp.html?page=fastapp_fastapp_api_reference_app).

| Attribute | Type | Remarks |
| --- | --- | --- |
| $app | Object | As a global object of a quick app, this attribute is unavailable in the card scenario. |
| $page | Object | As the common function provided by a quick app page, this attribute is unavailable in the card scenario. |

**(2) Restrictions on the Page Lifecycle**

For details, please refer to [Here](https://developer.huawei.com/consumer/cn/service/hms/catalog/fastapp.html?page=fastapp_fastapp_sample_code_frame).

| Attribute | Type | Remarks |
| --- | --- | --- |
| onBackPress | Function | Cards are embedded in super apps and are inapplicable to listening to back events. |
| onMenuPress | Function | Cards are embedded in super apps and are inapplicable to listening to menu tap events. |

**(3) Restrictions on the App Lifecycle**

For details, please refer to [Here](https://developer.huawei.com/consumer/cn/service/hms/catalog/fastapp.html?page=fastapp_fastapp_sample_code_frame).

| Attribute | Type | Remarks |
| --- | --- | --- |
| onCreate | Function | Cards are embedded in super apps and are inapplicable to onDestroy events of a quick app. |
| onDestroy | Function | Cards are embedded in super apps and are inapplicable to onDestroy events of a quick app. |

**(4) Restrictions on the Message Channel**

For details, please refer to

| Attribute | Type | Remarks |
| --- | --- | --- |
| onmessage | Function | BroadcastChannel applies to inter-page communication rather than cards. |
| postMessage | Function | BroadcastChannel applies to inter-page communication rather than cards. |
| close | Function | BroadcastChannel applies to inter-page communication rather than cards. |

#### **2.2 Restrictions on UI Components**

For details, please refer to

**(1) Restrictions on Common Events**

| Name | Type | Remarks |
| --- | --- | --- |
| appear | Event | Not supported currently due to framework restrictions. |
| disappear | Event | Not supported currently due to framework restrictions. |
| swipe | Event | Not supported currently due to framework restrictions. |

**(2) Restrictions on Common Styles**

| Name | Type | Remarks |
| --- | --- | --- |
| background-image | <uri> | Not supported currently due to framework restrictions. |
| background-size | contain\|cover\|auto\|<length>\|<percentage> | Not supported currently due to framework restrictions. |
| background-repeat | repeat\|repeat-x\|repeat-y\|no-repeat | Not supported currently due to framework restrictions. |
| background-position | — | Not supported currently due to framework restrictions. |
| position | none \| fixed | Not supported currently due to framework restrictions. |

**(3) Restrictions on UI Components**

| Name | Type | Remarks |
| --- | --- | --- |
| list | Component | A card should not be list-scrollable. To display multiple items, traverse and add item nodes through the FOR loop. |
| list-item | Component | Same as above. |
| refresh | Component | An independent button, rather than the refresh button, should be provided for updating a single card. |
| tabs | Component | It applies to the main program that can run in full screen mode. |
| tab-content | Component | It applies to the main program that can run in full screen mode. |
| tab-bar | Component | It applies to the main program that can run in full screen mode. |
| a | Component | N/A |
| richtext | Component | Rich text content is rendered by using WebView. A card has a limited display area and limited access to the memory. Therefore, rich text rendering with WebView is inapplicable. |
| web | Component | To use the web component for a card, set **minPlatformVersion** in the manifest file of the card to **1010** or a larger value. |
| text | Component | Currently, cards do not support letter-spacing styles provided by the text component. To use the component, upgrade a quick app engine to version 1030. |

#### **2.3 Restrictions on APIs**

For details, please refer to

| Name | Type | Remarks |
| --- | --- | --- |
| system.app | API | Quick app information, inapplicable to cards. |
| system.router:back | API | Inapplicable to cards. |
| system.router:replace | API | Inapplicable to cards. |
| system.router:clear | API | Inapplicable to cards. |
| system.router:getLength | API | Inapplicable to cards. |
| system.router:getState | API | Inapplicable to cards. |
| service.share | API | Not supported by cards currently. |
| system.notification | API | Inapplicable to the sending of status notifications. |
| system.request | API | Not supported by cards currently. |
| system.file | API | Applicable to the main program rather than cards. |
| system.webview | API | Used to start WebView from the main program. |
| system.sensor | API | Inapplicable to cards. |
| system.shortcut | API | The creation and query of desktop icons are inapplicable to cards. |
| system.device:getId | API | Inapplicable to cards. |
| system.device:device.getDeviceId | API | Inapplicable to cards. |
| system.device:device:getUserId | API | Inapplicable to cards. |
| system.record | API | Implemented in the main program because recording is a sensitive function. |
| system.media | API | Implemented in the main program and therefore inapplicable to cards. |
| service.wxpay | API | Generally, successful payment requires a secondary confirmation on the amount to be paid and is completed in the main program. Therefore, this is inapplicable to cards. |
| service.alipay | API | Generally, successful payment requires a secondary confirmation on the amount to be paid and is completed in the main program. Therefore, this is inapplicable to cards. |
| system.sms | API | Implemented in the main program and therefore inapplicable to cards. |
| service.share | API | Implemented in the main program and therefore inapplicable to cards. |
| system.wifi | API | Implemented in the main program and therefore inapplicable to cards. |
| system.contact | API | Implemented in the main program and therefore inapplicable to cards. |
| system.package:hasInstalled | API | Restricted use for cards. You can only query whether Android apps are installed but cannot query whether quick apps are installed. |
| system.storage | API | Implementation varies among different vendors. Some vendors have their card storage shared with quick apps in Quick App Center, namely, values written into the system through this API in the quick apps can be read and written in the corresponding cards. Other vendors have their card storage embedded in the host app, which is separate from quick apps. |
