---
title: "@ohos.router (Page Routing) (Not Recommended)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router
fileName: js-apis-router
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:46"
---
# @ohos.router (Page Routing) (Not Recommended)

This module provides page routing capabilities, including supporting page navigation and replacement via URLs or named routes, returning to the previous page or a specified page, managing the page stack, obtaining page states and navigation parameters, and setting page return confirm dialog boxes. It is applicable to scenarios where page navigation and flow are required within an application.

For routing management, it is recommended that you use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component instead as your application routing framework.

- The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- Page routing APIs can be invoked only after page rendering is complete. Do not call these APIs in **onInit** and **onReady** when the page is still in the rendering phase.
- The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- When using [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl-1) or [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute-1) with a callback to return the result, be aware that the stack information obtained through the callback using APIs such as [getStackSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getstacksize23) represents an intermediate state during the navigation operation. This intermediate state might differ from the final stack information available after the stack operation is complete.

#### Modules to Import

```
import { router } from '@kit.ArkUI';
```

#### router.pushUrl(deprecated)

pushUrl(options: RouterOptions): Promise<void>

Navigates to a specified page in the application.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100002 | Uri error. The URI of the page to redirect is incorrect or does not exist. |
| 100003 | Page stack error. Too many pages are pushed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushUrl({
  url: 'pages/routerpage2',
  params: new RouterParams('message', [123, 456, 789])
})
  .then(() => {
    console.info(`pushUrl finish`);
  })
  .catch((err: ESObject) => {
    console.error(`pushUrl failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  });
```

#### router.pushUrl(deprecated)

pushUrl(options: RouterOptions, callback: AsyncCallback<void>): void

Navigates to a specified page in the application.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl-1) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100002 | Uri error. The URI of the page to redirect is incorrect or does not exist. |
| 100003 | Page stack error. Too many pages are pushed. |

**Example**

```
class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushUrl({
  url: 'pages/routerpage2',
  params: new RouterParams('message', [123, 456, 789])
}, (err) => {
  if (err) {
    console.error(`pushUrl failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('pushUrl success');
});
```

#### router.pushUrl(deprecated)

pushUrl(options: RouterOptions, mode: RouterMode): Promise<void>

Navigates to a specified page in the application.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl-2) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100002 | Uri error. The URI of the page to redirect is incorrect or does not exist. |
| 100003 | Page stack error. Too many pages are pushed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushUrl({
  url: 'pages/routerpage2',
  params: new RouterParams('message', [123, 456, 789])
}, router.RouterMode.Standard)
  .then(() => {
    console.info(`pushUrl finish`);
  })
  .catch((err: ESObject) => {
    console.error(`pushUrl failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.pushUrl(deprecated)

pushUrl(options: RouterOptions, mode: RouterMode, callback: AsyncCallback<void>): void

Navigates to a specified page in the application.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl-3) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |
| callback | AsyncCallback<void> | Yes | Callback used to return the page routing result. When the page redirection is successful, the value of **error** is **undefined**. When the page redirection fails, the value of **error** is the error object returned by the system. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100002 | Uri error. The URI of the page to redirect is incorrect or does not exist. |
| 100003 | Page stack error. Too many pages are pushed. |

**Example**

```
class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushUrl({
  url: 'pages/routerpage2',
  params: new RouterParams('message', [123, 456, 789])
}, router.RouterMode.Standard, (err) => {
  if (err) {
    console.error(`pushUrl failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('pushUrl success');
})
```

#### router.replaceUrl(deprecated)

replaceUrl(options: RouterOptions): Promise<void>

Replaces the current page with another one in the application and destroys the current page. This API cannot be used to configure page transition effects. To configure page transition effects, use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

- This API is supported since API version 9 and deprecated since API version 18 except for lite wearables. You are advised to use [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Description of the new page. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 200002 | Uri error. The URI of the page to be used for replacement is incorrect or does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceUrl({
  url: 'pages/detail',
  params: new RouterParams('message')
})
  .then(() => {
    console.error(`replaceUrl finish`);
  })
  .catch((err: ESObject) => {
    console.error(`replaceUrl failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.replaceUrl(deprecated)

replaceUrl(options: RouterOptions, callback: AsyncCallback<void>): void

Replaces the current page with another one in the application and destroys the current page.

- This API is supported since API version 9 and deprecated since API version 18 except for lite wearables. You are advised to use [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl-1) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Description of the new page. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 200002 | Uri error. The URI of the page to be used for replacement is incorrect or does not exist. |

**Example**

```
class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceUrl({
  url: 'pages/detail',
  params: new RouterParams('message')
}, (err) => {
  if (err) {
    console.error(`replaceUrl failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('replaceUrl success');
})
```

#### router.replaceUrl(deprecated)

replaceUrl(options: RouterOptions, mode: RouterMode): Promise<void>

Replaces the current page with another one in the application and destroys the current page.

- This API is supported since API version 9 and deprecated since API version 18 except for lite wearables. You are advised to use [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl-2) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Description of the new page. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Failed to get the delegate. This error code is thrown only in the standard system. |
| 200002 | Uri error. The URI of the page to be used for replacement is incorrect or does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class RouterParams {
  data1:string;

  constructor(str:string) {
    this.data1 = str;
  }
}

router.replaceUrl({
  url: 'pages/detail',
  params: new RouterParams('message')
}, router.RouterMode.Standard)
  .then(() => {
    console.error(`replaceUrl finish`);
  })
  .catch((err: ESObject) => {
    console.error(`replaceUrl failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.replaceUrl(deprecated)

replaceUrl(options: RouterOptions, mode: RouterMode, callback: AsyncCallback<void>): void

Replaces the current page with another one in the application and destroys the current page.

- This API is supported since API version 9 and deprecated since API version 18 except for lite wearables. You are advised to use [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl-3) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Description of the new page. |
| mode | [RouterMode](#routermode9) | Yes | Mode for page replacement. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the page replacement is successful, **error** is **undefined**. If the page replacement fails, **error** is the error object returned by the system. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 200002 | Uri error. The URI of the page to be used for replacement is incorrect or does not exist. |

**Example**

```
class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceUrl({
  url: 'pages/detail',
  params: new RouterParams('message')
}, router.RouterMode.Standard, (err) => {
  if (err) {
    console.error(`replaceUrl failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('replaceUrl success');
});
```

#### router.pushNamedRoute(deprecated)

pushNamedRoute(options: NamedRouterOptions): Promise<void>

Navigates to a page using the named route.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Page routing parameters. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100003 | Page stack error. Too many pages are pushed. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushNamedRoute({
  name: 'myPage',
  params: new RouterParams('message', [123, 456, 789])
})
  .then(() => {
    console.info(`pushNamedRoute finish`);
  })
  .catch((err: ESObject) => {
    console.error(`pushNamedRoute failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

For details, see [Named Route](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-routing#named-route).

#### router.pushNamedRoute(deprecated)

pushNamedRoute(options: NamedRouterOptions, callback: AsyncCallback<void>): void

Navigates to a page using the named route.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute-1) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Page routing parameters. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100003 | Page stack error. Too many pages are pushed. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushNamedRoute({
  name: 'myPage',
  params: new RouterParams('message', [123, 456, 789])
}, (err) => {
  if (err) {
    console.error(`pushNamedRoute failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('pushNamedRoute success');
})
```

#### router.pushNamedRoute(deprecated)

pushNamedRoute(options: NamedRouterOptions, mode: RouterMode): Promise<void>

Navigates to a page using the named route.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute-2) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Page routing parameters. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100003 | Page stack error. Too many pages are pushed. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushNamedRoute({
  name: 'myPage',
  params: new RouterParams('message', [123, 456, 789])
}, router.RouterMode.Standard)
  .then(() => {
    console.info(`pushNamedRoute finish`);
  })
  .catch((err: ESObject) => {
    console.error(`pushNamedRoute failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.pushNamedRoute(deprecated)

pushNamedRoute(options: NamedRouterOptions, mode: RouterMode, callback: AsyncCallback<void>): void

Navigates to a page using the named route.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute-3) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Page routing parameters. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |
| 100003 | Page stack error. Too many pages are pushed. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.pushNamedRoute({
  name: 'myPage',
  params: new RouterParams('message', [123, 456, 789])
}, router.RouterMode.Standard, (err) => {
  if (err) {
    console.error(`pushNamedRoute failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('pushNamedRoute success');
})
```

#### router.replaceNamedRoute(deprecated)

replaceNamedRoute(options: NamedRouterOptions): Promise<void>

Replaces the current page with the specified named route page and destroys the current page. Page transition animation is not supported. If you need to set the animation, you are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Description of the new page. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceNamedRoute({
  name: 'myPage',
  params: new RouterParams('message')
})
  .then(() => {
    console.error(`replaceNamedRoute finish`);
  })
  .catch((err: ESObject) => {
    console.error(`replaceNamedRoute failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.replaceNamedRoute(deprecated)

replaceNamedRoute(options: NamedRouterOptions, callback: AsyncCallback<void>): void

Replaces the current page with the specified named route page and destroys the current page. Page transition animation is not supported. If you need to set the animation, you are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute-1) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Description of the new page. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceNamedRoute({
  name: 'myPage',
  params: new RouterParams('message')
}, (err) => {
  if (err) {
    console.error(`replaceNamedRoute failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('replaceNamedRoute success');
})
```

#### router.replaceNamedRoute(deprecated)

replaceNamedRoute(options: NamedRouterOptions, mode: RouterMode): Promise<void>

Replaces the current page with the specified named route page and destroys the current page. Page transition animation is not supported. If you need to set the animation, you are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute-2) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Description of the new page. |
| mode | [RouterMode](#routermode9) | Yes | Routing mode. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Failed to get the delegate. This error code is thrown only in the standard system. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceNamedRoute({
  name: 'myPage',
  params: new RouterParams('message')
}, router.RouterMode.Standard)
  .then(() => {
    console.error(`replaceNamedRoute finish`);
  })
  .catch((err: ESObject) => {
    console.error(`replaceNamedRoute failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
  })
```

#### router.replaceNamedRoute(deprecated)

replaceNamedRoute(options: NamedRouterOptions, mode: RouterMode, callback: AsyncCallback<void>): void

Replaces the current page with the specified named route page and destroys the current page. Page transition animation is not supported. If you need to set the animation, you are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute-3) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [NamedRouterOptions](#namedrouteroptions10) | Yes | Description of the new page. |
| mode | [RouterMode](#routermode9) | Yes | Mode for page replacement. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the page replacement is successful, **error** is **undefined**. If the page replacement fails, **error** is the error object returned by the system. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Router Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-router), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

The following error codes returned by this API are all of the string type.

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The UI execution context is not found. This error code is thrown only in the standard system. |
| 100004 | Named route error. The named route does not exist. |

**Example**

```
class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replaceNamedRoute({
  name: 'myPage',
  params: new RouterParams('message')
}, router.RouterMode.Standard, (err) => {
  if (err) {
    console.error(`replaceNamedRoute failed, code is ${err.code}, message is ${err.message}`);
    return;
  }
  console.info('replaceNamedRoute success');
});
```

#### router.back(deprecated)

back(options?: RouterOptions ): void

Returns to the previous page or a specified page, and removes all pages between the current page and the specified page. If [showAlertBeforeBackPage](#routershowalertbeforebackpagedeprecated) has been called to enable the return confirm dialog box, a confirm dialog box will be displayed before the return operation is executed. The return is performed only after the user confirms; if the user cancels, the return is not performed.

- This API is supported since API version 8 and deprecated since API version 18. You are advised to use [back](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#back) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | No | Description of the target page, where **url** indicates the route address of the target page to return to. If the page with the specified URL does not exist in the page stack, the current back request will not be responded to. If **url** is not set, the previous page is returned, the page will not be rebuilt, and the page in the page stack will not be reclaimed, but will be reclaimed after being popped out of the stack. **back** indicates the back API, and setting **url** to the special value **"/"** does not take effect. If the page is navigated to using a named route, the **url** passed in must be the name of the named route. |

**Example**

```
this.getUIContext().getRouter().back({ url: 'pages/detail' });
```

#### router.back(deprecated)

back(index: number, params?: Object): void;

Returns to a specified page, and removes all pages between the current page and the specified page. If [showAlertBeforeBackPage](#routershowalertbeforebackpagedeprecated) has been called to enable the return confirm dialog box, a confirm dialog box will be displayed before the return operation is executed. The return is performed only after the user confirms; if the user cancels, the return is not performed.

- This API is supported since API version 12 and deprecated since API version 18. You are advised to use [back](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#back12) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the target page to return to. The value range is [1, Page stack size], and the maximum page stack size is 32. The index starts from 1 from the bottom to the top of the stack. No response is returned if the index does not exist or exceeds the valid range of the page stack. |
| params | Object | No | Parameters carried when returning to the page. **NOTE** The **params** parameter can only pass serializable parameters. It cannot pass methods or objects returned by system APIs (for example, the **PixelMap** object defined and returned by media APIs). You are advised to extract the basic-type attributes that need to be passed from the objects returned by system APIs, and construct an object-type object for passing. |

**Example**

```
this.getUIContext().getRouter().back(1);
```

```
this.getUIContext().getRouter().back(1, { info: 'From Home' }); // Returning with parameters.
```

#### router.clear(deprecated)

clear(): void

Clears all historical pages in the stack and retains only the current page at the top of the stack.

- This API is supported since API version 8 and deprecated since API version 18. You are advised to use [clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#clear) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
this.getUIContext().getRouter().clear();
```

#### router.getLength(deprecated)

getLength(): string

Obtains the number of pages in the current stack.

- This API is supported since API version 8 and deprecated since API version 18. You are advised to use [getLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getlengthdeprecated) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| string | Number of pages in the stack. The maximum value is **32**. |

**Example**

```
let size = this.getUIContext().getRouter().getLength();
console.info('pages stack size = ' + size);
```

#### router.getState(deprecated)

getState(): RouterState

Obtains state information about the page at the top of the navigation stack.

- This API is supported since API version 8 and deprecated since API version 18. You are advised to use [getState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getstate) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [RouterState](#routerstate) | State of the page at the top of the stack, including the page index, name, path, and parameters. |

**Example**

```
let page = this.getUIContext().getRouter().getState();
console.info('current index = ' + page.index);
console.info('current name = ' + page.name);
console.info('current path = ' + page.path);
```

#### router.getStateByIndex(deprecated)

getStateByIndex(index: number): RouterState | undefined

Obtains the status information about a page by its index.

- This API is supported since API version 12 and deprecated since API version 18. You are advised to use [getStateByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getstatebyindex12) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the page to obtain. The value range is [1, Page stack size], and the maximum page stack size is 32. The index starts from 1 from the bottom to the top of the stack. If the index does not exist, **undefined** is returned. |

**Return value**

| Type | Description |
| --- | --- |
| [RouterState](#routerstate) \| undefined | State of the page at the corresponding index, including the page index, name, path, and parameters. **undefined** is returned if the index does not exist. |

**Example**

```
let options: router.RouterState | undefined = router.getStateByIndex(1);
if (options != undefined) {
  console.info('index = ' + options.index);
  console.info('name = ' + options.name);
  console.info('path = ' + options.path);
  console.info(`params = ${JSON.stringify(options.params)}`);
}
```

#### router.getStateByUrl(deprecated)

getStateByUrl(url: string): Array<RouterState>

Obtains the status information about a page by its URL.

- This API is supported since API version 12 and deprecated since API version 18. You are advised to use [getStateByUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getstatebyurl12) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| url | string | Yes | URL of the page whose information is to be obtained. The URL is an absolute page path provided in the **pages** list of the configuration file, for example, **pages/index/index**. |

**Return value**

| Type | Description |
| --- | --- |
| Array<[RouterState](#routerstate)> | Array of page state information matching the specified URL. Each element contains the page index, name, path, and parameters. |

**Example**

```
let options: Array<router.RouterState> = router.getStateByUrl('pages/index');
for (let i: number = 0; i < options.length; i++) {
  console.info('index = ' + options[i].index);
  console.info('name = ' + options[i].name);
  console.info('path = ' + options[i].path);
  console.info('params = ' + options[i].params);
}
```

#### RouterState

Describes the page routing state.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| index | number | No | No | Index of the current page in the stack. The index starts from 1 from the bottom to the top of the stack. **Atomic service API**: This API can be used in atomic services since API version 11. |
| name | string | No | No | Name of the current page, that is, the file name. **Atomic service API**: This API can be used in atomic services since API version 11. |
| path | string | No | No | Path of the current page. **Atomic service API**: This API can be used in atomic services since API version 11. |
| params12+ | Object | No | No | Parameters carried by the current page. **NOTE** The **params** parameter can only pass serializable parameters. It cannot pass methods or objects returned by the APIs (for example, the **PixelMap** object defined and returned by media APIs). You are advised to extract the basic-type attributes that need to be passed from the objects returned by the APIs, and construct an object-type object for passing. **Atomic service API:** Since API version 12, this API is supported in atomic services. **Model restriction:** This API can be used only in the stage model. |

#### router.showAlertBeforeBackPage(deprecated)

showAlertBeforeBackPage(options: EnableAlertOptions): void

Enables the display of a confirm dialog box before returning to the previous page. After this API is called, a confirm dialog box will be displayed when [back](#routerbackdeprecated) is executed to return to a page. The page return operation is performed only after the user confirms. This is applicable to scenarios where you need to prevent data loss caused by accidental return operations, for example, when the user is filling in a form, editing a document, or making a payment, a confirm dialog box is displayed to avoid accidental exit.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [showAlertBeforeBackPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#showalertbeforebackpage) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [EnableAlertOptions](#enablealertoptions) | Yes | Description of the dialog box. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  this.getUIContext().getRouter().showAlertBeforeBackPage({
    message: 'Message Info'
  });
} catch (err) {
  console.error(`showAlertBeforeBackPage failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
}
```

#### EnableAlertOptions

Describes the confirm dialog box.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| message | string | No | No | Content displayed in the confirm dialog box. |

#### router.hideAlertBeforeBackPage(deprecated)

hideAlertBeforeBackPage(): void

Disables the display of a confirm dialog box before returning to the previous page. After this API is called, the return confirm dialog box enabled by [showAlertBeforeBackPage](#routershowalertbeforebackpagedeprecated) will be closed, and the [back](#routerbackdeprecated) operation will no longer display a confirm dialog box but will directly perform the page return.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [hideAlertBeforeBackPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#hidealertbeforebackpage) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
this.getUIContext().getRouter().hideAlertBeforeBackPage();
```

#### router.getParams(deprecated)

getParams(): Object

Obtains the parameters passed from the page that initiates redirection to the current page.

- This API is supported since API version 8 and deprecated since API version 18. You are advised to use [getParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getparams) instead. Before calling this API, you need to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) instance using the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can use the [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) object associated with the current UI context.

**getParams** obtains only the parameters of the current page and does not clear the parameters associated with the page.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| Object | Parameters passed from the page that initiates redirection to the current page. |

**Example**

```
this.getUIContext().getRouter().getParams();
```

#### RouterOptions

Describes the page routing options.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| url | string | No | No | URL of the target page, which can be in either of the following formats: - Absolute page path, provided by the **pages** list in the configuration file, for example: - pages/index/index - pages/detail/detail - Special value. If the value of **url** is **"/"**, the home page is redirected to. The home page defaults to the first data item in the **src** array of the page navigation configuration. If a nonexistent or invalid URL path is passed in, the navigation fails. For details about the error codes, see the error code description of each API. **Atomic service API:** This API can be used in atomic services since API version 11. |
| params | Object | No | Yes | Data that needs to be passed to the target page during redirection. The received data becomes invalid when the page is switched to another page. After navigation to the target page, use **router.getParams()** to obtain the passed parameters. In addition, in the web-like paradigm, parameters can also be used directly on the page, for example, **this.keyValue** (where **keyValue** is the value of a key in the **params** parameter during navigation). If the target page already has this parameter, its value will be overwritten by the passed parameter value. **NOTE** The **params** parameter can only pass serializable parameters. It cannot pass methods or objects returned by system APIs (for example, the **PixelMap** object defined and returned by media APIs). Passing non-serializable parameters may cause parameter transfer failure or application running exceptions. You are advised to extract the basic-type attributes that need to be passed from the objects returned by the APIs, and construct an object-type object for passing. **Atomic service API:** This API can be used in atomic services since API version 11. |
| recoverable14+ | boolean | No | Yes | Whether the corresponding page is recoverable. Default value: **true**. **true**: The corresponding page is recoverable. **false**: The corresponding page is not recoverable. **NOTE** If an application is switched to the background and is later closed by the system due to resource constraints or other reasons, a page marked as recoverable can be restored by the system when the application is brought back to the foreground. For more details, see [UIAbility Backup and Restore](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-recover-guideline). |

The page routing stack supports a maximum of 32 pages.

#### RouterMode9+

Enumerates the routing modes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Standard | 0 | Multi-instance mode, which is also the default page navigation mode. The target page is added to the top of the page stack, regardless of whether a page with the same URL already exists in the stack. This mode is suitable for scenarios where multiple identical pages need to be retained, for example, when product detail pages are browsed, each product requires an independent page instance. **NOTE** If no routing mode is specified, the default multi-instance mode is used for page navigation. |
| Single | 1 | Singleton mode. If the URL of the target page already exists in the page stack, the page with that URL is moved to the top of the stack. If the URL of the target page has no matching page in the page stack, the default multi-instance mode is used for page navigation. This mode is suitable for scenarios where a unique page instance needs to be maintained, for example, pages such as the home page and login page that should not appear repeatedly in the stack. |

#### NamedRouterOptions10+

Describes the named route options.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Name of the target named route page, which must be a registered named route name. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. **System capability:** SystemCapability.ArkUI.ArkUI.Full |
| params | Object | No | Yes | Data that needs to be passed to the target page during redirection. After navigating to the target page, use **router.getParams()** to obtain the passed parameters. In addition, in the web-like paradigm, parameters can also be used directly on the page, for example, **this.keyValue** (where **keyValue** is the value of a key in the **params** parameter during navigation). If the target page already has this parameter, its value will be overwritten by the passed parameter value. **NOTE** The **params** parameter can only pass serializable parameters. It cannot pass methods or objects returned by system APIs (for example, the **PixelMap** object defined and returned by media APIs). Passing non-serializable parameters may cause parameter transfer failure or application running exceptions. You are advised to extract the basic-type attributes that need to be passed from objects returned by system APIs, and construct an object-type object for passing. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. **System capability:** SystemCapability.ArkUI.ArkUI.Full |
| recoverable14+ | boolean | No | Yes | Whether the corresponding page is recoverable. Default value: **true**. **true**: The corresponding page is recoverable. **false**: The corresponding page is not recoverable. **NOTE** If an application is switched to the background and is later closed by the system due to resource constraints or other reasons, a page marked as recoverable can be restored by the system when the application is brought back to the foreground. For more details, see [UIAbility Backup and Restore](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-recover-guideline). **System capability**: SystemCapability.ArkUI.ArkUI.Lite |

#### Examples

#### JavaScript-based Web-like Development Paradigm

The following sample code applies only to JavaScript files, not ArkTS files.

```
// Current page
export default {
  pushPage() {
    router.pushUrl({
      url: 'pages/detail/detail',
      params: {
        data1: 'message'
      }
    });
  }
}
```

```
// detail page
export default {
  onInit() {
    console.info('showData1:' + router.getParams()['data1']);
  }
}
```

#### TypeScript-based Declarative Development Paradigm

Directly using **router** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance using **getUIContext**, and then obtain the associated **router** object using [getRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getrouter).

```
// Navigate to the target page through router.pushUrl with the params parameter carried.
import { router } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

// Define the class for passing parameters.
class InnerParams {
  array: number[];

  constructor(tuple: number[]) {
    this.array = tuple;
  }
}

class RouterParams {
  text: string;
  data: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.text = str;
    this.data = new InnerParams(tuple);
  }
}

@Entry
@Component
struct Index {
  async routePage() {
    let options: router.RouterOptions = {
      url: 'pages/second',
      params: new RouterParams('This is the value on the first page', [12, 45, 78])
    };
    // You are advised to use this.getUIContext().getRouter().pushUrl().
    this.getUIContext().getRouter().pushUrl(options)
      .then(() => {
        console.info(`pushUrl finish`);
      })
      .catch((err: ESObject) => {
        console.error(`pushUrl failed, code is ${(err as BusinessError).code}, message is ${(err as BusinessError).message}`);
      })
    }

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text('This is the first page.')
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
      Button() {
        Text('next page')
          .fontSize(25)
          .fontWeight(FontWeight.Bold)
      }.type(ButtonType.Capsule)
      .margin({ top: 20 })
      .backgroundColor('#ccc')
      .onClick(() => {
        this.routePage()
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

```
// Receive the transferred parameters on the second page.
import { router } from '@kit.ArkUI';

class InnerParams {
  array: number[];

  constructor(tuple: number[]) {
    this.array = tuple;
  }
}

class RouterParams {
  text: string;
  data: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.text = str;
    this.data = new InnerParams(tuple);
  }
}

@Entry
@Component
struct Second {
  private content: string = "This is the second page.";
  // You are advised to use this.getUIContext().getRouter().getParams().
  @State text: string = (this.getUIContext().getRouter().getParams() as RouterParams).text;
  @State data: InnerParams = (this.getUIContext().getRouter().getParams() as RouterParams).data;
  @State secondData: string = '';

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text(`${this.content}`)
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
      Text(this.text)
        .fontSize(30)
        .onClick(() => {
          this.secondData = (this.data.array[1]).toString();
        })
        .margin({ top: 20 })
      Text(`This is the data passed from the first page: ${this.secondData}`)
        .fontSize(20)
        .margin({ top: 20 })
        .backgroundColor('red')
    }
    .width('100%')
    .height('100%')
  }
}
```

#### router.push(deprecated)

push(options: RouterOptions): void

Navigates to a specified page in the application.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Page routing parameters. |

**Example**

```
class InnerParams {
  data3: number[];

  constructor(tuple: number[]) {
    this.data3 = tuple;
  }
}

class RouterParams {
  data1: string;
  data2: InnerParams;

  constructor(str: string, tuple: number[]) {
    this.data1 = str;
    this.data2 = new InnerParams(tuple);
  }
}

router.push({
  url: 'pages/routerpage2',
  params: new RouterParams('message', [123, 456, 789])
});
```

#### router.replace(deprecated)

replace(options: RouterOptions): void

Replaces the current page with another one in the application and destroys the current page. This API cannot be used to configure page transition effects. To configure page transition effects, use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RouterOptions](#routeroptions) | Yes | Description of the new page. |

**Example**

```
class RouterParams {
  data1: string;

  constructor(str: string) {
    this.data1 = str;
  }
}

router.replace({
  url: 'pages/detail',
  params: new RouterParams('message')
});
```

#### router.enableAlertBeforeBackPage(deprecated)

enableAlertBeforeBackPage(options: EnableAlertOptions): void

Enables the display of a confirm dialog box before returning to the previous page. After this API is called, a confirm dialog box will be displayed when [back](#routerbackdeprecated) is executed to return to a page. The page return operation is performed only after the user confirms; if the user cancels, the return is not performed. This is applicable to scenarios where you need to prevent data loss caused by accidental return operations, for example, when the user is filling in a form, editing a document, or making a payment, a confirm dialog box is displayed to avoid accidental exit.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [showAlertBeforeBackPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#showalertbeforebackpage) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [EnableAlertOptions](#enablealertoptions) | Yes | Description of the dialog box. |

**Example**

```
router.enableAlertBeforeBackPage({
  message: 'Message Info'
});
```

#### router.disableAlertBeforeBackPage(deprecated)

disableAlertBeforeBackPage(): void

Disables the display of a confirm dialog box before returning to the previous page. After this API is called, the return confirm dialog box enabled by [enableAlertBeforeBackPage](#routerenablealertbeforebackpagedeprecated) will be closed, and the [back](#routerbackdeprecated) operation will no longer display a confirm dialog box but will directly perform the page return.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [hideAlertBeforeBackPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#hidealertbeforebackpage) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
router.disableAlertBeforeBackPage();
```

#### Example

This example shows the redirection features of the router.[replace](#routerreplacedeprecated) and router.[replaceUrl](#routerreplaceurldeprecated) APIs in the web-like paradigm.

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
  border-radius: 21px;
  color: #ffffff;
  font-size: 14px;
  text-align: center;
}

.action-button-primary {
  margin-top: 22px;
  background-color: #2563eb;
}

.action-button-secondary {
  margin-top: 10px;
  background-color: #16a34a;
}
```

```
<!--index.hml-->
<div class="page">
    <text class="page-name">{{ pageName }}</text>
    <text class="tips">{{ tips }}</text>
    <text class="status">{{ statusText }}</text>
    <input class="action-button action-button-primary" type="button" value="replace to routerPage" onclick="replaceToRouterPage"></input>
    <input class="action-button action-button-secondary" type="button" value="replaceUrl to routerPage" onclick="replaceUrlToRouterPage"></input>
</div>
```

```
// index.js
import router from '@ohos.router';

export default {
    data: {
        pageName: 'Index Page',
        tips: 'Use replace or replaceUrl to open routerPage.',
        statusText: 'Current page: index'
    },
    replaceToRouterPage: function() {
        router.replace({
            uri: 'pages/routerPages/routerPage',
            params: {
                statusText: 'Opened by router.replace.'
            }
        });
    },
    replaceUrlToRouterPage: function() {
        router.replaceUrl({
            uri: 'pages/routerPages/routerPage',
            params: {
                statusText: 'Opened by router.replaceUrl.'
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
  border-radius: 21px;
  color: #ffffff;
  font-size: 14px;
  text-align: center;
}

.action-button-primary {
  margin-top: 22px;
  background-color: #2563eb;
}

.action-button-secondary {
  margin-top: 10px;
  background-color: #16a34a;
}
```

```
<!--routerPage.hml-->
<div class="page">
    <text class="page-name">{{ pageName }}</text>
    <text class="tips">{{ tips }}</text>
    <text class="status">{{ statusText }}</text>
    <input class="action-button action-button-primary" type="button" value="replace to index" onclick="replaceToIndex"></input>
    <input class="action-button action-button-secondary" type="button" value="replaceUrl to index" onclick="replaceUrlToIndex"></input>
</div>
```

```
// routerPage.js
import router from '@ohos.router';

export default {
    data: {
        pageName: 'Router Page',
        tips: 'Use replace or replaceUrl to return to index.',
        statusText: 'Current page: routerPage'
    },
    replaceToIndex: function() {
        router.replace({
            uri: 'pages/index/index',
            params: {
                statusText: 'Returned by router.replace.'
            }
        });
    },
    replaceUrlToIndex: function() {
        router.replaceUrl({
            uri: 'pages/index/index',
            params: {
                statusText: 'Returned by router.replaceUrl.'
            }
        });
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/i-a7AVNqT8ey3ClL2ozktA/en-us_image_0000002800270816.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF598E5D0EE813B48F063907A6E61DD6009081092CDB50B599A0B9EBA4E480D7)
