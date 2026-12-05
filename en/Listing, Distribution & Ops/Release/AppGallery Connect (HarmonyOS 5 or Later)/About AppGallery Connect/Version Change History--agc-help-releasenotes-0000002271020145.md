---
title: "Version Change History"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-releasenotes-0000002271020145
fileName: agc-help-releasenotes-0000002271020145
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > About AppGallery Connect"
updated: "2026-06-01 04:04:29"
---
# Version Change History

#### 16.4.1

| AppGallery Connect 16.4.1, released on 2026-05-28 |
| --- |
| **Updated services** Added permission control for accessing the **Certificates** and **Profiles** menus and performing related operations. For details, please refer to [Editing the Permissions for a Role](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-manageaccount-0000002306610129#section1372003312568). |

#### 16.2.1

| AppGallery Connect 16.2.1, released on 2026-04-02 |
| --- |
| **Updated services** Added the Service Account mode to obtain authorization from the AppGallery Connect server. Service Accounts are more secure credentials and will replace API clients. When creating new credentials, create a Service Account instead of an API client, and switch your current API clients to Service Accounts as soon as possible. For details, please refer to [Service Account Mode](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212).App package management: Added the function of displaying the build version number (corresponding to the **buildVersion** field in the package) of the uploaded app package to distinguish different test sub-versions of the same major version. For details, please refer to [Submitting Your Package](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368#section202621726164613).Version history: Moved the **Version history** menu to the **Release app**/**Atomic service release** section. For details, please refer to [Viewing the Version History](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-version-history-0000002236334582).Changed the **Messages** card to the **Interaction center to-do list** card, which displays the latest two unread messages (related to app review, service review, system notification, and infringement complaint). You can click a message to go to its details page. For details, please refer to [Interaction Center](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-interaction-center-0000002276985946#section217195110617). |

#### 15.4.1

| AppGallery Connect 15.4.1, released on 2026-01-22 |
| --- |
| **Updated services** Added the batch import mode for you to add devices deleted in the last year in AppGallery Connect. For details, please refer to [Deleting a Device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-delete-device-0000002248111074).Optimized the function of [using App Linking for atomic service redirection](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-applinking) as follows:Added support for creating atomic service links for unreleased atomic services.Added support for you to enter a test URL for generating the associated QR code when you create an atomic service link, to verify accuracy of the link during development. |

#### 15.3.3

| AppGallery Connect 15.3.3, released on 2025-11-25 |
| --- |
| **Updated services** Optimized the following page of AppGallery Connect:**New complaint** page for submitting an app deletion request. For details, please refer to [Deleting an App or Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-delete-0000002271413701). Added support for releasing HarmonyOS apps or atomic services for phones and tablets to PCs/2-in-1 devices by default after they pass testing. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112). |

#### 15.3.2

| AppGallery Connect 15.3.2, released on 2025-11-10 |
| --- |
| **Updated services** Optimized the UI of AppGallery Connect as follows:Changed **Apps** to **Apps and atomic services** on the home page and in the top navigation bar.Changed the second-level menu **Operate** to **Grow** for non-game atomic services. [Atomic service creation](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706#section16423184171915): Hidden the game category for atomic services as game-type atomic services cannot be released currently.Public key fingerprint configuration:Added the **Certificate name** and **Certificate type** fields to the dialog box displayed when you delete a public key fingerprint. For details, please refer to [Deleting a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section459617810019).Changed the maximum number of certificate fingerprints supported by each HarmonyOS app or atomic service to 50. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570). Introduced automatic addition of the associated release certificate fingerprint to the app or atomic service in AppGallery Connect once a release profile is created. For details, please refer to [Requesting a Release Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090).Added a prompt for you to configure the associated debug certificate fingerprint if it has not yet been added to the app or atomic service after a debug profile is created. For details, please refer to [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278).Added HarmonyOS ecosystem rule check items to the [app package](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368) validity check, helping you detect and rectify issues in advance and improve the review pass rate.Connect API: |

#### 15.3.1

| AppGallery Connect 15.3.1, released on 2025-09-24 |
| --- |
| **Updated services** Increased the maximum number of certificate fingerprints that can be added for each HarmonyOS app or atomic service to 10, and unified the entry for configuring certificate fingerprints for HarmonyOS apps and atomic service. For details, please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933). |
