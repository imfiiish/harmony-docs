---
title: "Applying for Formal Scopes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-verification-as
fileName: health-verification-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development"
updated: "2026-11-19 02:50:29"
---
# Applying for Formal Scopes

The test scopes granted after you [apply for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as) limit the number of users to 100. After the app development is complete, remove the restriction on the number of users by submitting a verification application to obtain formal scopes before releasing the app. Once approved, your app can be put into large-scale commercial use.

#### Applying for Verification

1. Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), access **Console**, choose **App services**, and click **Health Service Kit**. If the **Health Service Kit** card is not found, click **Customize console** in the upper right corner to add it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/WsuuTU8sQ4iOWDfMNibvQg/en-us_image_0000002816146911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B70DC7F8B8E7AB4DF770070E2BD3816A9CE87982ED3AC1F38CC0878AF818F29)
2. Click **Get verified**, select the target scopes, and submit the materials for review, which takes about 15 workdays.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/yHUk3bp_T9OFJ5DLze2PjQ/en-us_image_0000002787187386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D209309564086B94F741EEBE6A8690B591E37698B1F8FBFC8D597DE7391B06E)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/UsjM7kWiTgGSQ9iytusEWA/en-us_image_0000002787027440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=49CC2DEB8AF01E9441643BE5F6A241D15F488ACF2B2EF4D42C6ACA801D5A3D6B)
  We will notify you of the verification result (either of the following) via email.
  1. Verification successful: Your app can now integrate Health Service Kit.
  2. Verification rejected: We will notify you of the rejection reason via email. (You can also check the verification status on the Health Service Kit card on HUAWEI Developers.) Please modify your application as instructed and then submit it. It takes also about 15 workdays for us to review your new application. If you have any other questions, please go to intelligent assistant for consultation.
  After the application is approved, the scopes you have applied for will take effect in 24 hours.

#### FAQs About Applications Being Rejected

The following lists typical FAQs about applications being rejected. Please read the following content before your application. If you have submitted an application and the application is rejected, modify the application materials by referring to the following solutions and submit them again.

- Fill the self-check results correctly in the checklist. The proof materials for each scenario in the app release checklist you submit must comply with the standards in the checklist. Note that the video demonstrating the handling process in the corresponding scenario must be complete.
- Check your materials carefully before submitting them, in case that your application is rejected.
- Once your application is submitted for review, the app status changes to "to be verified". Any suggestions on revising the materials will be sent to you via [hihealth@huawei.com](mailto:hihealth@huawei.com). You can click **Update** to upload the latest materials and reply to the email for us to review the latest materials.

#### No Video Showing the Privacy Statement or Incorrect Content in Privacy Statement

- Requirements:
  In the video, you should show the process of accessing the privacy statement in the app, with the corporation name and app name correctly displayed on the screen.
- Common problems:
  1. No video is provided showing the privacy statement.
  2. Incorrect content in privacy statement: The corporation name and app name displayed on the screen are different from those used for verification.
  3. The actual app name, app name in the privacy statement, and app name used for verification are inconsistent.
- Solution:
  1. Provide a video showing the privacy statement.
  2. In the privacy statement, clarify the relationship between the actual app name, app name in the privacy statement, and app name used for verification (corporation name included; case-sensitive); or provide official documents, official emails, company seals, and other formal materials.

#### Incorrect Use of the Huawei Health Logo and Text

- Requirements:
  Use the text "HUAWEI Health" if your app needs to display Huawei-related text.
- Common problems:
  1. Text like "Huawei Switch", "Huawei Health Data", "HUAWEI Health Service Kit", "Huawei Health Platform", or "Huawei band" is displayed at the entry or in the prompt messages.
  2. The brand icon in use is not of the latest version, or Huawei icons are incorrectly used.
- Solution:
  1. Use "HUAWEI Health" in the text.
  2. Use the [HUAWEI Health logo](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-logo-usage-regulations-as) in the app.

#### Inconsistent Scopes and Icon on the Authorization Screen

- Requirements:
  When users open the app for the first time, the authorization screen displayed should list the scopes you have selected for verification, and display the app icon properly.
- Common problems:
  1. The scope list displayed on the authorization screen is inconsistent with the scopes selected for verification (all verified scopes and the scopes that have been verified this time).
  2. The app icon is missing on the authorization screen, or the app icon in use is inconsistent with the one used for applying for verification on the platform.
- Solution:
  Check whether the test scopes selected for commercial use match your app scopes. (Do not display the test scopes that are not ready for commercial use on the authorization screen.)
  You can change the app name or icon in either of the following ways:
  Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, find the target app, and edit the app name and upload the app icon in app information.
  Visit the platform, go to **App services** > **Development** > **HUAWEI ID**, find the target app, and modify the app icon in app information.

#### Authorization Cancellation Not Integrated

- Requirements:
  Allow users to cancel the authorization granted to your app.
- Solution:
  Integrate the authorization cancellation feature by referring to [Managing User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-add-permissions-as).

#### Services Being Unavailable Before Users Grant All Scopes/Lack of Insufficient Authorization Prompt

- Requirements:
  1. Granting only a part of the scopes should not affect users' ability of using the app. Users should be able to use basic app features when they grant only a part of the data scopes.
  2. If the authorization is insufficient, a message should be displayed, or users should be instructed to re-authorize.
- Common problems:
  1. The app can be used only after the user grants all scopes.
  2. The app does not display a message indicating that the authorization is insufficient or instruct the user to re-authorize.
- Solution:
  1. Provide reasonable explanations or legal basis if some features are accessible only after all data scopes are authorized.
  Example of reasonable explanations: The calculation of stress models depends on data types including heart rate, steps, weight, and sleep. In this case, the stress model calculation feature is accessible only after all of the required data scopes are authorized.
  Example of legal basis: Provide evidence of the local law not prohibiting the practice that "apps are not accessible to users unless all data scopes are authorized".
  1. If the authorization is insufficient, a message should be displayed, or users should be instructed to re-authorize.

#### No/Incomplete/Incorrect Proof Materials

- Requirements:
  Correctly and completely fill in the self-check result in the App Release Checklist, and provide proof materials based on the scenario description and acceptance criteria.
- Common problems:
  1. You have developed a web app that does not provide the manual data synchronization feature, or you do not provide proof materials for such feature.
  2. Your app involves the subscription mechanism, but no proof is provided.
  3. A simplified user operation manual is not available.
  4. The scenario in the proof video is inconsistent with the scenario described in the check item.
  5. The proof video does not contain all of the elements specified in the acceptance criteria of the corresponding check item.
  6. No material is provided proving the data consistency between the data types in use in your app and those in the Huawei Health app, or the proof images show that the data is not consistent.
- Solution:
  1. Carefully read the scenario description and acceptance criteria in App Release Checklist and provide proof materials as required.
  2. For check item 4.1 Accuracy of all data types applied by the app in the table, if your app needs to obtain data from the Huawei Health app, provide evidence to prove the consistency between each type of data applied for and the data in the Huawei Health app in the corresponding sheet. (If your app obtains the data for further algorithm-based analysis, provide the calculation formula or algorithm, and give an example.)
  3. If your app uses on-cloud APIs, provide an entry for users to manually synchronize data and provide proof that the manual synchronization feature works properly.
  4. If your app uses the subscription notification mechanism provided by the Health Service Kit cloud to detect user data changes, provide materials of proof that your app obtains the latest data in real time after the Huawei Health app data changes.
  5. Provide a simplified user operation manual for the app based on the reference template in the App Release Checklist.

#### Confusion of Proof Scenarios

- Requirements:
  The proof materials you provide must be consistent with the scenario description of each check item.
- Common problems:
  Proof materials for check item 3.3 Troubleshooting in case of authorization failure are confused with those for other scenarios.
- Solution:
  For check item 3.3 Troubleshooting in case of authorization failure, cancel the authorization as follows:
  Method 1: On your phone, go to SettingsHUAWEI IDAccount securityApps using my HUAWEI ID. Select the app for which you want to cancel the authorization, and then cancel the authorization.
  Method 2: Open the Huawei Health app, go to MePrivacy managementUSER DATA MANAGEMENTData sharing and authorization. Select the app for which you want to cancel the authorization, and then cancel the authorization.
