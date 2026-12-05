---
title: "deviceInfo Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-device-info
fileName: errorcode-device-info
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > Error Codes"
updated: "2026-12-02 12:02:04"
---
# deviceInfo Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 14700103 Operation Denied Due to Permission

**Error Message**

The operation on the system permission is denied.

**Description**

This error code is reported when the application does not have the permission of the corresponding field, such as the ohos.permission.sec.ACCESS_UDID permission.

**Possible Causes**

The application does not have the required permission, such as ohos.permission.sec.ACCESS_UDID.

**Solution**

Add the required permission to the configuration file, for example, **{"name": "ohos.permission.sec.ACCESS_UDID"}**. Different fields may require different permissions. For details, see [@ohos.deviceInfo (Device Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info).
