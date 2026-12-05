---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq
fileName: account-guide-atomic-faq
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account"
updated: "2026-11-19 02:50:23"
---
# FAQs

#### 1001500001 Fingerprint Certificate Verification Failure

**Problem**

Error code 1001500001 is reported upon an API call, indicating a failed fingerprint certificate verification.

**Possible Causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the atomic service is not configured or is incorrectly configured.
3. You have not configured a new release certificate fingerprint after replacing the certificate.
4. The public key fingerprint has not taken effect after you have added the fingerprint certificate.
5. The atomic service package signed with a debug certificate is installed, followed by the installation of the same version signed with a release certificate, or vice versa.
6. If the version of the HarmonyOS running the atomic service is earlier than HarmonyOS 6.0.0(20), the automatic signing mode is used.
7. The release certificate signature package is used to call the API in the emulator.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/Axb9vHttTj-x1Ml42OHVnA/en-us_image_0000002816266863.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE20D70C7EAE2D5B816D12B2CBE7CC49C52F3B68F26E6BECF613BC36105D49A3)
2. Ensure that the fingerprint certificate of the atomic service is correctly configured in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/AF2ahsp_RTumtJXL42wJAA/en-us_image_0000002816266851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=69607EA24FEE2DCFDBDCA8776DC90EF8C31DD8AAD80B531ED39D015AB9BEE840)
3. After the certificate is replaced, reconfigure the new certificate fingerprint.
4. Wait 10 minutes after configuring the public key fingerprint, and then update **versionCode** in **app.json5** under your project to make the public key fingerprint take effect. The following figures show how to change the value of **versionCode**.
5. After the debug certificate is replaced with the release certificate or vice versa, the atomic service version number needs to be updated (by changing the value of **versionCode** in the project's **app.json5** file). The following figures show how to change the value of **versionCode**.
  **Figure 1** Before modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/mlSR1qKRRSuFkt6KoDIOPw/en-us_image_0000002816266849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C226011E3AF91CFB5DD2835B8D4436599F1F060E73F4CDAD158677F8FC58748)
  **Figure 2** After modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/2-DYJE_OSNKbbCRolO-ahA/en-us_image_0000002816146927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E0EE8A94B7EFB29D952DC0A0677C0AF3D24239D4B2E9770B124E0C56DA7F897)
6. If the version of the HarmonyOS running the atomic service is earlier than HarmonyOS 6.0.0(20), use the manual signing mode. For details, see [Configuring Signatures and Fingerprints](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints).
7. The debug certificate signature package is used to call the API in the emulator.

#### 1001502014 Necessary Scopes or Permissions Not Requested

**Problem**

Error code 1001502014 is reported upon an API call, indicating that the app does not have the required scopes or permissions.

**Possible Causes**

1. You have not requested the necessary scope.
2. Once your requested scope is approved, it will take effect within 25 hours.

**Solution**

1. Apply for the required scope. For details, see [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-permissions).
2. After a scope request is approved, you can change the value of **versionCode** in **app.json5** of your project to validate the scope.
  **Figure 3** Before modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/MyjlwSkUQJ6-afzqlBSMMw/en-us_image_0000002816266849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5D70CD4E0C26523845C42EADA4BCC375C43A29A92E6F03E215F1BCD8ADFE26D)
  **Figure 4** After modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/QT1Gn03PSuCtHVXvHHWWMg/en-us_image_0000002816146927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E07AC73F26D0818B3924F9D14E6FB95413A83886316E2B784894D14A27FFF7A)

#### 401 Necessary Scopes or Permissions Not Requested

**Problem**

Error code 401 is reported upon an API call, indicating a parameter check failure.

**Possible Causes**

1. A mandatory parameter is not passed.
2. Incorrect parameter type. (Type Error)
3. Incorrect number of parameters. (Argument Count Error)
4. Null is passed to a parameter that requires a value. (Null Argument Error)
5. Incorrect parameter format. (Format Error)
6. The parameter value is out of the valid range. (Value Range Error)
7. The **client_id** parameter is incorrectly set.
8. If the version of the HarmonyOS running the atomic service is earlier than HarmonyOS 6.0.0(20), the automatic signing mode is used.

**Solution**

1. Ensure that the mandatory parameters are passed, the parameter types are correct, and the parameter values meet the requirements.
2. Check whether the value of **client_id** in the **module.json5** file of the module whose **module type** is **entry** is correct. For details, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id).
3. If the version of the HarmonyOS running the atomic service is earlier than HarmonyOS 6.0.0(20), use the manual signing mode. For details, see [Configuring Signatures and Fingerprints](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints).

#### Formats of OpenID and UnionID

**Length**

To reduce integration and migration costs, Account Kit adjusted the length limits for OpenID and UnionID on September 21, 2023.

- OpenID
  - For atomic services created at or after 23:00:00 on September 21, 2023, the OpenID will be fixed at 28 characters.
  - For those created before 23:00:00 on September 21, 2023, the OpenID can contain 1 to 256 characters.
- UnionID
  - For developers who registered at or after 23:00:00 on September 21, 2023, the UnionID will be fixed at 29 characters.
  - For those who registered before 23:00:00 on September 21, 2023, the UnionID can contain 1 to 92 characters.

**Unique Identifier**

1. When a developer account manages multiple atomic services, the OpenID returned for the same HUAWEI ID will be different for each atomic service, but the UnionID returned will be the same.
2. When a developer account manages multiple atomic services and these atomic services need to share user information from the same HUAWEI ID, UnionID can be used as the user identifier.

**Data Type**

Both OpenID and UnionID are character strings.

**Case Sensitivity**

OpenID and UnionID are case sensitive.

**Precautions During Actual Use**

When storing, querying, or comparing OpenIDs or UnionIDs, keep their original case.

#### What are the validity periods of access token and refresh token?

The validity period of an access token is 1 hour, and that of a refresh token is 180 days.

#### What are the length limits of access token and refresh token?

The lengths of access token and refresh token are related to the information encoded in the tokens. Currently, each of the two tokens contains a maximum of 1024 characters.

#### What Can I Do If the Mobile Number Fails to Be Obtained or the Obtained Mobile Number Is Empty?

If the mobile number in plaintext cannot be obtained, perform the following steps:

1. Check whether your atomic service already has the quick mobile number verification scope. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-permissions).
2. If the scope application is successful, make sure that the scope parameters are correctly set. For details about how to obtain the mobile number, please refer to [Atomic Service–Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber#atomic-serviceside-development).
3. If the mobile number still fails to be obtained after the API is called again, adjust the device's system time forward by 24 hours.

#### What can I do if USB debugging is unavailable after the youth mode is enabled?

When the youth mode is enabled, USB debugging on the device will be disabled. You can re-enable this function as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.

If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).

#### Upon Receiving a Notification That the Device's Youth Mode Is Enabled, What Actions Should the Atomic Service Take?

If the atomic service is running in the background, it can refresh its content when brought to the foreground. You should consider whether background tasks, such as audio or video playback, need to be interrupted to prevent minors from bypassing restrictions and continuing to access age-inappropriate content.

When the atomic service is actively in use (e.g., during content browsing or media playback), it should be designed to automatically return to its main screen and refresh the displayed content to align with the user's age-appropriate settings upon detecting that the device's youth mode is turned on. A timely refresh is crucial to prevent several potential issues: (1) Minors might inadvertently access content that is not suitable for their age group, bypassing the implemented content filters. (2) Adults could remain inadvertently locked in youth mode, unable to switch back to their regular user experience. The following is an example of the design for the refreshed youth-mode main screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/y3sCjSylRLiBPBCFQ1LTQg/en-us_image_0000002787187410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=F958A17B0BBC9D9ABB1F12D32B749E5765BDDD5B4F51469AE60E2DB5A7CF4D2A)

#### How Can User Data Be Shared Across Atomic Services from Different Developers?

Atomic services from different developers can use the GroupUnionID to associate user data and enable data sharing. The GroupUnionID is a unique identifier for a HUAWEI ID user in an account group within an entity. Once multiple developer accounts join the same account group, all atomic services under that group will receive the same GroupUnionID for the same user. The process for obtaining the GroupUnionID is as follows:

1. Developer accounts must join the same account group within an entity.
  Create an account group ([https://developer.huawei.com/consumer/en/doc/start/cag-0000001196524126](https://developer.huawei.com/consumer/en/doc/start/cag-0000001196524126)) and [add account members](https://developer.huawei.com/consumer/en/doc/start/aai-0000001265430513) to it.
2. Obtain the GroupUnionID.
  - For a new user, it can be obtained directly during sign-in. For detailed guidance, refer to [Obtaining the GroupUnionID Through the Authorization Code](https://developer.huawei.com/consumer/en/doc/harmonyos-references/account-api-get-groupunionid-code).
  - For users who have already obtained an OpenID or UnionID, GroupUnionIDs can be obtained in bulk. For detailed guidance, refer to [Obtaining the GroupUnionID Through an OpenID or UnionID](https://developer.huawei.com/consumer/en/doc/harmonyos-references/account-api-get-groupunionid).

GroupUnionID is a case-sensitive string with up to 64 characters. When storing, querying, or comparing the GroupUnionID, be sure to preserve its original casing.
