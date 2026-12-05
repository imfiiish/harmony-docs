---
title: "Certificate Framework Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certificate-framework-overview
fileName: certificate-framework-overview
lang: en
section: "Guides and API references > Guides > System > Security > Device Certificate Kit > Certificate Framework"
updated: "2026-12-02 11:52:55"
---
# Certificate Framework Overview

The certificate framework shields the differences between third-party certificate algorithm libraries. It provides the capabilities of parsing and validating a certificate, certificate extensions, and a certificate revocation list (CRL), and validating a certificate chain.

You can use the APIs provided by the certificate framework to achieve rapid development.

The certificate framework provides the capabilities of processing certificates and CRL data, but does not provide the capabilities of generating or issuing certificates or CRLs. Certificates and CRLs are issued by a certificate authority (CA) rather than a single application.

#### Basic Concepts

Device Certificate Kit provides capabilities related to X.509 certificate parsing, serialization, X.509 certificate signature verification, X.509 Certificate Revocation List (CRL) handling, and certificate chain validation.

Before you get started, familiarity with the basic certificate concepts is helpful, which include but are not limited to the following:

Digital certificates, the X.509 digital certificate standard, certificate chains, TBS (To Be Signed, the data structure within an X.509 certificate that is signed, typically containing fields such as the version number, serial number, signature algorithm identifier, issuer, validity period, subject, subject public key information, and extensions), and CRL (Certificate Revocation List).

#### Certificate Specifications

The following describes certificate specifications.

#### Certificate Chain Validation

Because the device-side system time is not trusted, certificate chain validation does not include checking the certificate validity period. If you need to check the time validity of a certificate, use the [checkValidityWithDate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#checkvaliditywithdate) method of the X.509 certificate.

#### Certificate Format

Currently, only the certificates in DER and PEM formats are supported.

#### X.509 Certificate Structure

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/kB8kEO1uSO-2VbyJsWvsGw/en-us_image_0000002828669617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ED8689F34F214E49427E323C89FA547A111B41B22026AF7BBCB77500D4114B4)

Certificate example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Vbv4xz0RQvCpApRMl1CgDQ/en-us_image_0000002800269732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=82ECCF0453A46A02A048EB8D62DD53352491F1805C44FDCB650022DCBE04BC79)

#### X.509 CRL Structure

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/cOxkvXCUR4qQlLXyew_MCA/en-us_image_0000002800109796.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA496350955772F5B77092DB10A2DCCF4AAFB9D3E6CF33C2D555BE96534F6911)

CRL example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/TGvVTLtURg-5f8cE7A1t9w/en-us_image_0000002828549691.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A58C5667B082A31488D33698709B10FD92D589BEEEEC699C524FABFD11F97D6)

#### Constraints

The certificate framework depends on the basic algorithm capabilities of the Crypto Architecture Kit, which does not support multi-thread concurrent operations. For details, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-architecture-kit-intro#constraints).

#### Development

You can use the certificate framework to implement the following functionalities. Before you start, be sure to familiarize yourself with [Certificate Specifications](#certificate-specifications).

- [Certificate Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-parse-verify-cert-object)
- [Certificate Extension Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-parse-verify-certextension-object)
- [CRL Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-parse-verify-crl-object)
- [Certificate Chain Validator Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-verify-cerchainvalidator-object)
- [Certificate and CRL Collection Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-get-cert-crl-object)
- [Certificate Chain Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-verify-certchain-object)
- [Constructing a TrustAnchor Array from a PKCS #12 File for Certificate Chain Validation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-trustanchor-from-p12)
- [Using the Prebuilt CA Certificate to Validate a Certificate Chain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/verify-certchain-by-systemca)
- [Certificate Signing with CMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-cms-sign-object)
- [Certificate Encapsulation with CMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-cms-enveloped-object)
- [Certificate Signature Verification with CMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-cms-verify-object)
- [Certificate Decapsulation with CMS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-cms-decapsulation-object)
- [Creating and Parsing a PKCS #12 Certificate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-parse-pkcs12)
- [Online Validation of Certificate Revocation Status of a Certificate Chain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-verify-cerchainvalidator-revocation-object)
- [Downloading the Missing Intermediate CA Certificate During Certificate Chain Validation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/allow-download-intermediate-cert)
- [Building and Validating a Certificate Chain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-and-verify-cert-chain)

The following table lists the classes provided by the certificate framework. Based on the classes, you can learn the related APIs.

| Name | Class | Description |
| --- | --- | --- |
| X.509 Certificate | [X509Cert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#x509cert) | Provides capabilities such as X.509 certificate parsing, serialization, signature verification, and certificate information query. |
| Certificate Extension | [CertExtension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#certextension10) | Provides access to extension fields in X.509 certificates, such as whether it is a CA, CRL distribution points, and other fields. |
| X.509 Certificate Revocation List | [X509CRL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#x509crl11) | Provides capabilities such as X.509 CRL parsing, serialization, and information query. |
| Certificate chain validator | [CertChainValidator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#certchainvalidator) | Verifies the certificate chain (excluding the certificate validity period) and queries the certificate chain algorithm name. |
| Certificate and CRL collection | [CertCRLCollection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#certcrlcollection11) | Queries certificates and certificate revocation lists (CRLs). |
| X.509 Certificate Chain | [X509CertChain](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#x509certchain11) | Provides certificate chain validation and certificate list retrieval capabilities. |
