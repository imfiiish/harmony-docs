---
title: "hdc Command Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-errorcode-00404
fileName: ide-debug-errorcode-00404
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Debugging Error Codes"
updated: "2026-12-03 06:51:26"
---
# hdc Command Error Codes

#### 00404035 HAP Installation Timeout

**Error Message**

Install hap timeout.

**Symptom**

The HAP installation timed out.

**Possible Causes**

The device connection or the HDC service is abnormal.

**Solution**

Reconnect the device, or run the **hdc kill -r** command, and try again.

#### 00404036 Temporary Directory Deletion Timeout

**Error Message**

Remove Directory Timeout: XXX.

**Symptom**

The temporary directory deletion timed out.

**Possible Causes**

The device connection or the HDC service is abnormal.

**Solution**

Reconnect the device, or run the **hdc kill -r** command, and try again.

#### 00404037 Temporary Directory Creation Timeout

**Error Message**

Create Directory Timeout.

**Symptom**

The temporary directory creation timed out.

**Possible Causes**

The device connection or the HDC service is abnormal.

**Solution**

Reconnect the device, or run the **hdc kill -r** command, and try again.

#### 00404038 Empty Build Package Information

**Error Message**

Build package info list is empty.

**Symptom**

The build package information is empty.

**Possible Causes**

No valid app package information is generated during the build process.

**Solution**

Choose **Build** > **Clean Project** on the menu bar to clear the cache and try again.

#### 00404039 Failed to Create a Temporary Directory

**Error Message**

Failed to create temporary directory during hap push operation.

**Symptom**

Failed to create a temporary directory.

**Possible Causes**

The device connection or the HDC service is abnormal.

**Solution**

Reconnect the device, or run the **hdc kill -r** command, and try again.

#### 00404040 HAP Push Timeout

**Error Message**

Push Hap Timeout.

**Symptom**

The HAP push operation timed out.

**Possible Causes**

A non-original data cable with a low transfer speed is used, or the HDC service is abnormal.

**Solution**

Use the original data cable, or run the **hdc kill -r** command, and try again.

#### 00404041 Enhanced Error Info Not Supported

**Error Message**

Start ability failed:The current device version does not support enhance error info. Update device version or deselect the Enhanced Error Info.

**Symptom**

Failed to start the ability because the device does not support Enhanced Error Info.

**Possible Causes**

The current device system version does not support the Enhanced Error Info feature.

**Solution**

Upgrade the device system, or clear the **Enhanced Error Info** check box in the **Run/Debug Configurations** panel.

#### 00404042 Multi Thread Check Not Supported

**Error Message**

The current device version does not support multi thread check. Update device version or deselect the Multi Thread Check.

**Symptom**

The device does not support Multi Thread Check.

**Possible Causes**

The current device system version does not support Multi Thread Check.

**Solution**

Upgrade the device system, or clear the **Multi Thread Check** check box in the **Run/Debug Configurations** panel.

#### 00404053 Wait-for-Debug Capability Not Supported

**Error Message**

The current device version does not support the waiting for debugging capability. Update or upgrade the device version.

**Symptom**

The current device system version does not support the wait-for-debug capability.

**Possible Causes**

The current device system version does not support the wait-for-debug capability.

**Solution**

Upgrade the current device system version.

#### 00404054 Wait-for-Debug Command Execution Timed Out

**Error Message**

Waiting for the debug command times out.

**Symptom**

The command to set the app into wait-for-debug mode timed out.

**Possible Causes**

The device connection or the HDC service is abnormal.

**Solution**

Reconnect the device, or run the **hdc kill -r** command, and try again.

#### 00404055 App Not Installed or Not Signed with a Debug Certificate

**Error Message**

This app is not installed or not signed with a debug signature.

**Symptom**

The target app is not installed or not signed with a debug certificate.

**Possible Causes**

1. The command to set the app into wait-for-debug mode failed because the app is not installed or not signed with a debug certificate.
2. The device connection is abnormal, causing command execution to fail.

**Solution**

1. Ensure that the app is installed and signed with a debug certificate.
2. Check whether the device connection is normal. If not, reconnect the device and restart the wait-for-debug process.

#### 00404056 Failed to Install the .bin Package

**Error Message**

Install bin failed.

**Symptom**

Failed to install the .bin package.

**Possible Causes**

1. The device is in power saving mode.
2. The device connection or the hdc service is abnormal.

**Solution**

1. Check whether the device connection is normal. If not, reconnect the device and restart it.
2. If a specific installation error code is displayed, refer to Common Errors Encountered When Installing an Application Package on a Lite Wearable for troubleshooting.

#### 00404057 Failed to Debug Lite Wearable Apps

**Error Message**

Lite Wearable apps run on wearable devices and cannot be debugged.

**Symptom**

Lite wearable apps can only be run, not debugged, on wearables.

**Possible Causes**

Lite wearable apps can only be run, not debugged, on wearables.

**Solution**

Run the app instead of debugging it.
