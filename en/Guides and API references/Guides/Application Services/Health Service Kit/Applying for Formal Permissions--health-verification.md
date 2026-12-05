---
title: "Applying for Formal Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-verification
fileName: health-verification
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit"
updated: "2026-12-02 11:48:20"
---
# Applying for Formal Permissions

After [applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply), the permissions granted upon approval are test permissions, which are limited to 100 users. To remove this user limit, please submit a verification request after completing app development and before releasing the app, following the steps below to obtain formal permissions. Once approved, your app will be eligible for large-scale commercial use.

#### Applying for Verification

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and click **Development and services**.
2. Select your target project from the project list. In the app list, select the app for which you want to apply for Health Service Kit.
3. Go to **Project settings** > **Manage open capabilities**, and click **Manage** next to **Health Service Kit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/i3pcVSqkT8m7yxYNID1FxQ/en-us_image_0000002800110384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=C423C13A3894A3819F2A92B70770BC477856BA58AF26B372E88891D1185A65D4)
4. Click **Get verified**, select the target permissions, and submit the materials for review, which takes about 15 working days.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/lr7mBkqlR4e2T4ADa0Y1Kg/en-us_image_0000002828550285.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=40C31FCB5795CB061870EDCC689E8A8F6428053F2A7EC23BF936C5A9100BD4F1)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/9xDAfK2FS06S1FOfhJwfvw/en-us_image_0000002828670215.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1227A1926F78CB6A0DD06E1ADF0AB08421FDBF0F9E16C7966AA5EC991CA7737)
  We will notify you of the verification result (either of the following) via email.
  1. Verification successful: Your app can now integrate Health Service Kit.
  2. Verification rejected: We will notify you of the rejection reason via email. (You can also check the verification status on the Health Service Kit card on HUAWEI Developers.) Please modify your request as instructed and then resubmit it. The review of your resubmission also takes about 15 working days. If you have any other questions, please contact the intelligent assistant.
  After the request is approved, the permissions you have applied for will take effect in 24 hours.

#### Common Issues That Lead to Request Rejection

The following are common issues that may lead to request rejection. Please review them before submitting your request to avoid similar issues in your materials. If you have already submitted a request and it is rejected, you may refer to the solutions below to revise your materials and resubmit your request.

- The self-check results in the app release checklist are mandatory. Please complete them accurately. The proof materials for each scenario in the app release checklist must comply with the standards specified in the checklist. Please ensure that the video demonstrating the handling process for the corresponding scenario is complete.
- If the submitted proof materials do not meet the requirements, the review progress may be affected. Please carefully check the materials before uploading them.
- Once your request is submitted for review, the app status changes to pending verification. Any suggestions on revising the materials will be sent to you via **[hihealth@huawei.com](mailto:hihealth@huawei.com)**. You can click **Update** to upload the latest materials and reply to the email for us to review the latest materials.

#### Missing Privacy Statement Video or Inaccurate Privacy Statement Content

- Requirement:
  The proof video must show the process of opening the Privacy Statement in the app, and the company name and app name displayed must be accurate.
- Common issues:
  1. No video showing the Privacy Statement has been provided.
  2. The content of the Privacy Statement is incorrect because the company name and app name displayed on the page differ from those used for verification.
  3. The actual app name, the app name in the Privacy Statement, and the app name used for verification are inconsistent.
- Solution:
  1. Provide a video showing the Privacy Statement.
  2. In the Privacy Statement, you must clearly explain the relationship among the actual app name, the app name in the Privacy Statement, and the app name used for verification (including the company name, and ensuring correct capitalization). Alternatively, you can provide formal supporting materials such as official documents, official emails, or company-stamped statements.

#### Incorrect Use of the HUAWEI Health Logo and Text

- Requirement:
  Use the text "HUAWEI Health" if your app needs to display Huawei-related text.
- Common issues:
  1. Text like "Huawei Switch", "Huawei Health Data", "HUAWEI Health Service Kit", "Huawei Health Platform", or "Huawei band" is displayed at the entry or in the prompt messages.
  2. The brand logo in use is not of the latest version, or the HUAWEI logo is incorrectly used.
- Solution:
  1. Use "HUAWEI Health" in the text.
  2. Use the [HUAWEI Health logo](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-logo-usage-regulations) consistently in the app.

#### Inconsistent Permissions and Icons on the Authorization Page

- Requirement:
  When the app is opened for the first time, the permission list displayed on the authorization page must be the same as the permissions selected for verification, and the app icon must be displayed correctly.
- Common issues:
  1. The permissions displayed on the authorization page are inconsistent with the permissions selected for verification, including previously approved permissions and those submitted in the current request.
  2. The app icon is missing on the authorization page, or the app icon displayed in the app is inconsistent with the app icon used in the verification request.
- Solution:
  Check whether the commercial test permissions selected in the current verification request align with the permissions used in your app. Test permissions that are not yet intended for commercial use must not be displayed on the authorization page.
  You can change the app name or icon in either of the following ways:
  Go to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myApp), click **Apps and atomic services**, find the target app, and edit the app name and upload the app icon in app information.
  Go to HUAWEI Developers, click **Console**, go to **App services** > **Development** > **HUAWEI ID**, find the target app, and modify the app icon in app information.

#### Authorization Revocation Feature Not Integrated

- Requirement:
  Your app must provide users with the ability to revoke authorization.
- Solution:
  Integrate the authorization revocation feature by referring to [Managing User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-add-permissions).

#### Requiring Full Authorization to Use Services/Lack of an Insufficient Authorization Prompt

- Requirement:
  1. Users must not be forced to grant all permissions in order to use the app's basic functions. Insufficient authorization should only affect the specific features that rely on the ungranted permissions, and users must be able to use the basic functions even if they choose to authorize only part of the data permissions.
  2. When the app lacks required permissions, it must provide a clear prompt or guide users to re-authorize the necessary permissions.
- Common issues:
  1. The app requires users to grant all permissions before they can use the service.
  2. The app does not provide a prompt for insufficient authorization or does not guide users to re-authorize the required permissions.
- Solution:
  1. If certain app features require all data permissions to be granted, you must provide a reasonable explanation or a valid legal basis.
  Example of a reasonable explanation: A stress calculation model requires heart rate, step count, body weight, and sleep data for calculation. In this case, all of these data permissions must be granted for the stress calculation feature.
  Legal basis: Provide evidence that applicable local laws do not prohibit requiring full data permission authorization to use the app.
  1. When the app lacks required permissions, it must provide a clear prompt or guide users to re-authorize the necessary permissions.

#### Missing, Incomplete, or Incorrect Proof Materials

- Requirement:
  You must correctly and completely fill in the self-check result in the app release checklist and provide proof materials based on the scenario description and acceptance criteria. You can obtain the app release checklist from the **sample** provided on the verification information submission page.
- Common issues:
  1. The server-side app has not implemented the manual data synchronization feature or has not provided the required proof materials.
  2. The app uses a subscription mechanism but no corresponding proof materials have been provided.
  3. A simplified user operation manual has not been provided.
  4. The recorded proof video does not match the scenario of the corresponding check item.
  5. The proof video does not include all required elements specified in the acceptance criteria for the corresponding check item.
  6. No comparison materials were provided to demonstrate the data consistency between the data types used in your app and those displayed in the HUAWEI Health app, or the proof images show data inconsistencies.
- Solution:
  1. Carefully read the scenario description and acceptance criteria in the app release checklist and provide proof materials as required.
  2. For check item **4.1 Accuracy of all data types applied for by the app**, if your app obtains data from the HUAWEI Health app, provide comparison materials demonstrating the data consistency between each data type you applied for and the corresponding data displayed in the HUAWEI Health app. (If your app obtains the data for further algorithm-based analysis, provide the calculation formula or algorithm, and give an example.)
  3. If your app uses cloud-side APIs, provide an accessible entry for manual data synchronization and submit proof materials demonstrating that the manual synchronization feature functions properly.
  4. If your app uses the subscription notification mechanism provided by the cloud-side Health Service Kit to detect changes in user data, provide proof materials demonstrating that your app retrieves the latest data in real time after the data in the HUAWEI Health app is updated.
  5. Provide a simplified user operation manual for your app based on the reference template in the app release checklist.

#### Confusion in Proof Material Scenarios

- Requirement:
  The proof materials you provide must match the scenario descriptions of each check item.
- Common issues:
  The proof materials you provided for check item 3.3 "Troubleshooting in case of authorization failure" are mixed up with materials for other scenarios.
- Solution:
  For check item 3.3 "Troubleshooting in case of authorization failure", cancel the user's authorization to the HUAWEI ID as follows:
  Method 1: On your phone, go to **Settings** > **HUAWEI ID** > **Account security** > **Apps using my HUAWEI ID**. Select the app for which you want to cancel the authorization, and then cancel the authorization.
  Method 2: Open the HUAWEI Health app, and go to **Me** > **Settings** > **Data & privacy** > **Manage health & fitness data** > **Data sharing and authorization**. Select the app for which you want to cancel the authorization, and then cancel the authorization.
