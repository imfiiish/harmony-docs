---
title: "Release Guidelines"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-guide-0000002293651514
fileName: agc-help-release-atomic-guide-0000002293651514
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2025-07-28 08:10:30"
---
# Release Guidelines

To provide users with a good, secure, and reliable experience, we will review all the information you submit before your atomic service is officially released on AppGallery. Learn about the release requirements and the information you need to provide to ensure a smooth release review.

- Preparing materials based on the release rules
  Before submitting your atomic service for review, you need to learn about the release rules and requirements, perform a self-check on the release package accordingly, and prepare necessary materials in advance. For details, please refer to [Making Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-prepare-0000002327610825).
- Uploading your package
  Upload the release package to AppGallery Connect in advance so that you can select the corresponding version for release. AppGallery Connect will perform a basic validity check on your package when it is uploaded. If the upload fails, resolve the issue based on the report or error code in advance. For details, please refer to [Uploading Your Package](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-upload-pkg-0000002293811142).
- Configuring device types for atomic service distribution
  You can specify types of devices (for example, mobile phones and tablets) that your atomic service will be distributed to. By default, the device types selected during atomic service creation will be used. You only need to submit your atomic service for release just once, and users can access it across multiple types of devices. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138).
- Configuring localized information for your atomic service
  If your atomic service needs to be distributed to countries/regions with different languages, you need to configure its information for each language. Without such configuration, users in these countries/regions will only view the information in the default language.
  For example, if you set Simplified Chinese as the default language and configure localized information only in Simplified Chinese, the information will be displayed in Simplified Chinese in all countries/regions where your atomic service is released. If you have also configured localized information in English, users who set the language to English will see the information in English. In countries/regions where English is supported but Chinese is not, the information will be displayed in English.
  For details about how to configure the atomic service name, icon, introduction, and features, please refer to [Configuring Localized Information (Atomic Service Name and Icon)](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-nameicon-0000002327731069) and [Configuring Localized Information (Introduction and Features)](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-intro-0000002327610833).
- [Configuring an atomic service category, tags, and qualifications](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-class-tag-0000002293651518)
  Users can find an atomic service they want based on the category displayed on AppGallery. The category that you set will impact your atomic service' exposure. In addition, according to relevant laws and regulations, you need to provide the required qualification materials when releasing your atomic service. The release progress will be delayed if the provided materials are non-compliant.
  - When distributing your atomic service to devices other than watches, you need to select a category and tags for your atomic service on the Category tags and qualifications page.
  - When distributing your atomic service only to watches, set a category on the App information page and upload the copyright proof documents on the Version information page.
- [Configuring your service information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-devinfo-0000002327610829)
  You can provide your developer information to users, so they can contact you for feedback and consultation.
- [Selecting a package to be released](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-choose-pkg-0000002327731073)
  After uploading packages and passing the basic validity check, you can select a package to be released from the uploaded ones.
- Configuring release countries/regions
  After your atomic service is released in the target countries/regions, users in these countries/regions can find and obtain your atomic service. Currently, atomic services can be released only in the Chinese mainland.
- [Configuring in-app purchase items and in-app products](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-goods-0000002327731077)
  If your atomic service involves payments, you can configure multiple purchase items available in your atomic service to users.
  Digital products are classified into consumables, non-consumables, auto-renewable subscriptions, and non-renewing subscriptions. To add a new type of digital product to your atomic service, you need to include it in a version update.
- Configuring content rating
  Content rating specifies the age group that your atomic service is suitable for. Age rating is a key attribute of your atomic service, shown on the atomic service details page of AppGallery. It helps users identify age-appropriate atomic services.
  AppGallery Connect provides a questionnaire that you need to complete. Based on the questionnaire, an age rating result will be generated. For details, please refer to [Configuring Content Rating](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-rating-0000002293651526).
- Configuring privacy information
  - Privacy description: If AppGallery Connect detects that your atomic service involves using sensitive or restricted permissions, you must describe the reason and scenario for using these permissions. For details, please refer to Configuring a Privacy Description.
  - Privacy statement: You need to provide a website where the privacy policy is declared, so that users can learn how their data is collected and used. You must use the privacy statement hosting service to generate a privacy statement for your atomic service. For details, please refer to Configuring a Privacy Statement.
- [Configuring information for the reviewer](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-reviewinfo-0000002293811154)
  If your atomic service requires user authentication, provide a test account, so Huawei reviewers can test related functions using the account.
- [Setting the release time](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-review-time-0000002327731085)
  You can choose to release your atomic service immediately after it passes the review or at a specific time.
  If you have set a release time but want to release the atomic service at a time earlier than the specified time, you can manually release it.
- [Submitting the atomic service for review](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-submit-0000002293651534)
  After configuring the atomic service information and version information, submit the atomic service for release review. You can go to the **Version information** page to view the review status. If the atomic service is rejected, modify it based on the review report.
