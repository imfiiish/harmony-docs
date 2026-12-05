---
title: "DlpAntiPeep"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-dlpantipeep
fileName: errorcode-devicesecurity-dlpantipeep
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:38"
---
# DlpAntiPeep

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 201 Permission Verification Failed

**Message**

Permission denied.

**Symptom**

Permission verification failed.

**Possible causes**

The HAP has not obtained the **ohos.permission.DLP_GET_HIDE_STATUS** permission.

**Solution**

Only apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

#### 801 Capability Not Supported by Device

**Message**

Capability not supported.

**Symptom**

This API is not supported on the current device.

**Possible causes**

The current device does not support this function.

**Solution**

Do not call this API on devices that do not support this API.

#### 1020600001 Internal Error

**Message**

Internal error.

**Symptom**

An internal error occurs in the DlpAntiPeep API.

**Possible causes**

An internal function error occurs. The global screen privacy switch is not enabled.

**Solution**

1. Try again in the service scenario.
2. Submit a ticket online for assistance.

#### 1020600002 Screen Privacy Not Enabled

**Message**

The antipeep function is not enabled.

**Symptom**

The screen privacy switch is not enabled.

**Possible causes**

The global screen privacy switch or the app-level switch is not enabled under system settings.

**Solution**

Enable the screen privacy switch and try again.

Step 1: Go to **Settings** > **Privacy & security** > **Screen Privacy**, and enable the global screen privacy switch. Then enable the screen privacy switch for the desired app.

Step 2: Go to the lock screen and perform face unlock.

#### 1020600003 App Not in the Foreground

**Message**

The protected application is not displayed on the screen.

**Symptom**

The app was not in the foreground, leading to the screen privacy API call failure.

**Possible causes**

The app was in the background when it called the screen privacy API.

**Solution**

Try again when the app is in the foreground.

#### 1020600004 Facial Recognition Not Set

**Message**

Facial recognition is not set.

**Symptom**

The user has not set up facial recognition, and the screen privacy feature cannot be enabled.

**Possible causes**

The user has not set up facial recognition under **Biometrics & screen lock**.

**Solution**

Prompt the user to set up facial recognition.

#### 1020600005 Notification Already Published

**Message**

The anti-peep information has been published.

**Symptom**

A live view already exists for the peeking state.

**Possible causes**

The app attempted to send a live view to notify of a peeking state, but the live view already exists.

**Solution**

No action is required. The live view notification that the app attempts to send already exists.

#### 1020600006 No Peeking Risk Detected

**Message**

No peeping risk detected.

**Symptom**

No peeking risk is detected.

**Possible causes**

When the app calls the API, the system does not detect any peeking risk.

**Solution**

No action is required. No notification or protection is provided in non-risk scenarios.
