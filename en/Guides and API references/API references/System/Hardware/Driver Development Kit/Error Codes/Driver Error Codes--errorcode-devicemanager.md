---
title: "Driver Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicemanager
fileName: errorcode-devicemanager
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > Error Codes"
updated: "2026-12-02 12:00:57"
---
# Driver Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 22900001 ExternalDeviceManager Service Exception or busType Parameter Error

**Error Message**

ExternalDeviceManager service exception or busType parameter error.

**Description**

This error code is reported if the ExternalDeviceManager service is abnormal or the **busType** parameter is invalid.

**Possible Causes**

1. The product type is incorrect. Only PCs/2-in-1 products are supported.
2. An internal communication error occurs in the ExternalDeviceManager service.
3. If the busType parameter exists in the API, the value of this parameter is not within the valid range.

**Solution**

1. Change the product type.
2. Restart the device. or submit a trouble ticket through Customer Service.
3. Query the supported bus types using deviceManager.BusType.

#### 26300001 ExternalDeviceManager Service Exception

**Error Message**

ExternalDeviceManager service exception.

**Description**

This error code is reported if the ExternalDeviceManager service is abnormal.

**Possible Causes**

1. The product type is incorrect. Only PCs/2-in-1 products are supported.
2. An internal communication error occurs in the ExternalDeviceManager service.

**Solution**

1. Change the product type.
2. Restart the device. or submit a trouble ticket through Customer Service.

#### 26300002 Binding Driver Client to Driver Server Failed

**Error Message**

The driver service does not allow any client to bind.

**Description**

This error code is reported if a driver client is prohibited from binding a driver server.

**Possible Causes**

In the source code project of the non-standard peripheral driver, an incorrect value is set for **ohos.permission.ACCESS_DDK_ALLOWED** in the metadata attribute of the extensionAbilities structure whose type is **driver** in the **entry/src/main/module.json5** file.

**Solution**

In the source code project of the non-standard peripheral driver, open the **entry/src/main/module.json5** file, and assign the value **true** to **ohos.permission.ACCESS_DDK_ALLOWED** in the metadata attribute of the extensionAbilities structure whose type is **driver**.

#### 26300003 Driver Client Not Bound to Any Driver Server

**Error Message**

There is no binding relationship.

**Description**

This error code is reported if a driver client is not bound to any driver server.

**Possible Causes**

[unbindDriverWithDeviceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-driver-devicemanager#devicemanagerunbinddriverwithdeviceid19) is called when [bindDriverWithDeviceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-driver-devicemanager#devicemanagerbinddriverwithdeviceid19) is not called or fails to be called.

**Solution**

Call [unbindDriverWithDeviceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-driver-devicemanager#devicemanagerunbinddriverwithdeviceid19) only after [bindDriverWithDeviceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-driver-devicemanager#devicemanagerbinddriverwithdeviceid19) is called successfully.
