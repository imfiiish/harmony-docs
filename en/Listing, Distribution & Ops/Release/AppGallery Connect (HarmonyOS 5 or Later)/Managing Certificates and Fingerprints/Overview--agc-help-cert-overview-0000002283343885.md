---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-overview-0000002283343885
fileName: agc-help-cert-overview-0000002283343885
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2025-12-15 08:20:07"
---
# Overview

Certificates issued by AppGallery Connect are digital certificates used to verify an app's identity, ensuring it comes from a legitimate developer, and sign the app, guaranteeing its integrity and reliable origin. The certificate file is in .cer format and contains information such as the public key and certificate fingerprint (digest).

You can use different types of certificates based on actual scenario requirements.

| Certificate Type | Application Scenario |
| --- | --- |
| [Debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797) | Used for debugging an app or atomic service. In the debugging phase, you need to configure a debug certificate to perform manual signing. |
| [Release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) | Used for releasing an app or atomic service. In the release phase, you need to perform manual signing using a release certificate before compiling and building the package for release. |
| [In-house release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-cert-0000002248337770) | Used for releasing an in-house app. When releasing an in-house app, you need to perform manual signing using an in-house release certificate before building the official release package. |
| [Binary certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-binary-cert-0000002408063605) | Used for signing binary programs. A binary program must be signed with a binary certificate in order to run properly on HarmonyOS PCs. |
