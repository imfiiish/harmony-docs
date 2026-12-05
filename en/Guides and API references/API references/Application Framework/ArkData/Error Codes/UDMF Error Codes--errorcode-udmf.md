---
title: "UDMF Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-udmf
fileName: errorcode-udmf
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > Error Codes"
updated: "2026-12-02 11:55:44"
---
# UDMF Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 20400001 Settings Already Exist

**Error Message**

Settings already exist. To reconfigure, remove the existing sharing options.

**Description**

The data to be set by **setAppShareOptions()** already exists.

**Possible Causes**

This error code is reported when [setAppShareOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddatachannelsetappshareoptions14) is called repeatedly to set **ShareOptions** of the drag-and-drop channel data.

**Solution**

First call [removeAppShareOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddatachannelremoveappshareoptions14) to clear the current scope in which drag-and-drop channel data can be used, and then call [setAppShareOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddatachannelsetappshareoptions14) to set it again.
