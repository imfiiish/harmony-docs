---
title: "How do I sign the HAP or App Pack using DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-17
fileName: faqs-signature-service-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:30"
---
# How do I sign the HAP or App Pack using DevEco Studio?

You can use the signing tool provided by DevEco Studio to sign the packaged HAP or App Pack. The procedure is as follows:

DevEco Studio 6.0.2 Beta1 or later is recommended.

1. Use DevEco Studio to generate a key and a CSR file. Then, apply for a release certificate and profile from the AppGallery Connect. For details, see Preparing Signature Files.
2. Prepare the signing tool hap_sign_tool.jar, which is located in ${*DevEco Studio installation path*}/sdk/default/openharmony/toolchains/lib.
3. In the signing tool directory, run the following command. For details about the signing tool, see hapsigner.
  ```
  java -jar hap-sign-tool.jar sign-app -keyAlias "demo_key" -signAlg "SHA256withECDSA" -mode "localSign" -appCertFile "D:\demo.cer" -profileFile "D:\demo.p7b" -inFile "D:\hap-unsigned.hap" -keystoreFile "D:\demo.p12" -outFile "D:\hap-signed.hap" -keyPwd "123456Abc" -keystorePwd "123456Abc"
  ```
  In the preceding command, modify settings of the following parameters and keep the other parameters as they are:
  - keyAlias: key alias.
  - appCertFile: release certificate file in .cer format.
  - profileFile: release profile file in .p7b format.
  - inFile: HAP to sign.
  - keystoreFile: keystore file in .p12 format.
  - outFile: HAP that carries the signature information, to be generated after the signing.
  - keyPwd: key password.
  - keystorePwd: keystore password.
  To sign an APP Pack, modify the **inFile** and **outFile** parameters in the preceding command to point to the APP Pack.
