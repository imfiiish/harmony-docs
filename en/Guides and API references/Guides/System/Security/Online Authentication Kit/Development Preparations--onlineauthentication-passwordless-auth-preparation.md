---
title: "Development Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-passwordless-auth-preparation
fileName: onlineauthentication-passwordless-auth-preparation
lang: en
section: "Guides and API references > Guides > System > Security > Online Authentication Kit"
updated: "2026-12-02 11:52:41"
---
# Development Preparations

#### Preparing for FIDO Development

Your services must adopt the protocols that comply with the FIDO Universal Authentication Framework (UAF), and you need to deploy a FIDO server that complies with the FIDO UAF. FIDO website: [FIDO Alliance official website](https://fidoalliance.org/) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)).

#### Preparing for IFAA Development

Your services must access the IIFAA and the IIFAA central server.

#### Preparing for SOTER Development

Your services must access the SOTER server. SOTER GitHub: [SOTER open-source project](https://github.com/Tencent/soter) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)).

#### Preparing for Passkey Development

- You need to request the passkey service permission listed in the table below only for FIDO2 C API development. Before requesting permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. For details about how to apply for a restricted permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).
  | App Capability | Required Permission |
  | --- | --- |
  | Passkey | ohos.permission.ACCESS_FIDO2_ONLINEAUTH |
- The FIDO2 protocol enables passkey registration based on an app's domain name. To use the passkey service, your app must be associated with a valid website domain as follows: Four steps for access: [Enable the app linking service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-enable-applinking) > [Associate the domain name with the app](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#associating-a-domain-name-with-your-app) > [Create an associated website domain name for the app in AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#creating-an-associated-website-domain-name-for-your-app-in-appgallery-connect) > [Configure the associated website domain name in module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#configuring-the-associated-website-domain-name-in-the-modulejson5-file).

#### Preparations for DID Development

- You need to deploy a server that complies with the W3C DID protocol.
- For digital identity service development, you need to request the DID permission listed in the table below. Before requesting permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. For details about how to apply for a restricted permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).
  | App Capability | Required Permission |
  | --- | --- |
  | Digital identity | ohos.permission.ACCESS_DIGITAL_IDENTITY |
