---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-passkey-intro
fileName: onlineauthentication-passkey-intro
lang: en
section: "Guides and API references > Guides > System > Security > Online Authentication Kit > Passwordless Authentication > Passkeys"
updated: "2026-12-02 11:53:23"
---
# Overview

A passkey is an authentication credential based on the [FIDO2 standard protocol](https://fidoalliance.org/passkeys/) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)) for simple and secure sign-in. With a passkey, users can sign in to apps or websites using their fingerprint, their face, or their phone's unlock PIN. Compared with traditional passwords, passkeys offer greater convenience and enhanced security. For more information about FIDO, see [FIDO Specifications](https://fidoalliance.org/specifications-overview/) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)).

Since HarmonyOS 6.0.0 (20), the passkey feature is added to Online Authentication Kit to support the following capabilities:

- Passkey registration: A passkey for an app or website can be created on a local device, using a user's authentication factors (such as their face, fingerprint, or PIN) as the platform authenticator.
- Local passwordless authentication: A passkey can be used for passwordless authentication during app or website sign-in on the local device, using a user's authentication factors (such as their face, fingerprint, or PIN) as the platform authenticator.
- Cross-device authentication through QR code scanning: A mobile device with a registered passkey can function as a roaming authenticator for passwordless sign-in to apps or websites on another device through cross-device QR code scanning.

#### Use Cases

The following describes the application scenarios.

#### Registering a Passkey

To enable easy, fast, and secure sign-in to local apps or websites, you can create a passkey for users through the passkey registration capability of the passkey service.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/HucpaT4ORLWnI8oTQ_JGhg/en-us_image_0000002800269766.png?HW-CC-KV=V1&HW-CC-Date=20261205T130435Z&HW-CC-Expire=31536000000&HW-CC-Sign=1059139D94B75F9B819C3806237AB5C06D0D442F1483B4AB95552B8BE67C8DA8)

#### Using a Passkey to Sign In to an App or Website on the Local Device

To authenticate a user who wants to sign in to an app or website, you can use the local passwordless authentication capability of the passkey service.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/EoCC6mWgTaaGrUm0xbk45g/en-us_image_0000002800109830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130435Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACAB1169258C3434AFE16C42633587F86BE4A403A1EAF2D636558A6A465F1B85)

#### Scanning a QR Code to Sign In to an App or Website on Another Device

To authenticate a user who wants to sign in to an app or website on another device, you can use the cross-device authentication capability of the passkey service through QR code scanning.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/1oopj7evQl686_qQS3RAvA/en-us_image_0000002828549725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130435Z&HW-CC-Expire=31536000000&HW-CC-Sign=55E8A446F5E10E87CF850D9BE31246FC6A88BEAB1507F867497C16BBD89D8D35)

To support the preceding scenarios, you need to deploy a FIDO server that complies with FIDO2 standards.

#### Constraints

This function can be used only when the following conditions are met:

- Your services must adopt the protocols that comply with FIDO2 standards, and you need to deploy a FIDO2-compliant FIDO server.
- Mobile devices must support biometric features (fingerprints or 3D faces). Check whether a mobile device supports the ATL4 authentication trust level.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { userAuth } from '@kit.UserAuthenticationKit';
  
  try {
    // Example: Check whether the device supports the ATL4 authentication trust level for facial recognition.
    userAuth.getAvailableStatus(userAuth.UserAuthType.FACE, userAuth.AuthTrustLevel.ATL4);
    console.info('current auth trust level is supported');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`current auth trust level is not supported. Code is ${err?.code}, message is ${err?.message}`);
  }
  ```
- The passkey service requires an Internet connection and Bluetooth to provide a complete online identity authentication service. Before calling this service's APIs, your app must explicitly inform users that the passkey service will use an Internet connection and Bluetooth, and obtain user consent.
- According [FIDO Specifications](https://fidoalliance.org/specifications-overview/) (see [website link disclaimer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-website-disclaimer)), the passkey service needs to upload user nickname and identifier information in apps to a network relay server, for use in cross-device authentication through QR code scanning, to implement authentication data communication between two devices. Before calling an API of this service, an app must explicitly notify users of the collected personal data and obtain users' consent. For details, see [Personal Data Processing Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-personal-data-processing-description).

#### Service Process

**Registration Process**

1. An app or a browser integrates the passkey module of Online Authentication Kit and sends a registration request to the FIDO server.
2. The FIDO server returns the registration information (such as a challenge) to the app. The app assembles the registration message and uses the passkey service for registration.
3. After successful user verification by the authenticator, the passkey service generates a credential key pair. It then uses the preset private key to sign the generated public key and registration information (such as the challenge).
4. The passkey service returns the signature to the app. The app sends the signature to the FIDO server for registration.
5. The FIDO server verifies the signature, stores the public key, and returns the processing result to the app.

**Authentication Process**

1. An app or a browser integrates the passkey module of Online Authentication Kit and sends an authentication request to the FIDO server.
2. The FIDO server returns the authentication information (such as a challenge) to the app. The app assembles the authentication message and uses the passkey service for authentication.
3. After successful user verification by the authenticator, the passkey service uses the stored private key to sign the authentication information (such as a challenge).
4. The passkey service returns the signature to the app. The app sends the signature to the FIDO server for authentication.
5. The FIDO server verifies the signature and returns the processing result to the app.
