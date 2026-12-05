---
title: "NotificationTemplate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationtemplate
fileName: js-apis-inner-notification-notificationtemplate
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:16"
---
# NotificationTemplate

This module defines the notification template, which is used to specify the template type for a notification.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The predefined system templates are supported. You only need to provide the template name and related data for the system to automatically render the notification style that complies with the specifications.

Application scenario: Currently, only the upload and download scenarios are supported.

#### NotificationTemplate

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Template name. Currently, only the progress bar notification template indicating download progress is supported, with the value **downloadTemplate**. The string length cannot exceed 202 bytes; any excess will be truncated. It cannot be an empty string. |
| data | Record<string, Object> | No | No | Template data. - **title**: Download title. Mandatory field, with a string value. - **fileName**: Download file name. Mandatory field, with a string value. - **progressValue**: Download progress, with a numeric value. The recommended value range is 0 to 100, representing the percentage progress. When **progressValue** is less than or equal to 0, the progress is 0; when it is greater than or equal to 100, the progress ring disappears, indicating that the download is complete. |
