---
title: "SecurityAudit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-securityaudit
fileName: errorcode-devicesecurity-securityaudit
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:28"
---
# SecurityAudit

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1012000001 Internal Error

**Message**

Internal error.

**Symptom**

Internal error.

**Possible causes**

1. The system service process is faulty.
2. Inter-Process Communication (IPC) cross-process call failed.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1012000002 Client Quantity Exceeds Upper Limit

**Message**

The number of clients exceeds the global upper limit.

**Symptom**

The total number of clients exceeds the upper limit.

**Possible causes**

The number of client instances requested by the current device for audit event management exceeds the upper limit (16).

**Solution**

In the notification event application scenario, use the **deleteClient** API to delete unnecessary client instances and use the **newClient** API to apply for new notification client instances for audit event management.

In the authentication event application scenario, use the **deleteAuthClient** API to delete unnecessary client instances and use the **newAuthClient** API to apply for new authentication client instances for audit event management.

#### 1012000003 Client Quantity in a Process Exceeds Upper Limit

**Message**

The number of clients exceeds the current process upper limit.

**Symptom**

The number of clients in a process exceeds the upper limit.

**Possible causes**

The number of client instances requested by the current process for audit event management exceeds the upper limit (2).

**Solution**

In the notification event application scenario, use the **deleteClient** API to delete unnecessary client instances and use the **newClient** API to apply for new notification client instances for audit event management.

In the authentication event application scenario, use the **deleteAuthClient** API to delete unnecessary client instances and use the **newAuthClient** API to apply for new authentication client instances for audit event management.

#### 1012000004 Filter Quantity Exceeds Upper Limit

**Message**

The number of filters exceeds the upper limit.

**Symptom**

The number of filters exceeds the upper limit.

**Possible causes**

The number of filter values set for the client instance exceeds the upper limit (256).

**Solution**

Delete unnecessary filters using **removeFilter** of the client instance and set new filters using **addFilter** of the client instance based on the application scenario.

#### 1012000005 Filter Not Supported by Event

**Message**

The event does not support the filter condition.

**Symptom**

The event does not support this filter.

**Possible causes**

The event with the specified ID does not support this filter.

**Solution**

Check whether the current event supports this filter. If not, change the filter.

#### 1012000006 Queried Process Quantity Exceeds Upper Limit

**Message**

The number of queried processes exceeds the threshold.

**Symptom**

The number of queried processes exceeds the upper limit.

**Possible causes**

The number of processes queried by the current process exceeds the upper limit (16).

**Solution**

Reduce the number of processes queried at a time and try again.

#### 1012000007 Corresponding Authentication Event Not Found

**Message**

The auth event cannot be found.

**Symptom**

The corresponding authentication event is not found.

**Possible causes**

In the authentication event application scenario, the initiator of the authentication event subscribed by the user has exited unexpectedly, or the event has been processed. As a result, the authentication event is invalid.

**Solution**

Check whether the initiator has exited because the current event is not processed within the timeout interval or whether the event has been processed. Use an event for which no authentication policy is set.

#### 1012000008 Corresponding File Not Found

**Message**

The file cannot be found.

**Symptom**

The corresponding file is not found.

**Possible causes**

The input file path is invalid, the file does not exist, or the app does not have permission to read the file.

**Solution**

Ensure that the file exists and the current app has permission to read the file.
