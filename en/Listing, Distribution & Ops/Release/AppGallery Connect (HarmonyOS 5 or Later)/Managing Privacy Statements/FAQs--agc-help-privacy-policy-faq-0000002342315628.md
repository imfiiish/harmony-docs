---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-faq-0000002342315628
fileName: agc-help-privacy-policy-faq-0000002342315628
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Privacy Statements"
updated: "2025-11-05 09:46:19"
---
# FAQs

#### What is the standardized privacy statement hosting service?

The standardized privacy statement hosting service (privacy statement hosting for short) is a solution provided for HarmonyOS apps and atomic services. It helps you manage privacy statements and pop-ups, improving privacy compliance and user experience. In addition, using a structured privacy statement document can streamline privacy reviews, increase the likelihood of approval, and accelerate the app release process.

#### What is the application scope of the standardized privacy statement hosting service?

Currently, only apps and atomic services that meet the following conditions can use this service:

- Regions: This service is supported only the Chinese mainland.
- Device types: This service supports phones and tablets for atomic services and phones, tablets, PCs, and PCs/2-in-1 devices for apps.
- OS version: This service supports HarmonyOS 4.0 or later (API version 10 or later).

#### Must I use the standardized privacy statement hosting service?

The standardized privacy statement hosting service can help your apps and atomic services pass privacy compliance checks more quickly and provide services with enhanced security for users. Atomic services that fall within the applicable scope must use this service to submit a release request. For applicable apps, use of this service is recommended, but not mandatory at this time and will not affect the app release process.

#### How do I use the standardized privacy statement hosting service?

For details, please refer to [Managing Privacy Statements](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-0000002316794885).

#### After using the standardized privacy statement hosting service, how do I configure the privacy statement pop-up and displays (such as on the Settings or About screen) for apps and atomic services?

- Upon first launch of the app or atomic service, a pop-up will be automatically displayed to clearly prompt users to read and accept the privacy statement and user agreement. Access to the home screen is granted only after the user taps the agree button; otherwise, the app or atomic service will close automatically. In the code of the app and atomic service, there is no need to manually implement logic for displaying the privacy agreement pop-up on first launch.

- If you need to display a privacy statement entry within your HarmonyOS app (such as on the Settings or About screen), you can call the relevant API of the Privacy Agreement Management Service in the client-side code to retrieve the hosted privacy statement URL. This ensures consistency between the in-app privacy statement and the one shown in the pop-up.

- The system provides an entry point for viewing the standardized privacy statement on the Settings screen of your atomic service. As a result, you do not need to add a separate privacy statement entry point within your atomic service.

#### How do I call APIs of the standardized privacy statement hosting service?

For details, please refer to the [API description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-privacy#section6348454124618).

#### Can I provide a custom user agreement in addition to the standardized privacy statement? How do I prompt users to read the agreement and give their consent?

If you need to provide a user agreement, provide its URL when submitting the version. The user agreement will be displayed in the privacy statement pop-up, prompting users to read and agree to the user agreement. Note that you should enter the URL of the user agreement, not the URL of the privacy statement or other content.

#### After using the standardized privacy statement hosting service, do I need to delete the original privacy statement code?

1. You need to delete the code related to the privacy statement pop-up to prevent the pop-up from being displayed multiple times when the app is launched for the first time.
2. You need to call the privacyManager.getAppPrivacyMgmtInfo API of AppGallery Kit to query the privacy statement URL in the app (such as on the Settings or About screen).
3. To obtain the privacy statement URL for an atomic service, perform the following operations:
  1. Sign in to AppGallery Connect and click Apps and atomic services. The HarmonyOS tab page will be displayed.
  2. On the HarmonyOS tab page, click the target atomic service. Then choose Services > Agreement service from the navigation pane on the left. The agreement link will be displayed.
4. Apps or atomic services should not contain any links to non-standard privacy statements. If you need to add custom content, add it to the Custom section of the corresponding privacy statement.

#### When using the standardized privacy statement hosting service, can I add custom content beyond the provided template?

Yes. You can add up to five custom sections, each of which can contain a maximum of 3000 characters.

#### How do I provide a privacy policy dedicated to children if information about minors under the age of 14 is collected?

Provide the URL of the privacy policy dedicated to children in the **Protection of minors** module of the privacy statement template and ensure that the content is related to children's privacy protection.

#### Can I update the standardized privacy statement separately without updating it with the app or atomic service version?

You can update the privacy policy of an app or atomic service in either released or removed state. The new privacy policy can take effect after being approved.

#### Which languages are supported by the standardized privacy statement hosting service? Is automatic translation supported?

Six languages are supported: Simplified Chinese, English, Traditional Chinese (Taiwan, China), Traditional Chinese (Hong Kong, China), Tibetan, and Uyghur. Automatic translation is not supported currently.

#### Are there any consultation channels if I encounter any problem when using the standardized privacy statement hosting service?

The platform offers a professional team to provide consultation and technical support, helping you use the service more efficiently. If you encounter any issues while using the standardized privacy statement hosting service, please contact us via the [interaction center](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/interactive). Be sure to include [Privacy hosting service consultation] in the subject line of your inquiry.
