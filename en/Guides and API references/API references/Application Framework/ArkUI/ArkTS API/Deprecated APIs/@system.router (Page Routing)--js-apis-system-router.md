---
title: "@system.router (Page Routing)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-router
fileName: js-apis-system-router
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Deprecated APIs"
updated: "2026-12-02 11:57:21"
---
# @system.router (Page Routing)

The **Router** module provides APIs to access pages through URIs.

- The APIs of this module are no longer maintained since API version 8. You are advised to use [@ohos.router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router) instead.
- The initial APIs of this module are supported since API version 3. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import router from '@system.router';
```

#### router.push

push(options: RouterOptions): void

Navigates to a specified page in the application.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. For details, see **RouterOptions**. |

**Example**

```
// Current page
import router from '@system.router';
class A{
  pushPage() {
    router.push({
      uri: 'pages/routerpage2/routerpage2',
      params: {
        data1: 'message',
        data2: {
          data3: [123, 456, 789]
        }
      }
    });
  }
}
export default new A()
```

```
// routerpage2 page
class B{
  data:Record<string,string> = {'data1': 'default'}
  data2:Record<string,number[]> = {'data3': [1, 2, 3]}
  onInit() {
    console.info('showData1:' + this.data.data1);
    console.info('showData3:' + this.data2.data3);
  }
}
export default new B()
```

The page routing stack supports a maximum of 32 pages.

#### router.replace

replace(options: RouterOptions): void

Replaces the current page with another one in the application and destroys the current page.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. For details, see **RouterOptions**. |

**Example**

```
// Current page
import router from '@system.router';
class C{
  replacePage() {
    router.replace({
      uri: 'pages/detail/detail',
      params: {
        data1: 'message'
      }
    });
  }
}
export default new C()
```

```
// detail page
class Area {
  data:Record<string,string> = {'data1': 'default'}
  onInit() {
    console.info(`showData1: ${JSON.stringify(this.data)}`);
  }
}
export default new Area()
```

#### router.back

back(options?: BackRouterOptions): void

Returns to the previous or a specified page.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [BackRouterOptions](#backrouteroptions) | No | For details, see **BackRouterOptions**. |

**Example**

```
// index page
import router from '@system.router';
class D{
  indexPushPage() {
    router.push({
      uri: 'pages/detail/detail'
    });
  }
}
export default new D()
```

```
// detail page
import router from '@system.router';
class E{
  detailPushPage() {
    router.push({
      uri: 'pages/mall/mall'
    });
  }
}
export default new E()
```

```
// Navigate from the mall page to the detail page through router.back().
import router from '@system.router';
class F{
  mallBackPage() {
    router.back();
  }
}
export default new F()
```

```
// Navigate from the detail page to the index page through router.back().
import router from '@system.router';
class G{
  defaultBack() {
    router.back();
  }
}
export default new G()
```

```
// Return to the detail page through router.back().
import router from '@system.router';
class H{
  backToDetail() {
    router.back({uri:'pages/detail/detail'});
  }
}
export default new H()
```

In the example, the **uri** field indicates the page route, which is specified by the **pages** list in the configuration file.

#### router.getParams7+

getParams(): ParamsInterface

Obtains parameter information about the current page.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [ParamsInterface](#paramsinterface) | For details, see **ParamsInterface**. |

#### router.clear

clear(): void

Clears all historical pages in the stack and retains only the current page at the top of the stack.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
import router from '@system.router';
class I{
  clearPage() {
    router.clear();
  }
}
export default new I()
```

#### router.getLength

getLength(): string

Obtains the number of pages in the current stack.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| string | Number of pages in the stack. The maximum value is **32**. |

**Example**

```
import router from '@system.router';
class J{
  getLength() {
    let size = router.getLength();
    console.info('pages stack size = ' + size);
  }
}
export default new J()
```

#### router.getState

getState(): RouterState

Obtains state information about the current page.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [RouterState](#routerstate) | For details, see **RouterState**. |

**Example**

```
import router from '@system.router';
class K{
  getState() {
    let page = router.getState();
    console.info('current index = ' + page.index);
    console.info('current name = ' + page.name);
    console.info('current path = ' + page.path);
  }
}
export default new K()
```

#### router.enableAlertBeforeBackPage6+

enableAlertBeforeBackPage(options: EnableAlertBeforeBackPageOptions): void

Enables the display of a confirm dialog box before returning to the previous page.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [EnableAlertBeforeBackPageOptions](#enablealertbeforebackpageoptions6) | Yes | For details, see **EnableAlertBeforeBackPageOptions**. |

**Example**

```
import router from '@system.router';
class L{
  enableAlertBeforeBackPage() {
    router.enableAlertBeforeBackPage({
      message: 'Message Info',
      success: ()=> {
        console.info('success');
      },
      cancel: ()=> {
        console.info('cancel');
      }
    });
  }
}
export default new L()
```

#### router.disableAlertBeforeBackPage6+

disableAlertBeforeBackPage(options?: DisableAlertBeforeBackPageOptions): void

Disables the display of a confirm dialog box before returning to the previous page.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [DisableAlertBeforeBackPageOptions](#disablealertbeforebackpageoptions6) | No | For details, see **DisableAlertBeforeBackPageOptions**. |

**Example**

```
import router from '@system.router';
class Z{
  disableAlertBeforeBackPage() {
    router.disableAlertBeforeBackPage({
      success: ()=> {
        console.info('success');
      },
      cancel: ()=> {
        console.info('cancel');
      }
    });
  }
}
export default new Z()
```

#### RouterOptions

Defines the page routing parameters.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | URI of the target page, in either of the following formats: 1. Absolute path, which is provided by the page list in the **config.json** file. Examples: - pages/index/index - pages/detail/detail 2. Specific path. If the URI is a slash (/), the home page is displayed. |
| params | Object | No | Data that needs to be passed to the target page during redirection. The target page can use **router.getParams()** to obtain the passed parameters, for example, **this.keyValue** (**keyValue** is the value of a key in **params**). In the web-like paradigm, these parameters can be directly used on the target page. If the field specified by **key** already exists on the target page, the passed value of the key will be displayed. |

#### BackRouterOptions

Defines the parameters for routing back.

**System capability**: The items in the table below require different system capabilities. For details, see the table.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri7+ | string | No | URI of the page to return to. If the specified page does not exist in the page stack, the application does not respond. If this parameter is not set, the application returns to the previous page. **System capability**: SystemCapability.ArkUI.ArkUI.Full |
| params7+ | object | No | Data that needs to be passed to the target page during redirection. **System capability**: SystemCapability.ArkUI.ArkUI.Lite |

#### RouterState

Defines the routing state.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the current page in the stack. The index starts from 1 from the bottom to the top of the stack. |
| name | string | Yes | Name of the current page, that is, the file name. |
| path | string | Yes | Path of the current page. |

#### EnableAlertBeforeBackPageOptions6+

Defines the **EnableAlertBeforeBackPage** parameter.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | string | Yes | Content displayed in the confirm dialog box. |
| success | (errMsg: string) => void | No | Called when the **OK** button in the confirm dialog box is clicked. **errMsg** indicates the returned information. |
| cancel | (errMsg: string) => void | No | Called when the **Cancel** button in the confirm dialog box is clicked. **errMsg** indicates the returned information. |
| complete | () => void | No | Called when the dialog box is closed. |

#### DisableAlertBeforeBackPageOptions6+

Defines the **DisableAlertBeforeBackPage** parameter.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| success | (errMsg: string) => void | No | Called when the dialog box is closed. **errMsg** indicates the returned information. |
| cancel | (errMsg: string) => void | No | Called when the dialog box fails to be closed. **errMsg** indicates the returned information. |
| complete | () => void | No | Called when the dialog box is closed. |

#### ParamsInterface

| Name | Type | Description |
| --- | --- | --- |
| [key: string] | object | List of routing parameters. |

#### Example

This example shows the redirection feature of the router.[replace](#routerreplace) API in the web-like paradigm.

The following describes the tree structure:

```
pages
├─ index
│  ├─ index.css
│  ├─ index.hml
│  └─ index.js
└─ routerPages
   ├─ routerPage.css
   ├─ routerPage.hml
   └─ routerPage.js
```

```
/* index.css */
.page {
  width: 100%;
  height: 100%;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding-left: 20px;
  padding-right: 20px;
  background-color: #050816;
}

.page-name {
  width: 78%;
  margin-top: 10px;
  font-size: 14px;
  text-align: center;
  color: #f8fafc;
}

.tips {
  width: 82%;
  margin-top: 12px;
  font-size: 12px;
  text-align: center;
  color: #cbd5e1;
}

.status {
  width: 82%;
  margin-top: 8px;
  font-size: 12px;
  text-align: center;
  color: #94a3b8;
}

.action-button {
  width: 190px;
  height: 42px;
  margin-top: 22px;
  border-radius: 21px;
  background-color: #2563eb;
  color: #ffffff;
  font-size: 14px;
  text-align: center;
}
```

```
<!--index.hml-->
<div class="page">
    <text class="page-name">{{ pageName }}</text>
    <text class="tips">{{ tips }}</text>
    <text class="status">{{ statusText }}</text>
    <input class="action-button" type="button" value="Replace to routerPage" onclick="replaceToRouterPage"></input>
</div>
```

```
// index.js
import router from '@system.router';

export default {
    data: {
        pageName: 'Index Page',
        tips: 'Tap the button to replace this page.',
        statusText: 'Current page: index'
    },
    replaceToRouterPage: function() {
        router.replace({
            uri: 'pages/routerPages/routerPage',
            params: {
                data1: 'This page was opened by router.replace().'
            }
        });
    }
}
```

```
/* routerPage.css */
.page {
  width: 100%;
  height: 100%;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding-left: 20px;
  padding-right: 20px;
  background-color: #050816;
}

.page-name {
  width: 78%;
  margin-top: 10px;
  font-size: 14px;
  text-align: center;
  color: #f8fafc;
}

.tips {
  width: 82%;
  margin-top: 12px;
  font-size: 12px;
  text-align: center;
  color: #cbd5e1;
}

.status {
  width: 82%;
  margin-top: 8px;
  font-size: 12px;
  text-align: center;
  color: #94a3b8;
}

.action-button {
  width: 190px;
  height: 42px;
  margin-top: 22px;
  border-radius: 21px;
  background-color: #16a34a;
  color: #ffffff;
  font-size: 14px;
  text-align: center;
}
```

```
<!--routerPage.hml-->
<div class="page">
    <text class="page-name">{{ pageName }}</text>
    <text class="tips">{{ tips }}</text>
    <text class="status">{{ statusText }}</text>
    <input class="action-button" type="button" value="Replace to index" onclick="replaceToIndex"></input>
</div>
```

```
// routerPage.js
import router from '@system.router';

export default {
    data: {
        pageName: 'Router Page',
        tips: 'Tap the button to replace this page and return home.',
        statusText: 'Current page: routerPage',
        data1: 'Waiting for router.replace params.'
    },
    onInit: function() {
        if (this.data1) {
            this.statusText = this.data1;
        }
    },
    replaceToIndex: function() {
        router.replace({
            uri: 'pages/index/index'
        });
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/AboBucDQS-W4a8KoRaK93Q/en-us_image_0000002828550805.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A52999C01497DD4FAA817C7B4C38EE69181B643CBBD8B27A29F29832FA2C134)
