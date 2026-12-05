---
title: "Getting Started"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-config-agc
fileName: scan-config-agc
lang: en
section: "Guides and API references > Guides > Media > Scan Kit"
updated: "2026-12-02 11:47:26"
---
# Getting Started

1. Make preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).
2. (**Required only for the scan-to-access capability**) Integrate [App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp) to your app.
  1. Enable App Linking on the AppGallery Connect platform.
  2. Associate your app in AppGallery Connect.
  3. Configure the website domain name associated with the 2D code or 1D code that you need to create in App Linking.
  4. Associate the domain name in the module.json5 file of your app.

- Currently, App Linking supports only HTTPS-based links to in-app pages and web pages. That means if the target app has been installed, users will be redirected to the in-app page directly. Otherwise, the page will be opened in a browser for them instead.
- App Linking is also widely used in scenarios such as social sharing, inactive user engagement, and advertising.
- The automatic signing function provided by DevEco cannot be used for App Linking integration. In this case, you need to [manually sign](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) your app.
