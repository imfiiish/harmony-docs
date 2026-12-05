---
title: "Overview of Inter-App Redirection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inter-application-redirection
fileName: inter-application-redirection
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Typical Scenarios of Inter-App Redirection"
updated: "2026-12-02 11:50:08"
---
# Overview of Inter-App Redirection

#### Introduction

In the mobile ecosystem, users often need to complete a complete task across multiple apps (for example, browsing > placing an order > making a payment > sharing). If users have to manually switch between apps for each step, their experience will be frequently interrupted. The inter-app redirection capability provided by the system uses a unified link protocol and system-level routing to achieve a smooth "one-tap access" experience, significantly improving user efficiency and satisfaction, and thereby increasing the app conversion rate and user retention rate.

Common use cases include the following:

- When a user taps a product link in a news app, they are directly redirected to the product details page in the e-commerce app.
- A user taps a content link shared in a social media app to directly go to the specific content page in the original app.
- Scan an offline QR code to directly open the activity or membership page in the app.
- Schedule invitation link, which allows users to add a schedule to the system calendar with one click.

Based on the certainty of the target app, inter-app redirection can be classified into two types:

- Starting a specified app: Directly redirect to a specified app and its specific page. For example, app A redirects to the product details page of app B.
- Starting a specified type of app: The system recommends apps that can handle the task based on the functional intent, and the user selects one. For example, a user selects any map app during navigation.

This document describes the principles and implementation solutions of various redirection modes based on typical application scenarios.

#### Typical Scenarios

#### Redirection for Social Sharing

A user sees interesting content (such as articles, images, and videos) in a social app and wants to share it with friends. After receiving the shared link, the friend can directly click the link to go to the specific content page of the original app, without the need to search for the content. Example:

1. User A sees an article in a social app and shares it with friend B.
2. After friend B taps the link, the social app is directly opened and the article is displayed, instead of the app home page.

Share a link that contains App Linking to a friend through the system sharing panel, allowing the friend to directly access the original content with just one tap. For details, please refer to [Redirection for Social Sharing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection).

#### Ad Redirection

A user sees an ad in a browser, on social media, or through other channels, and taps the ad to go directly to the product details page, activity page, or coupon claiming page in the app. Example:

1. A user sees an e-commerce promotion ad when starting a video app.
2. After a user taps the ad, the e-commerce app is directly opened and the promotion activity page is displayed. The user does not need to search for or navigate to the page in the app, greatly improving the order conversion rate.

App Linking enables precise redirection from an ad link to a specific page in your app, improving the marketing conversion rate. For details, please refer to [Ad Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ad-redirection).

#### Redirection After Special Text Recognition

Your app can identify special text (such as addresses, phone numbers, and dates) in chat content, emails, or documents. When a user taps the text, the corresponding system app is directly called to perform the operation. Example:

1. A user receives a phone number in a chat.
2. The system automatically identifies it as a clickable link.
3. After the user taps the phone number, the system dialer screen is displayed, facilitating the user to make a call.

The system's text recognition capability is used to identify special text, enabling direct redirection from text to functions. For details, please refer to [Redirection After Special Text Recognition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/special-text-recognition-redirection).

#### Technical Implementation Solution

#### Starting a Specified App

Starting a specified app refers to the scenario where a target app is explicitly specified for redirection. The system provides two main implementation methods:

**App link (App Linking and Deep Linking)**

- App Linking: It implements more secure and reliable redirection through domain name verification and HTTPS. If the target app is not installed, the user can open the web page, providing a better experience.
- Deep Linking: The implementation is relatively simple, but there is a risk of malicious spoofing. If the target app is not installed, user experience is poor and errors may occur.

Compared with Deep Linking, App Linking has the following advantages:

- Security: Device-cloud security authentication and domain name verification ensure that only authorized apps are launched.
- Direct access: Users are directly redirected to a specified page in the app without the need for confirmation.
- Direct access to AppGallery: If the target app is not installed, the user is redirected to the app details page in AppGallery.
- Deferred link: Restores the previous redirection intent after an app is installed.

Considering security and user experience, App Linking is recommended. Compared with Deep Linking, App Linking provides higher security, prevents spoofing risks, and improves the overall user experience during redirection between apps.

**System app redirection**

The system provides some capabilities and interfaces for you to quickly implement system application redirection while ensuring access security. For example, you can redirect users to system applications such as Settings, AppGallery, Wallet, Phone, Calendar, and Contacts. For details, please refer to [Starting a System Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-app-startup).

#### Starting an App of the Specified Type

In some scenarios, you may want to implement functions based on user intents rather than specific apps. For example, you may want to use any supported map app for navigation.

In this scenario, you do not specify a specific app. Instead, the system queries all apps that meet the conditions on the current device based on the user's intent, and the user chooses which app to use to perform subsequent operations. For example, user A shares a geographical location with user B. After user B taps the message, the system queries all map navigation apps installed on the device, and user B can choose which app to use for subsequent operations. For details, please refer to [Overview of Starting an Application of the Specified Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-intent-panel).
