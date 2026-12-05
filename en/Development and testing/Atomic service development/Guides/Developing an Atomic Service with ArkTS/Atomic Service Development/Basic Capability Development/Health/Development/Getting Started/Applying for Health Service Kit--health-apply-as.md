---
title: "Applying for Health Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as
fileName: health-apply-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Getting Started"
updated: "2026-11-19 02:50:31"
---
# Applying for Health Service Kit

Before applying for Health Service Kit, set up the development environment and complete basic preparations such as [creating a project](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-project-0000002242804048), [creating an atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706), and [adding a public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation#section53459230820), by referring to [Preparing for Atomic Service Development](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation). Then proceed with the following development steps.

1. Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en) and click **Console**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/nuHuu5LyTi6DZHSqdaaezQ/en-us_image_0000002787187380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=539E8C77FA94F9048A6D9CC74BC78C5DD4BDD913D3590E04600314A5B11BD58D)
  If you have not registered a HUAWEI ID, register one and complete identity verification by referring to [HUAWEI ID Registration](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [Identity Verification](https://developer.huawei.com/consumer/en/doc/start/atpopb-0000001062836624). You can register either as an individual developer or an enterprise developer.
2. From the **App services** tab, click **Health Service Kit**. If the **Health Service Kit** card is not found, click **Customize console** in the upper right corner to add it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/GajWTpC5R0ic0kgQTbLCsw/en-us_image_0000002787027434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=C19FE4626D2D93DD1D6933315FDB7C7A673E5C5953D9D8F28A4D0E58556C39C8)
  Currently, member accounts under a team account cannot independently use Health Service Kit. For details, please refer to [Team Account](https://developer.huawei.com/consumer/en/doc/start/team-account-guides-0000001053785552).
3. Click **Apply for Health Service Kit**, agree to the agreement, and the screen for data scope application will be displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/NSs7Dr1JRwaT6XA8ONLilg/en-us_image_0000002816266829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=C57747F8245BFB41C7E70DF35ACA471E4BCC2B21BC7F426F8EAEEAC7E40699DE)
4. Set **Product Type** to **HarmonyOS App**, fill in the application information, and select the scopes required for your app.
  - When adding Health Service Kit, comply with the least privilege principle. The data access scopes must be consistent with the business. Do not apply for any scope that is beyond the business range or is not yet needed.
  - After the related app or service is released, Huawei will conduct random checks on the use of scopes. The checks include but are not limited to spot checks on released apps, monitoring of API calling, and inspection by assigned specialists. You can learn about the check criteria and how the check results are handled by referring to the agreement you have signed before applying for Health Service Kit.
  - For details about the OAuth scopes corresponding to data types, please refer to [Scope Description](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-permission-description-as).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/E7t5ccHjQzq3f_NFDiF1MQ/en-us_image_0000002816146907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BE5659AA297AE6A1EE093FF01422420FB9A2C53A2BB85D15EFA2F5CE73A4EB2)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/4mZZL4QkRVKEMtHxi439lg/en-us_image_0000002787187382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A659C7B9427CF611436ADB75AAE888CECB4FA2B4F59F84A514A7F08CE768EA1)
5. To ensure user privacy and data security, Health Service Kit requires that you provide related materials and information to ensure that the data scopes requested by your app are reasonable.
  Please read [Common Issues That Lead to Request Rejection](#common-issues-that-lead-to-request-rejection) before submitting materials for application to avoid similar problems in your materials.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/eYdEpLaiTCOtKRz8M5AR3g/en-us_image_0000002787027436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B95851CFA035A2D01B4032D9BCAD6763324BB4AABE30205EA83DF6E756191D)
6. Apply for the test scopes.
  Your application needs to be manually reviewed, under a process that takes about 15 workdays. You will be notified of the review result via email.
  - Application will fail if the submitted materials do not meet the requirements. Update your materials based on the rejection reason in the email and submit the application again. It takes also about 15 workdays for us to review your new application. If you have any other questions, please go to [intelligent assistant](https://developer.huawei.com/consumer/en/customerService/#/bot-dev-top/faq-top/faq-talk-top) for consultation.
  - Once the application is approved, your app is granted the test scopes and can call the corresponding API to obtain the Health Service Kit data for testing and development.
    - Due to data caching, perform the test 24 hours after the test scopes are granted.
    - The approval at this stage is only for development and testing purposes. There is also a limit on the number of users during the current test phase: only the first 100 users can use the Health Service Kit service in your app. To remove the limit on the number of users, submit a verification application by referring to [Applying for Verification](https://developer.huawei.com/consumer/en/doc/HMSCore-Guides/verification-0000001211587947) after the developed app is tested and verified.
    - After the test scopes are granted, complete the verification by referring to [Applying for Verification](https://developer.huawei.com/consumer/en/doc/HMSCore-Guides/verification-0000001211587947) within half a year. Otherwise, the scopes will be revoked.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/NeX-BTc5QaWKXgIpX7RZRA/en-us_image_0000002816266831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=D78257D8C7D3D1B8D1EF7D66C6AD9A837C123BEF7030846037A0C92D3364B615)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/vWpT5jWYTU-T3OiHFzR-FQ/en-us_image_0000002816146909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=04FE15968522AE889F2027598E02732331CA22A54C9681A0C68E9B1E3A562441)
7. Manage scopes.
  If your app services change, click **Manage** to update the scopes accordingly and submit the application again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/rU7qOCetQAiJKIHRpQqIhA/en-us_image_0000002787187384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=16DA417DD12F2C1905FCA475EDC1BB01E21D6333FF3CDD6C42781A1F48A382A2)

#### Common Issues That Lead to Request Rejection

The following lists typical FAQs about applications being rejected. Please read the following content before submitting your application. If you have submitted an application and the application is rejected, modify the application materials by referring to the following solutions and submit them again.

#### Lack of Scopes

Requirement: Each read/write scope you apply for must be specified in the application materials.

Solution: Ensure that each of the scope you apply for is specified in Sheet 1 and Sheet 2.

For any changes in the usage scenarios of the data read/write scopes you have applied for, update the application material before applying for verification.

#### Incorrect Icon Usage

Requirement: The usage of icons must comply with [Specifications for Using Logos](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-logo-usage-regulations-as).

Solution: Ensure that you present the Huawei Health logo in scenarios described in the application materials you have submitted in compliance with [Specifications for Using Logos](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-logo-usage-regulations-as).

#### Mandatory Content Missing

Requirement: Complete all of the sheets in the application material.

Solution: Complete the sheets left empty in the application material. Particularly, the Enterprise Introduction sheet is mandatory for enterprise developers. If you are an individual developer, complete the Developer Info sheet and specify your institute or university in the sheet.

#### Enterprise Qualification Not Meeting the Requirements

If you have any questions about the qualification requirements, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) or send an email to mailto:[hihealth@huawei.com](mailto:hihealth@huawei.com).

Specify the following in your email or ticket: developer site, country/region where users reside, introduction to the enterprise and project scenarios, and contact information of the project owner.

#### Individual Qualification Not Meeting the Requirements

Requirements: For individual developers, if your app has not been released on AppGallery, or the app is not a mobile app, Health Service Kit data will not be open to your app. You can apply for accessing user data with the basic openness level, if you do not have any adverse credit records. User data with the advanced openness level is currently not open to individual developers. For details about the data openness levels, please refer to [Data Openness](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-data-overview-as).

Solution: Release your mobile app on AppGallery, or re-register as an enterprise developer to apply for Health Service Kit. When applying for Health Service Kit, select only the user data with the basic openness level.

If the issue persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) for assistance.

1. Sign in to the [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) page and select **HMS Core**.
2. Select **Health Service Kit**.
3. Describe the question and click **Submit**.

After you submit a question, we will get back to you within one to two workdays. We may need you to get the questions further clarified, so please pay attention to the progress and reply in a timely manner.
