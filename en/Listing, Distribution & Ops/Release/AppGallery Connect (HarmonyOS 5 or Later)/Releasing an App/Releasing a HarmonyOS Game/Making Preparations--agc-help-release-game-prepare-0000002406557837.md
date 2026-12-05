---
title: "Making Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-prepare-0000002406557837
fileName: agc-help-release-game-prepare-0000002406557837
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS Game"
updated: "2026-07-16 01:36:21"
---
# Making Preparations

Learn about the release rules and prepare game assets in advance to quickly pass the game release review.

#### Learning About the Review Rules

Read [AppGallery Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50104) and [App Review FAQs](https://developer.huawei.com/consumer/en/doc/app/50106) carefully to learn about the rules and requirements for releasing a game to AppGallery.

#### Preparing the Game Package

| Item | Description |
| --- | --- |
| APP package name | The value of **bundleName** configured in the package must be the same as that you have set when [creating the HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) in AppGallery Connect. |
| APP package signature | When building a release package in DevEco Studio, you need to manually sign the package using the [release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) and [release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) you have requested. |
| APP package public key fingerprint | A public key fingerprint is a digest of the app signing certificate (.cer file) and is used to verify game authenticity. Configure the release certificate fingerprint. For details, please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933). |
| APP package size | The size cannot exceed 4 GB. |
| Game name | The name must be the same as game name displayed after package installation. |
| Huawei services | Your game must integrate the [game sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-gamelogin) feature. |

#### Preparing Game Information and Assets

| Item | Description |
| --- | --- |
| Localized information | Prepare game assets such as the game icon, screenshots, and introduction videos in the supported languages. For details, please refer to [Asset Specifications](https://developer.huawei.com/consumer/en/doc/agc-help-app-visual-asset-spec-0000002277607976). |
| Privacy statement | If your game does not have a dedicated website for its privacy statement, we provide the privacy statement hosting service. Generate a privacy statement for your game by referring to [Configuring a Privacy Statement (for a HarmonyOS App)](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-app-0000002282162168).Generate a user agreement for your game by referring to [Configuring a User Agreement](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-user-agreement-0000002282265450). |
| Game copyright and publication approval documents | Prepare the game copyright and publication approval documents. For details, please refer to the [requirements](https://developer.huawei.com/consumer/en/doc/80301#h1-1667962341145-0). |
| In-app products | If there are any digital product types that have not been reviewed, add them. For details, please refer to [Digital Products](https://developer.huawei.com/consumer/en/doc/app/digital-products-0000002005836556). |
| Review information | Reviewers need to test your game. If your game has special requirements, for example, it needs to connect to a device or run in a special environment during testing, you need to prepare self-test files, such as test screen recordings (.mp4) or guide documents (.docx). The requirements are as follows: A single .docx file cannot exceed 15 MB. There is no size limit for .mp4 files.You can upload up to five files, with a total size of no more than 500 MB. |

#### Completing Other Preparations

| Item | Description |
| --- | --- |
| BizID verification | After obtaining the BizID (game filing identifier) from the online game anti-addiction identity verification system, configure the BizID in AppGallery Connect. |
| Android game association | If a game for HarmonyOS 5.0 or later has a corresponding Android version, the two versions must be associated. After the association is successful, if the device system is updated to HarmonyOS 5.0 or later, the system can quickly replace the Android game on the device with the game for HarmonyOS 5.0 or later. |
