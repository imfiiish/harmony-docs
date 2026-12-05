---
title: "API Call Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal
fileName: errorcode-internal
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:56:19"
---
# API Call Error Codes

This topic describes only the error codes specific to this module. If an API call exception occurs when you use ArkUI APIs, refer to the error code information in this topic to locate the cause and take the corresponding measures. For universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 100001 Internal Error

**Error Message**

When used for [@ohos.animator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-animator): "The specified page is not found or the object property list is not obtained."

When used for [@ohos.promptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction) or [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext): "Internal error."

When used for [@ohos.router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router): "Internal error. UI execution context is not found."

When used for the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) routing framework: "Internal error. Create NavDestination failed, probably caused by wrong UIContext."

When used for [@ohos.arkui.componentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentsnapshot): "The builder is not a valid build function."

When used for [@ohos.arkui.componentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentutils): "UI execution context not found."

**Symptom**

For [@ohos.animator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-animator) or [@ohos.promptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction), this error code is reported when an internal error that you cannot rectify occurs, with specific details included in the error message.

For [@ohos.router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router), this error code is represented as a string type.

For the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) routing framework, this error code is represented as a number type.

For [@ohos.arkui.componentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentsnapshot), this error code is triggered when the internal state is abnormal.

For [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext), this error code is reported when an internal error that cannot be rectified by developers occurs.

**Possible Cause**

For [@ohos.animator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-animator), [@ohos.router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router), or the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) routing framework: failure to obtain the rendering engine or parse parameters.

For [@ohos.promptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction): failure to obtain the rendering engine or parse parameters, or unclear UI context.

For [@ohos.arkui.componentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentsnapshot): failure to obtain a valid UI instance, null pointer exception, UI instance internal state validation exception, failure to query the node because the component is not mounted to the component tree, or the screenshot size exceeding the hardware limit (which varies with the hardware platform).

For [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext): failure to create a UI instance because the memory is insufficient, or the JS VM is abnormal.

**Solution**

For issues related to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context), use the APIs provided in **UIContext**. For details, see [Using the UI Context API for UI Operations (UIContext)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface).
