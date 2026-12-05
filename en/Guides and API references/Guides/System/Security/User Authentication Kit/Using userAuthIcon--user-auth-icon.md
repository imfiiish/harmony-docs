---
title: "Using userAuthIcon"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-auth-icon
fileName: user-auth-icon
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:50"
---
# Using userAuthIcon

**userAuthIcon** provides built-in authentication icons for easy embedding with your application's UI. With **userAuthIcon**, you can:

1. Easily integrate the facial authentication and fingerprint authentication icons into your applications.
2. Customize the colors and sizes of the icons.
3. Start the facial or fingerprint authentication pop-up component once the icon is tapped.

**userAuthIcon** supports the following types of authentication:

- Facial authentication
- Fingerprint authentication
- Facial + lock screen password authentication
- Fingerprint + lock screen password authentication
- Facial + fingerprint + lock screen password authentication

The following figure shows the use of **userAuthIcon** for fingerprint authentication. When a user taps the fingerprint icon on the left (implemented by **userAuthIcon**), the system automatically launches the system authentication component shown on the right to complete user authentication. With **userAuthIcon**, you do not need to initiate an authentication request through an API, which simplifies the authentication process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/KCseIpeZQu6pEXVu_pb1mw/en-us_image_0000002800109842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130437Z&HW-CC-Expire=31536000000&HW-CC-Sign=587A42CCA6E027658AEE02493F96B44CC49E690EEEAA5607A81055A7DB59D174)

#### Example

For details about the parameters and usage, see [@ohos.userIAM.userAuthIcon (Embedded User Authentication Icon)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-useriam-userauthicon).
