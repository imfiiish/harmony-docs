---
title: "Inter-Application Redirection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-link-between-apps-overview
fileName: bpta-link-between-apps-overview
lang: en
section: "Best practices > Feature development > Application Framework > Application Framework"
updated: "2026-11-23 13:48:45"
---
# Inter-Application Redirection

#### Overview

In the mobile ecosystem, users often need to complete a task (for example, browsing, placing an order, payment, and sharing) that spans multiple apps. Manually switching between apps at each step frequently interrupts user experience. To address this issue, the system provides the inter-app redirection capability, which delivers a seamless "one-tap access" experience through a unified link protocol and system-level routing. This significantly enhances user efficiency and satisfaction, ultimately boosting app conversion rates and user retention.

Common scenarios include:

- Taping a product link in a news app to directly access the product details page in an e-commerce app.
- Sharing content links on social media that allow users to jump directly to the specific content page of the original app.
- Scanning a QR code offline to open an event or membership page within an app.
- Using calendar invitation links to add events directly to the system calendar.

Based on the certainty of the target app, inter-app redirection can be categorized into two main types.

- Launching a specific app: The system directly redirects to a specified app and its specific page. For example, app A redirects to the product details page of app B.
- Launching apps of a specific type: The system recommends apps that can handle the task based on the functional intent, allowing users to choose. For example, when navigating, users can select any installed map app.

This topic will delve into the principles and implementation solutions of various redirection methods, combining typical scenarios.

#### Typical Scenarios

#### Social Sharing Redirection

When users come across interesting content (such as articles, images, or videos) in a social app, they often want to share it with friends. When friends receive the shared link and tap it, they are directly taken to the specific content page of the original app, bypassing the need for a cumbersome search process. An example is provided below.

1. User A sees an article in a social app and shares it with user B.
2. When tapping the link, user B is directly taken to the article within the social app, rather than the home page of that app.

**Figure 1**Screenshots of user B tapping the link to jump to the details page 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/54OEdftBSqOsaYvOVibz5g/en-us_image_0000002823965675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5F1D623338C177E4EEE50F84974B4502860B8422B943F6FD15D9A5A96FD8C57)

By using the system sharing panel to share links that include App Linking, users can directly access the original content with a single tap. For more details, see [Social Sharing Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection).

#### Ad Redirection

When users see ads in a web browser, social media, or other channels and tap the ads, they expect to be taken directly to specific pages within an app, such as product details pages, event pages, or coupon collection pages. An example is provided below.

1. A user sees an e-commerce promotion ad when starting a video app.
2. After tapping the ad, the e-commerce app is directly opened, and the user is redirected to the promotion event page. This eliminates the need for users to search or navigate within the app, significantly improving the order conversion rate.

**Figure 2**Screenshots of tapping the ad in a video app to jump to the details page of the car mall app 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/_4VGOWn7Tzu2IgFLjrLp-w/en-us_image_0000002795405688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=55304E6D5BBC772273DE5B401021428F2D0CC2C0BD21F2E18D86460412A1188C)

Use App Linking to implement precise redirection from an ad link to a specific app page, improving the marketing conversion rate. For more details, see [Ad Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ad-redirection).

#### Special Text Recognition Redirection

Apps can recognize special text (for example, addresses, phone numbers, or dates) in chat content, emails, or documents. When tapped, these texts directly invoke the corresponding system applications to perform actions. An example is provided below.

1. A user receives a text containing the phone number on the chat screen.
2. The system automatically recognizes the phone number as a clickable link.
3. Users can tap the link to open the dialing screen.

**Figure 3**Screenshots of tapping the phone number on the chat screen to launch the dialing screen

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/k2UKPQlBQ1yPhRJEfvDpEQ/en-us_image_0000002795565630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E18F1554873E7BE8D371F361B2976E11B14B1CC44547F697B548E0CF7F51221A)

By leveraging the system's text recognition capabilities to identify special text, apps can directly redirect users from text to functionality. For more details, see [Special Text Recognition Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/special-text-recognition-redirection).

#### Technical Implementation

#### Launching a Specific Application

Launching a specific app refers to scenarios where the target app is explicitly specified for redirection. The system provides two main implementation modes:

**App Linking and Deep Linking**

- App Linking: implements secure and reliable navigation by using domain name verification and HTTPS. If the target app is not installed, the web page will be opened to provide better user experience.
- Deep Linking: The implementation is relatively simple, but there is a risk of malicious spoofing. If the target app is not installed, user experience is often poor, with a higher likelihood of encountering errors.

Compared with Deep Linking, App Linking has the following advantages:

- Security: App Linking ensures only legitimate apps are launched through device-cloud security authentication and domain name verification.
- Direct experience: No secondary confirmation is required; users are directly redirected to the specified page within the app.
- Direct access to AppGallery: redirection to an app download page through direct access to AppGallery. If the app is not installed, users are redirected to the app's details page on AppGallery.
- Deferred link: redirection to an app details page using the deferred link capability. The original redirection intent can be restored after the app is installed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/rijVCu63RFOtBDDbS-H1ew/en-us_image_0000002824005661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=820DC4A9772143F4B4304A7F439003DC683690C7C9749D243308621D449D1926)

You are advised to use App Linking for security and user experience purposes. Compared with Deep Linking, App Linking provides higher security, prevents spoofing risks, and improves the overall user experience during app redirection.

**System Application Redirection**

The system provides certain capabilities and APIs that allow you to quickly implement redirection to system apps while ensuring secure access. Examples include redirection to Settings, AppGallery, Wallet, Phone, Calendar, and Contacts. For details, see [Starting a System Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-app-startup).

#### Launching Applications of a Specific Type

In some scenarios, you want to implement functionality based on user intent rather than a specific app. For example, users may want to use any installed map app for navigation.

In this case, you do not need to specify a particular app. Instead, the system queries all apps that meet the conditions on the device based on user intent, allowing users to choose one to execute the subsequent logic. For example, user A shares a geographical location with user B. After user B taps the message, the system displays all map navigation apps installed on the device, allowing user B to choose which app to use for subsequent operations. For details, see [Starting an Application of the Specified Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-intent-panel).
