---
title: "FAQs About Health Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs
fileName: health-faqs
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit"
updated: "2026-12-02 11:48:21"
---
# FAQs About Health Service Kit

#### Why Are the Daily Activity Statistics Inconsistent with Those in the HUAWEI Health App?

There is a delay in data reporting when you call the [aggregation query](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-samplepoint-manage#performing-an-aggregation-query) API to read daily activity data. Therefore, you are advised to use the API for reading [real-time activity rings data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-three-ring-read) instead to read real-time daily activity data.

#### Why Are the Data Type Permissions Still Unavailable After the Authorization?

Your app permissions for authentication are the intersection of the permissions you have applied for and those granted by users. Make sure that:

1. You have applied for the permissions for the required data types by referring to [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply). For details about the permissions corresponding to each data type, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).
2. Users have selected the required permissions during the authorization.

#### Why Is Error 1001502003 Reported During the Authorization?

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and verify that the bundle name in the code matches the client ID. For details, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-configuration-client-id). If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

For more information about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

#### Why Is Error 1001502014 Reported During Authorization?

Make sure that you have applied for the permissions on the **Health Service Kit** card for the data types specified in the authorization request. For details about how to apply for the permissions, please refer to [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply). For details about the permissions corresponding to each data type, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).

For more information about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

#### How Do I Guide Users to Open the HUAWEI Health App If They Have Not Agreed to the User Privacy Statement?

If error code 1002703001 is returned, perform the following operations to instruct the user to open the HUAWEI Health app and agree to the user privacy statement:

Call [canOpenLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagercanopenlink12) to check whether the HUAWEI Health app has been installed. HUAWEI Health app scheme: huaweischeme://healthapp/home/main

- If the app has been installed, call [openLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) to start the HUAWEI Health app. HUAWEI Health app scheme: huaweischeme://healthapp/home/main
- If the app has not been installed, call the API in [Recommendation on AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-loadproduct) to guide the user to download the HUAWEI Health app, whose bundle name is **com.huawei.hmos.health**.

#### What Are the Common Issues That Lead to Health Service Kit Request Rejection?

The following are common issues that may lead to request rejection. Please review them before submitting your request to avoid similar issues in your materials. If you have already submitted a request and it is rejected, you may refer to the solutions below to revise your materials and resubmit your request.

#### Missing Permission Description

Requirement: Describe each read/write permission you request in the materials.

Solution: Ensure that each permission you request has a corresponding usage description in both Sheet 1 and Sheet 2.

If the usage scenarios of the data read/write permission requested for your app change during the development process, please update the materials before applying for verification.

#### Non-compliant Logo or Icon Usage

Requirement: The use of logos and icons must comply with the [regulations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-logo-usage-regulations).

Solution: Display the HUAWEI Health logo and icon in the scenarios described in your request compliantly, as required by [regulations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-logo-usage-regulations).

#### Missing Mandatory Content

Requirement: Complete all sheets in the request materials.

Solution: Complete any sheets left empty in your materials. The **Enterprise Introduction** sheet is mandatory for enterprise developers. If you are an individual developer, complete the **Developer Info** sheet and specify your affiliated research institute or university.

#### Enterprise Developer Qualification Not Meeting the Requirements

If you have any questions about the qualification requirements, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) or send an email to **[hihealth@huawei.com](mailto:hihealth@huawei.com)**.

Specify the following information in your email or ticket: the developer site, the country/region where your users reside, an introduction to the enterprise and project scenarios, and the contact information of the project lead.

#### Individual Developer Qualification Not Meeting the Requirements

Requirement: Individual developers who apply for accessing user data at the basic openness level should not have any adverse credit records. User data at the advanced openness level is currently not open to individual developers. For details about the data openness levels, please refer to [Open Data and Permission Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).

Solution: Release your mobile app on AppGallery, or re-register as an enterprise developer to apply for Health Service Kit. When applying for Health Service Kit, select only the user data at the basic openness level.

If your request is still rejected, you can [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) for manual assistance.

1. Access the [online ticket system](https://developer.huawei.com/consumer/en/support/feedback/#/) and select **HMS Core**.
2. Select **Health Kit**.
3. Describe your issue and click **Submit**.

After you submit a ticket, we will get back to you within one to two working days. We may need you to provide further clarification. Please monitor the progress and respond in a timely manner so that we can resolve the issue more effectively.
