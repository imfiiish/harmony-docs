---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard
fileName: errorcode-enterprise-dataguard
lang: en
section: "Guides and API references > API references > System > Security > Enterprise Data Guard Kit > ArkTS APIs"
updated: "2026-12-02 12:01:37"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal). If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1014400001 System Service Error

**Message**

System service error.

**Description**

System service error.

**Possible causes**

The system is in an insecure state, or there is a hardware failure.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1014400006 User Canceled Identity Verification

**Message**

The user canceled the identity verification process.

**Description**

The user canceled the identity verification process.

**Possible causes**

The user tapped the cancel button.

**Solution**

Initiate the verification process again.

#### 1014400102 User Identity Authentication Timed Out

**Message**

User identity authentication timed out.

**Description**

User identity authentication timed out.

**Possible causes**

The user identity authentication timed out.

**Solution**

Initiate the identity authentication process again.

#### 1014400103 Identity Authentication Failed

**Message**

Identity authentication failed.

**Description**

Identity authentication failed.

**Possible causes**

The lock screen password is incorrect.

**Solution**

Prompt the user to enter the correct lock screen password.

#### 1014400201 Invalid Device Type

**Message**

Invalid device type. The current device is not an enterprise device.

**Description**

Invalid device type. The current device is not an enterprise device.

**Possible causes**

The current device is not an enterprise device.

**Solution**

Check whether the device is an enterprise device. For details, please refer to the [MDM Kit development guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide).

#### 1014400202 Invalid userId

**Message**

Invalid userId.

**Description**

Invalid user ID.

**Possible causes**

Invalid enterprise user ID.

**Solution**

Check whether the enterprise user ID is valid.

#### 1014400203 Enterprise Recovery Key Already Exists

**Message**

The enterprise recovery key already exists.

**Description**

The enterprise recovery key already exists.

**Possible causes**

The enterprise recovery key has been obtained and cannot be obtained again.

**Solution**

Call the [getAuthChallenge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge) API to obtain a challenge and sign it. Then call the [deleteEnterpriseRecoveryKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeydeleteenterpriserecoverykey) API to delete the enterprise recovery key.

#### 1014400204 Invalid Signature

**Message**

Invalid signature.

**Description**

Invalid signature.

**Possible causes**

1. The same challenge is used to initiate two requests.
2. The API request timed out.
3. An incorrect enterprise private key is used for signing.

**Solution**

1. Call the [getAuthChallenge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge) API to obtain a new challenge and [sign it](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature).
2. Ensure that the enterprise private key is correct.

#### 1014400205 Invalid Certificate

**Message**

Invalid certificate.

**Description**

Invalid certificate.

**Possible causes**

1. Invalid certificate format.
2. The format of the public key in the certificate is incorrect.

**Solution**

1. Ensure that the certificate is in PEM format.
2. Ensure that the public key in the certificate is an ECC public key.
3. Ensure that the certificate carries a valid signature from the enterprise root certificate.

#### 1014400207 Enterprise Identity Verification Failed

**Message**

Failed to authenticate the enterprise identity.

**Description**

Enterprise identity verification failed.

**Possible causes**

1. The enterprise identity verification failed due to network connection issues.
2. The enterprise identity verification timed out.

**Solution**

Ensure normal network connection or try again.

#### 1014402001 Invalid Data Disk

**Message**

Invalid data volume.

**Description**

Invalid data disk.

**Possible causes**

1. The data disk is not mounted, and no volume exists.
2. The specified data disk does not exist.

**Solution**

Ensure that the data disk exists and is properly mounted.

#### 1001700001 System Service Error

**Message**

System service error.

**Description**

System service error.

**Possible causes**

1. IPC failed.
2. Failed to obtain/set a system parameter.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1001700101 Invalid User ID

**Message**

Invalid userId.

**Description**

Invalid user ID.

**Possible causes**

1. The user has not been created.
2. Incorrect input.

**Solution**

Verify the user ID and ensure that the user exists.

#### 1001700103 Invalid Path

**Message**

Invalid path.

**Description**

Invalid path.

**Possible causes**

1. The file for which tags need to be set does not exist.
2. The input path is not within the protection scope.
3. The user has no access permission.

**Solution**

Check whether the corresponding file exists in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction).

#### 1001700104 Tag List Check Failure

**Message**

Failed to check the tag list.

**Description**

Failed to check the tag list.

**Possible causes**

1. A tag in the tag list contains a semicolon (;).
2. The length of a single tag in the list exceeds 255 characters.
3. The total number of tags exceeds 5.

**Solution**

1. Ensure that no tag in the tag list contains semicolons (;).
2. Ensure that the length of each tag in the list does not exceed 255 characters.
3. Ensure that the total number of tags does not exceed 5.

#### 1001700105 Invalid App ID

**Message**

Invalid appId.

**Description**

Invalid app ID.

**Possible causes**

Failed to verify the app ID.

**Solution**

Ensure that the entered [app ID](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid) is the same as that obtained from **bundleManager**.

#### 1001700106 Invalid Policy Information

**Message**

Invalid policy.

**Description**

Invalid policy information.

**Possible causes**

1. The duration exceeds the maximum value 86,400,000 ms.
2. The corresponding policy is not delivered.

**Solution**

1. Ensure that the duration in the policy does not exceed the upper limit.
2. Ensure that the configured policy has been successfully delivered.

#### 1001700201 Abnormal HDC Status

**Message**

The HDC status is abnormal.

**Description**

The HDC status is abnormal.

**Possible causes**

1. HDC not enabled.
2. USB debugging not enabled.

**Solution**

Enable USB debugging and the HDC function.

#### 1001700202 Failed to Save the Private Key

**Message**

Failed to save the private key.

**Description**

Failed to save the private key.

**Possible causes**

1. Failed to parse the private key.
2. Failed to call the encryption library.

**Solution**

1. Ensure that the algorithm and format of the input private key are correct.
2. Restart the device and try again.

#### 1001700203 Failed to Save the Public Key

**Message**

Failed to save the public key.

**Description**

Failed to save the public key.

**Possible causes**

Failed to parse the public key.

**Solution**

Ensure that the algorithm and format of the input public key are correct.

#### 1001700204 Key Type Does Not Match Device Type

**Message**

The key type does not match the device type.

**Description**

The key type does not match the device type.

**Possible causes**

The input key type or device type is invalid.

**Solution**

Change the key-device type combination to a valid one.

#### 1030300001 System Service Error

**Message**

System service error.

**Description**

System service error.

**Possible causes**

1. IPC failed.
2. Failed to obtain or set a system parameter.
3. Failed to identify the USB flash drive or its data volume.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1030300002 Parameter Error

**Message**

Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.

**Description**

Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed.

**Possible causes**

1. Mandatory parameters are left unspecified.
2. The parameter type is incorrect.
3. Parameter verification failed.

**Solution**

1. Ensure that mandatory parameters are specified.
2. Ensure that the parameter type is correct.
3. Ensure that the parameter value passes the verification.

#### 1030300003 Failed to Bind the Loop Device

**Message**

Failed to bind the loop device.

**Description**

Failed to bind the loop device.

**Possible causes**

1. The loop device resources are insufficient.
2. The bind operation performed by the kernel failed.

**Solution**

1. Check whether all loop devices in the system are occupied.
2. Restart the device and try again.

#### 1030300004 Failed to Create the dm-crypt Volume

**Message**

Failed to create the dm-crypt volume.

**Description**

Failed to create the dm-crypt volume.

**Possible causes**

1. The key file path is invalid or the key content is incorrect.
2. The encryption algorithm does not match the key length.
3. The dm-crypt kernel module is abnormal.

**Solution**

1. Verify that the key file path is correct and the file is readable.
2. Verify that the encryption algorithm matches the key length.
3. Restart the device and try again.

#### 1030300005 Failed to Mount the Volume

**Message**

Failed to mount the volume.

**Description**

Failed to mount the volume.

**Possible causes**

1. The file system format is not supported.
2. The mount point is occupied.
3. The mount operation performed by the kernel failed.

**Solution**

1. Verify that the file system format of the volume is supported.
2. Verify that the mount point is not occupied.
3. Restart the device and try again.

#### 1030300006 Failed to Unmount the Volume

**Message**

Failed to unmount the volume.

**Description**

Failed to unmount the volume.

**Possible causes**

1. The volume is being used by another process.
2. The unmount operation performed by the kernel failed.

**Solution**

1. Check whether the volume is being used by another process. If so, stop the process and try again.
2. Restart the device and try again.

#### 1030300007 Failed to Destroy the dm-crypt Volume

**Message**

Failed to destroy the dm-crypt volume.

**Description**

Failed to destroy the dm-crypt volume.

**Possible causes**

1. The block device is still occupied.
2. The operation performed by the kernel failed.

**Solution**

Restart the device and try again.

#### 1030300008 Failed to Unbind the Loop Device

**Message**

Failed to unbind the loop device.

**Description**

Failed to unbind the loop device.

**Possible causes**

1. The loop device is still occupied.
2. The unbind operation performed by the kernel failed.

**Solution**

1. Check whether the file system associated with the loop device is still mounted. If so, unmount the file system and try again.
2. Restart the device and try again.

#### 1030300009 Target Disk Not Found

**Message**

Disk not found.

**Description**

The target disk is not found.

**Possible causes**

1. Incorrect query parameter.
2. System service error.

**Solution**

1. Ensure that the input disk device information is correct.
2. Restart the device and try again.

#### 1030300010 Failed to Obtain the Disk List

**Message**

Failed to get the disk list from the disk manager service.

**Description**

Failed to obtain the disk list.

**Possible causes**

1. Incorrect query parameter.
2. System service error.

**Solution**

1. Verify that the input parameter is correct.
2. Restart the device and try again.

#### 1030300011 Failed to Obtain the Volume List

**Message**

Failed to get the volume list from the disk manager service.

**Description**

Failed to obtain the volume list.

**Possible causes**

1. Incorrect query parameter.
2. System service error.

**Solution**

1. Restart the device and try again.
2. [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1030300012 Target Volume Not Found

**Message**

Volume not found.

**Description**

The target volume is not found.

**Possible causes**

1. Incorrect query parameter.
2. The disk device information does not match the actual device. As a result, the corresponding volume is not found.

**Solution**

1. Ensure that the target volume has been correctly mounted.
2. Ensure that the input disk device information is correct.

#### 1030300013 Volume Already Mounted

**Message**

The volume is already mounted.

**Description**

The volume has already been mounted.

**Possible causes**

The target volume has already been mounted and does not require repeated mounting.

**Solution**

The mounting is successful. Stop repeated mounting.
