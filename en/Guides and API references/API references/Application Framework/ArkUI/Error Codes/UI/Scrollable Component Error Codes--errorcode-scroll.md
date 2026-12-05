---
title: "Scrollable Component Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scroll
fileName: errorcode-scroll
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:04"
---
# Scrollable Component Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 100004 Controller Not Bound to Component

**Error Message**

Controller not bound to component.

**Description**

This error code is reported when an API is called through a controller but no controller is bound to the component. The error code is a string.

**Possible Causes**

The API called requires a controller, but the component is not bound to one.

**Solution**

Verify that the controller is properly bound to a component and that the component has not been released.
