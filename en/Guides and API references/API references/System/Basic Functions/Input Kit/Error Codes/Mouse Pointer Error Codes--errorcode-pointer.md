---
title: "Mouse Pointer Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pointer
fileName: errorcode-pointer
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > Error Codes"
updated: "2026-12-02 12:01:31"
---
# Mouse Pointer Error Codes

- This topic describes only module-specific error codes. For details about universal error codes, see Universal Error Codes.

#### 26500001 Invalid Window ID

**Error Message**

Invalid windowId. Possible causes: The window id does not belong to the current process.

**Description**

Invalid window ID.

**Possible Causes**

The window ID does not belong to the current process.

**Solution**

Pass in the window ID of the current process. You can obtain the attributes of the current window by calling [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9). The window ID is contained in the returned window attributes.

#### 3800001 Multimodal input internal error

**Error Message**

Input service exception. Possible causes: 1. Memory allocation failure. 2. Thread busy. 3. Service terminated abnormally. 4. Other unexpected errors. Try again later.

**Description**

Internal error of the multimodal input service.

**Possible Causes**

Unexpected errors occurred, such as memory allocation failure, busy thread, and service execution.

**Solution**

Try again later.
