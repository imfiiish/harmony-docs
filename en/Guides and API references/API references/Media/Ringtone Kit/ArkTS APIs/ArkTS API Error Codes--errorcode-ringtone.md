---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ringtone
fileName: errorcode-ringtone
lang: en
section: "Guides and API references > API references > Media > Ringtone Kit > ArkTS APIs"
updated: "2026-12-02 11:53:57"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1011600001 Operation Canceled by User

**Error Message**

User canceled.

**Description**

After the user opens the dialog box, the user cancels the dialog box before the ringtone setting is complete.

**Possible Causes**

User operation error.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1011600002 The File Does Not Exist

**Error Message**

The media file is not found.

**Description**

No file exists in the input file path.

**Possible Causes**

The [ringtone.startRingtoneSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ringtone-ringtone#ringtonestartringtonesetting) API is called before a file is successfully created.

**Solution**

Ensure that the corresponding file is passed to the file path and then try again, or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1011600003 Dialog Box Display Error

**Error Message**

Failed to show the dialog box.

**Description**

This error code is reported when an internal system error occurs.

**Possible Causes**

An unknown error occurred.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1011600004 Failed to Call the System API

**Error Message**

Failed to call the system API.

**Description**

This error code is reported when an internal system error occurs.

**Possible Causes**

An unknown error occurred.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1011600005 File Type Mismatch

**Error Message**

The data type does not match the ringtone type.

**Description**

Failed to match the file type.

**Possible Causes**

The input file type does not match.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1011699999 Internal System Error

**Error Message**

System exception.

**Description**

This error code is reported when an internal system error occurs.

**Possible Causes**

An unknown error occurred.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).
