---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-car
fileName: errorcode-car
lang: en
section: "Guides and API references > API references > System > Hardware > Car Kit > ArkTS APIs"
updated: "2026-12-02 12:01:50"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1003810001 Invalid Parameter Value

**Error Message**

Invalid parameter value.

**Error Description**

Invalid parameter value.

**Possible Causes**

1. The length of the destination name or waypoint name specified when setting the navigation status exceeds 1,024 bytes.
2. The length of the current road name or next road name specified when setting the navigation metadata exceeds 1,024 bytes.
3. The parameter value is out of range. For example, the latitude or longitude specified when setting the navigation status is not within the valid range (latitude: [–90, 90]; longitude: [–180, 180]).

**Solution**

Ensure that valid parameter values are passed when setting the navigation status and navigation metadata.

#### 1003810002 Total Size of All Parameters Exceeds the Limit

**Error Message**

The total size of all parameters exceeds the limit.

**Error Description**

The total size of all parameters exceeds the limit.

**Possible Causes**

1. Too many waypoints are added when setting the navigation status.
2. If an intersection zoom-in view is passed when setting the navigation metadata, the total size of all parameters may exceed the limit (200 KB).

**Solution**

1. Verify that the number of waypoints added when setting the navigation status does not exceed 20.
2. If an intersection zoom-in view with a large size needs to be passed when setting the navigation metadata, you are advised to compress the image.

#### 1027500001 Internal System Error

**Error Message**

System internal error.

**Error Description**

Internal system error.

**Possible Causes**

The system process crashes. As a result, parameters cannot be delivered.

**Solution**

Wait for the related service to restart, or restart the CDC.

#### 1022610000 Parameter Check Failed

**Error Message**

Parameter check failed.

**Error Description**

Parameter verification failed.

**Possible Causes**

1. The parameter value is out of the valid range allowed by the signal.
2. The signal data type does not match the API. For example, the API for obtaining an integer value is used to obtain a floating-point signal.
3. The buffer size is insufficient or exceeds the upper limit.
4. The setting callback or subscription callback is empty.
5. The signal name (vspecName) is empty or its length exceeds the upper limit.
6. The signal value conversion or unit conversion verification fails.
7. The input set parameter is empty.

**Solution**

Check the parameter type, value range, length, and whether the parameter is mandatory by referring to the parameter description of each API in [@hms.carService.carControl Vehicle Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-car-service-car-control). Ensure that the parameter settings are consistent with the signal definition and try again.

#### 1022620000 Signal Operation Failed

**Error Message**

Signal operation failed.

**Error Description**

The signal operation failed.

**Possible Causes**

1. The signal is read-only and cannot be set.
2. The signal has been disabled and cannot be set.
3. The signal setting failed to be delivered to the HAL.
4. The current vehicle model does not support the signal (such as the steering wheel angle, accelerator or brake pedal position, and remaining fuel).
5. The signal value is not initialized, or the obtained signal value or cached value is empty.
6. The value range of the signal upstream check is incorrect, or an unknown data type is reported.

**Solution**

1. Check whether the target signal is supported by the current vehicle model. You can query the API capability information set through the system API.
2. Check whether the target signal can be set (not read-only).
3. If the signal is not supported by the current vehicle model, do not call the corresponding API. Otherwise, try again later.

#### 1022630000 Signal Subscription Failed

**Error Message**

Signal subscription failed.

**Error Description**

The signal subscription failed.

**Possible Causes**

1. The signal cannot be subscribed to.
2. An API is directly called to cancel the subscription of the signal that is not subscribed to.
3. The same signal is subscribed to repeatedly. (Only one subscription callback is allowed for the same vspecName in the same process.)
4. The subscription client object is empty.

**Solution**

1. Check whether the target signal can be subscribed to.
2. Avoid repeated subscription to the same vspecName.
3. Before canceling the subscription, ensure that the signal has been successfully subscribed to.

#### 1022640000 Driving Safety Policy Rejected

**Error Message**

Driving safety strategy denied.

**Error Description**

The driving safety policy is rejected.

**Possible Causes**

The operation cannot be performed in the current driving status.

**Solution**

Retry the operation when the status meets the safety policy (for example, the vehicle is parked).

#### 1022650000 Inter-Process Communication Failure

**Error Message**

IPC failed.

**Error Description**

Failed to conduct inter-process communication.

**Possible Causes**

1. The system ability (SA) service is not started or has exited abnormally.
2. Serialization or deserialization of IPC MessageParcel data is abnormal.
3. The remote calling of SendRequest fails, the IPC channel is disconnected, or the remote process crashes.
4. The death callback (DeathRecipient) fails to be registered.

**Solution**

Step 1: Check the SA service status.

1.1 Run the system command to check whether the SA service (7994) has been started.

1.2 If the service is not started, wait for the system to automatically load it.

Step 2: Check the IPC link.

2.1 Ensure that the IPC channel between the caller process and the SA service process is normal.

2.2 Check the IPC-related exception information in the system logs.

Step 3: Retry and recover.

3.1 Implement the retry logic. Retry every 500 ms for a maximum of three times.

3.2 If the fault persists, restart the SA service.

Note: Restarting the SA service affects all signal communication. Perform this operation in non-critical driving scenarios.

#### 1022660000 Hardware Abstraction Layer Failure

**Error Message**

HAL error.

**Error Description**

HAL error.

**Possible Causes**

1. The HAL service is not started or the connection is abnormal. As a result, the HAL connection fails.
2. The HAL is busy or the resources are temporarily unavailable. **TRY_AGAIN** is returned, indicating that you are advised to try again.
3. The HAL permission verification fails, and the current request is rejected (**ACCESS_DENIED**).
4. The HAL request processing times out, and no response is returned within the specified time.
5. An internal error (**INTERNAL_ERROR**) occurs at the HAL, for example, a driver exception or hardware fault.

**Solution**

Step 1: Check the HAL connection.

1.1 Check whether the HAL service process is running properly.

1.2 If the HAL service is abnormal, restart the HAL service or related driver module.

Step 2: Process the **TRY_AGAIN** message.

2.1 If a **TRY_AGAIN** error is received, wait for 500 ms to 1s and try again.

2.2 Set the maximum number of retry times (3 is recommended). If the number of retry times exceeds the maximum, an error is reported and the retry stops.

Step 3: Check for permissions issues.

3.1 Check the access control configuration at the HAL to ensure that the caller has the permission to access the signal.

3.2 If the issue is caused by incorrect permission configuration, contact the HAL side to update the access control policy.

Step 4: Check for timeout issues.

4.1 Check whether the hardware communication link (such as the CAN bus) is normal.

4.2 Check whether the hardware response time is within a reasonable range and check for hardware performance issues.

Step 5: Check for HAL internal errors.

5.1 Collect HAL logs to locate the specific internal error.

5.2 If the issue is caused by a hardware fault, contact hardware maintenance personnel for troubleshooting.

Warning: HAL internal errors may indicate hardware faults. Do not ignore them and check them in a timely manner.

#### 1022670000 TLV Encoding or Decoding Failed

**Error Message**

TLV encoding or decoding failed.

**Error Description**

The type length value (TLV) encoding or decoding failed.

**Possible Causes**

1. The TLV encoding failed (the value type does not match or the data conversion is abnormal).
2. The TLV decoding failed (the data format is invalid).
3. The TLV template corresponding to the vspecName and mode is not found.
4. The TLV tag is invalid (the tag ID is not in the range of [1, 30]).

**Solution**

1. Check whether the tag ID and value type are correct.
2. Ensure that the TLV template corresponding to the input vspecName and mode exists.
3. Ensure that data to be decoded comes from the subscribed or obtained TLV byte array.

#### 1022680000 Function Module Exception

**Error Message**

Function module error.

**Error Description**

The function module is abnormal.

**Possible Causes**

1. The function module is not loaded or has exited abnormally. As a result, the module is unavailable.
2. The function module is in the initialization process and is not ready yet.

**Solution**

Step 1: Check the module status.

1.1 Check the system logs to confirm the loading and running status of the function module.

1.2 If the module is not loaded, wait for the system to automatically load it or contact the system side to confirm the module configuration.

Step 2: Process the scenario where the initialization is in progress.

2.1 If the error message "The function module is being initialized" is displayed, wait for 1 to 2 seconds and try again.

2.2 Set the maximum number of retry times (5 is recommended). Initialization is usually completed within several seconds.

Step 3: Check whether the module is unavailable.

3.1 Check whether the services and resources on which the module depends are ready.

3.2 If the module remains unavailable, restart related services or contact the system development team.

#### 1022690000 Service Error

**Error Message**

Service error.

**Error Description**

A service error occurs.

**Possible Causes**

1. An internal system error occurs, for example, memory allocation or task delivery fails.
2. The service is unavailable (the client manager fails to be initialized).
3. The service is being initialized.
4. Other errors.

**Solution**

1. If the error message "The service is being initialized" is displayed, wait for 1 to 2 seconds and try again.
2. If the issue persists, restart the related service or the CDC.
