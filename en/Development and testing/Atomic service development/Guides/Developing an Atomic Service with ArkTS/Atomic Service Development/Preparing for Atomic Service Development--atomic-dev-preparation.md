---
title: "Preparing for Atomic Service Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation
fileName: atomic-dev-preparation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development"
updated: "2026-11-19 02:50:08"
---
# Preparing for Atomic Service Development

This section describes the preparations for developing an atomic service.

#### Registering as a Developer

[Register as a developer](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) on HUAWEI Developers and [complete identity verification](https://developer.huawei.com/consumer/en/doc/start/rna-0000001062530373) to access various capabilities and services provided by HUAWEI Developers.

#### Creating an Atomic Service

In [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), create a HarmonyOS atomic service by referring to [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-project-0000002242804048) and [Creating an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706).

#### Installing and Configuring DevEco Studio

Download the latest version of [DevEco Studio](https://developer.huawei.com/consumer/en/download/). For details about how to install DevEco Studio, see [Downloading and Installing DevEco Studio](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-software-install).

#### Creating an Atomic Service Project Using DevEco Studio

For details about how to create a project, build an atomic service page, and create an atomic service widget in DevEco Studio, see [Developing Your First Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-start-overview).

#### Configuring Signing Information

You do not need to configure the signing information when using the Emulator or Previewer for debugging. If you use a real device for debugging, you must sign the HAP.

Currently, two signing modes are available:

- Automatic signing: If only one debugging device is required, you are advised to use automatic signing provided by DevEco Studio.
- Manual signing: If you use multiple debugging devices or may perform debugging with the network disconnected, you need to request a debug certificate, register a device, request a debug profile, and manually configure the signing information in AppGallery Connect.

#### (Optional) Adding a Public Key Fingerprint

When an application needs to use one or more of the following open capabilities, you need to add a public key fingerprint in advance to debug and run the application:

- Account Kit
- Health Service Kit
- In-App Purchases (IAP)
- Map Kit
- Wallet Kit

To add a public key fingerprint, perform the following steps:

1. Apply for the application certificate (.cer) and profile file (.p7b). For details, see Debugging a HarmonyOS Application or Atomic Service.
2. Add a public key fingerprint. For details, see Configuring a Public Key Fingerprint.
