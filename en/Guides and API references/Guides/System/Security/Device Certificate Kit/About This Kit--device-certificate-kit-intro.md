---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-certificate-kit-intro
fileName: device-certificate-kit-intro
lang: en
section: "Guides and API references > Guides > System > Security > Device Certificate Kit"
updated: "2026-12-02 11:52:39"
---
# About This Kit

Device Certificate Kit is used to manage and validate digital certificates for apps. Overall, Device Certificate Kit provides the following two features:

1. [Certificate algorithm library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certificate-framework-overview): parses digital certificate files, reads certificate attributes, and validates certificate chains.
2. [Certificate management service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certmanager-overview): stores and manages digital certificates and private keys, including import, export, query, and signing.

The main purposes and target scenarios of digital certificates:

1. Trusted identity authentication: verifies the authenticity of entity identities (individuals, devices, servers, and organizations) to prevent impersonation and man-in-the-middle attacks.
2. Data transmission encryption: negotiates session keys based on certificates and asymmetric key systems to achieve end-to-end encryption on communication links (such as HTTPS).
3. Data integrity verification: signs data using the private key of a digital certificate to ensure that data is not tampered with during transmission or storage.
4. Permission and access control: uses digital certificates for identity-based access instead of account passwords to implement fine-grained permission control.

Typical scenarios for processing digital certificates using Device Certificate Kit in app development:

1. HTTPS network connections: validates the certificate chain of HTTPS servers, especially for custom certificate chain validation in apps.
2. Mutual HTTPS authentication: the HTTPS server authenticates clients requesting connections based on certificates.

#### Overall Architecture

Network communication services such as [ArkWeb](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-overview) and [Network Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/net-mgmt-overview) provide certificate chain validation, mutual HTTPS authentication, and other functions based on Device Certificate Kit.

The certificate management service depends on the key storage and management capabilities of [Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview) when installing and using digital certificate credentials.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/CAQEh3c1S6Srq_Sr6isw9Q/en-us_image_0000002828549689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=7169B21C9E3E050DE875FF75346D150910DA6E02B6F25C68C26895906ED6343C)

It is recommended that you use higher-level APIs to process certificates first. For example, when performing HTTPS network communication and validating the server certificate chain, use the certificate chain validation and SSL Pinning capabilities of Network Kit first.

Use Device Certificate Kit directly only when your app requires custom certificate chain validation logic (such as validating certificate subjects or certificate extension fields) or needs to access lower-level security protocol functions.

#### Constraints

Device Certificate Kit does not provide the capabilities of generating or issuing certificates and CRLs. Such capabilities are implemented by a certificate authority (CA) rather than a single application.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).
