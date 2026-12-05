---
title: "notification.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-notification-h
fileName: capi-notification-h
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > C APIs > Header Files"
updated: "2026-12-02 11:55:11"
---
# notification.h

#### Overview

Defines APIs for notification services.

**File to include**: <NotificationKit/notification.h>

**Library**: libohnotification.so

**System capability**: SystemCapability.Notification.Notification

**Since**: 13

**Related module**: [NOTIFICATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-notification)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [bool OH_Notification_IsNotificationEnabled(void)](#oh_notification_isnotificationenabled) | Checks whether the notification of the specified application is enabled. |

#### Function Description

#### OH_Notification_IsNotificationEnabled()

```
bool OH_Notification_IsNotificationEnabled(void)
```

**Description**

Checks whether the notification of the specified application is enabled.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| bool | **true** - Notification is enabled for the specified application. **false** - Notification is not enabled for the specified application. |
