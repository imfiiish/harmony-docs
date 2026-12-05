---
title: "Sharing Account Data Between Applications and Web Pages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/password-shared-apps-web-pages
fileName: password-shared-apps-web-pages
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service"
updated: "2026-12-02 11:52:46"
---
# Sharing Account Data Between Applications and Web Pages

#### Introduction

Password Vault supports saving and autofill of account passwords in applications and web pages. To improve password management experience, it offers the capability of sharing account data between applications and web pages.

With this capability, the account data saved in the current application or web page is preferentially recommended when password autofill is triggered. If no account data is saved in the current application or web page, the account of the associated web page or application is recommended.

When a password is selected, the passwords of the associated websites or applications are also displayed as suggested passwords.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/7CAP3jCZSZqdVzdRZwxUaw/en-us_image_0000002800109790.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0595442ED8A554E2B72E4F5FC77DE6956D4F139AE02D893487D4D3793E73134)

#### Scenarios

This capability can be used when both the application and web page have account and password login scenarios and the Password Vault capability has been implemented. The account data of the application or web page saved can be directly used for accessing the associated web page or application.

#### How to Access

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/wQoXvpQAT7WmfBka776K0Q/en-us_image_0000002828549685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=C854C89370D4C75B28CD923D56CEF81CEB2F7BC5698DA83EEEFC4958FA2A3ADE)

After an application and a web page are associated by App Linking, Password Vault can identify the application or web page based on the binding relationship.

To implement password sharing between an application and a web page, do as follows:

1. Implement autofill for the application and web page.
  For details, see [Quick Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-quick-adaptation) and [Adding Password Vault for Web Pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkweb-access-password-safe).
2. Associate the application and web page by App Linking.
  [Enable App Linking in AGC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-enable-applinking) > [Associate the application on the website](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#associating-a-domain-name-with-your-app) > [Configure the website domain name](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#creating-an-associated-website-domain-name-for-your-app-in-appgallery-connect)
