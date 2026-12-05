---
title: "Drag Event Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drag-event
fileName: errorcode-drag-event
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:57:09"
---
# Drag Event Error Codes

This topic describes the error codes specific to the drag event module, covering common exceptions in data retrieval, operation phases, and data loading, to help you identify the causes of errors and take corresponding measures. For universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 190001 Data Not Found

**Error Message**

Data not found.

**Description**

This error code is reported when you call [getData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#getdata10) of **DragEvent** but the data has not been obtained yet. The error code is of the string type.

**Possible Causes**

The **DragEvent** data has not been obtained.

**Solution**

N/A

#### 190002 Data Retrieval Error

**Error Message**

Data error.

**Description**

This error code is reported when you call [getData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#getdata10) of **DragEvent** but the obtained data is incorrect. The error code is of the string type.

**Possible Causes**

The obtained data is incorrect.

**Solution**

N/A

#### 190003 Operation Not Allowed in the Current Phase

**Error Message**

Operation not allowed for current phase.

**Description**

This error code is reported when you call an API that is supported only in the [onDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) phase outside that phase. The error code is of the string type.

**Possible Causes**

The current phase is not the [onDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) phase.

**Solution**

Call the corresponding API in the [onDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) phase.

#### 190004 Operation Failed

**Error Message**

Operation failed.

**Description**

This error code is reported when you do not call [cancelDataLoading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#canceldataloading15) during the data loading process after the drag is released. The error code is of the string type.

**Possible Causes**

The API is called at a wrong time.

**Solution**

Call the [cancelDataLoading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#canceldataloading15) API during data loading.
