---
title: "Verifying the Anonymous Certificate Chain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-taas-verifycertchain
fileName: atomic-devicesecurity-taas-verifycertchain
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Security > Device Security > TrustedAppService > Signature Verification"
updated: "2026-11-19 02:50:34"
---
# Verifying the Anonymous Certificate Chain

To prevent third parties from forging data, a device and the cloud must verify the anonymous certificate chain before verifying a data signature. For details about the API for on-device verification of the anonymous certificate chain, please refer to [Certificate Chain Validator Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-verify-cerchainvalidator-object). For details about the API for cloud-side verification of the anonymous certificate chain, please refer to [Device Authenticity Attestation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation).

The anonymous certificate chain returned during the attestation session initialization contains three levels of certificates. The verification procedure is as follows:

1. Use the root CA certificate provided by the [Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview) official website to verify the validity of the anonymous certificate chain. ([Download address of the root CA certificate](https://pki.consumer.huawei.com/ca/cer/Huawei_CBG_ECC_Device_Attestation_Root_CA.cer))
  Do not use the subordinate CA certificate to verify the key attestation certificate chain on the application server. The subordinate CA certificate may change due to expiration or certificate revocation.
2. Parse the level-3 certificate to obtain the app public key, value of **AppID**, and key management component ID.
  1. Obtain the app public key from the subjectPublicKeyInfo field in the key attestation certificate.
  2. Obtain the value of AppID from the extended field 1.3.6.1.4.1.2011.2.376.2.1.3.1.
  3. Obtain the key management component ID from the extended field 1.3.6.1.4.1.2011.2.376.2.2.2.6.
3. Check whether the values of the extended fields in the level-3 certificate are correct.
  1. The key management component ID should be 0E01669E9CFF3848A9538568F1A483E3.
  2. The value of AppID should be the ID of the app that calls the attestation key creation API.
  The **AppID** field indicates the ID of a HarmonyOS app, including the value of **bundleName** and the hash value of the public key of the signing certificate. For details about how to obtain the **AppID**, please refer to [BundleManager Module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself-1).
