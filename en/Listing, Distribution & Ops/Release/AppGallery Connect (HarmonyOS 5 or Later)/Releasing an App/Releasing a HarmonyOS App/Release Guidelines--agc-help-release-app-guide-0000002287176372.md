---
title: "Release Guidelines"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-guide-0000002287176372
fileName: agc-help-release-app-guide-0000002287176372
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2025-08-08 01:48:03"
---
# Release Guidelines

To provide users with a good, secure, and reliable experience, we will review all the information you submit before your app is officially released on AppGallery. Learn about the release requirements and the information you need to provide to ensure a smooth release review.

- Preparing materials based on the release rules
  Before submitting your app for review, you need to learn about the release rules and requirements, perform a self-check on the release package accordingly, and prepare necessary materials in advance. For details, please refer to [Making Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-prepare-0000002306311921).
- Uploading your package
  Upload the release package to AppGallery Connect in advance so that you can select the corresponding version for release. AppGallery Connect will perform a basic validity check on your package when it is uploaded. If the upload fails, resolve the issue based on the report or error code in advance. For details, please refer to [Uploading Your Package](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368).
- Configuring device types for app distribution
  You can specify types of devices (for example, mobile phones and tablets) that your app will be distributed to. By default, the device types selected during app creation will be used. You only need to submit your app for release just once, and users can access it across multiple types of devices. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112).
- Configuring localized app information
  If your app needs to be distributed to countries/regions with different languages, you need to configure its information for each language. Without such configuration, users in these countries/regions will only view the information in the default language.
  For example, if you set Simplified Chinese as the default language and configure localized information only in Simplified Chinese, the information will be displayed in Simplified Chinese in all countries/regions where your app is released. If you have also configured localized information in English, users who set the language to English will see the information in English. In countries/regions where English is supported but Chinese is not, the information will be displayed in English.
  For details about how to configure the app name, icon, introduction, features, and assets, please refer to [Configuring Localized Information (App Name and Icon)](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-nameicon-0000002306265009) and [Configuring Localized Information (Introduction, Features, and Assets)](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-intro-0000002313477961).
- [Configuring an app category and tags](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-class-tag-0000002271695234)
  Users can find an app they want based on the category displayed on AppGallery. The category that you set will impact your app's exposure.
- [Configuring your service information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devinfo-0000002306311925)
  You can provide your developer information to users, so they can contact you for feedback and consultation.
- [Selecting a package to be released](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-choose-pkg-0000002278981434)
  After uploading packages and passing the basic validity check, you can select a package to be released from the uploaded ones.
- [Configuring release countries/regions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-area-0000002313510997)
  After your app is released in the target countries/regions, users in these countries/regions can find and obtain your app.
- [Configuring in-app purchase items and in-app products](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-goods-0000002278981442)
  If your app involves payments, you can configure multiple in-app purchase items available to users.
  Digital products are classified into consumables, non-consumables, auto-renewable subscriptions, and non-renewing subscriptions. To add a new type of digital product to your app, you need to include it in a version update.
- Configuring content rating
  Content rating specifies the age group that your app is suitable for. Age rating is a key attribute of your app, shown on the app details page of AppGallery. It helps users identify age-appropriate apps.
  AppGallery Connect provides a questionnaire that you need to complete. Based on the questionnaire, an age rating result will be generated. For details, please refer to [Configuring Content Rating](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-rating-0000002313511005).
- Configuring privacy information
  - Privacy description: If AppGallery Connect detects that your app involves using sensitive or restricted permissions, you must describe the reason and scenario for using these permissions. For details, please refer to Configuring a Privacy Description.
  - Privacy statement: You need to provide a website where the privacy policy is declared, so that users can learn how their data is collected and used. This website may be your own, or you can create one using the privacy statement hosting service of AppGallery Connect. For details, please refer to Configuring a Privacy Statement.
  - Privacy tags: Displayed on the app details page, these tags help users understand how their personal data is used beforehand. This information is required only for HarmonyOS apps that support mobile phones, tablets, PCs/2-in-1 devices, or Vision products.
- [Configuring copyright information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-copyright-0000002278981450)
  Provide the required qualification documents according to laws and regulations. Non-standard qualification documents may affect your app's release progress.
- [Configuring information for the reviewer](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-reviewinfo-0000002320780365)
  If your app requires user authentication, provide a test account, so Huawei reviewers can test related functions using the account.
- [Setting the release time](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-review-time-0000002293233458)
  You can choose to release your app immediately after it passes the review or at a specific time.
  If you have set a release time but want to release the app at a time earlier than the specified time, you can manually release it.
- [Submitting the app for review](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-submit-0000002286180890)
  After configuring the app information and version information, submit the app for release review. You can go to the **Version information** page to view the review status. If the app is rejected, modify it based on the review report.
