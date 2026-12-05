---
title: "FIDO"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api
fileName: onlineauthentication-fido-api
lang: en
section: "Guides and API references > API references > System > Security > Online Authentication Kit > ArkTS API"
updated: "2026-12-02 12:00:34"
---
# FIDO

This module provides the local passwordless authentication capability of the FIDO Universal Authentication Framework (UAF). Biometric features are used to support passwordless sign-in, passwordless payment, and other service scenarios. You can:

1. Enable FIDO passwordless authentication.
2. Perform FIDO passwordless authentication.
3. Disable FIDO passwordless authentication.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { BusinessError } from '@kit.BasicServicesKit';
import { UIContext } from '@kit.ArkUI'
import { common } from '@kit.AbilityKit';
import { fido } from '@kit.OnlineAuthenticationKit';
```

#### ChannelBinding

Describes the transmission channel binding parameters used to verify the channel security.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serverEndPoint | string | No | Yes | Base64URL-encoded hash of the TLS server certificate. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. The length ranges from 0 to 128 characters. |
| tlsServerCertificate | string | No | Yes | Set this parameter to the Base64URL-encoded, DER-encoded TLS server certificate, if the TLS server certificate is available to the FIDO UAF client. If the data is not involved, this parameter must be absent. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. |
| tlsUnique | string | No | Yes | Set this parameter to the Base64URL-encoded TLS channel Finished structure. If the data is not involved, this parameter must be absent. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. The length ranges from 0 to 128 characters. |
| cidPubkey | string | No | Yes | Set this parameter to the Base64URL-encoded serialized JwkKey structure using UTF-8 encoding. If the client TLS stack does not provide TLS ChannelID information to the processing entity, this parameter must be absent. If TLS ChannelID information is supported by the client TLS stack but has not been signaled by the TLS (web) server, this parameter must be set to **unused**. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. The length ranges from 0 to 128 characters. |
| tokenBinding | string | No | Yes | Set this parameter to the Base64URL-encoded serialized TokenBindingID structure using UTF-8 encoding. If the client TLS stack does not provide token binding ID information to the processing entity, this parameter must be absent. If token binding ID information is supported by the client TLS stack but has not been signaled by the TLS (web) server, this parameter must be set to **unused**. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. The length ranges from 0 to 128 characters. |

#### UAFMessage

Describes the UAF dictionary object, which contains the raw UAF protocol message and additional data.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uafProtocolMessage | string | No | No | UAF protocol message. The length is subject to restrictions defined by different third-party servers. Note that if the message contains fields such as **challenge** and **transaction**, the Trusted App (TA) request message containing these fields must not exceed 2048 bytes. |
| additionalData | string | No | Yes | UAF additional data. The length is subject to restrictions defined by different third-party servers. By default, this parameter is left empty. The value of this parameter must be a JSON string in the format of {"key": value}. - When the key is set to **isGuideToSetBiometrics**, it indicates whether to use the system redirection capability to guide users to configure biometric features if they have not done so. The value can be set to **true** or **false**. - **true**: yes - **false**: no When **isGuideToSetBiometrics** is not passed, the system redirection capability will not be used. **Since:** 6.0.0(20) - When the key is set to **navigationButtonText**, you can customize the authentication mode. If the biometric authentication fails and the user taps the button for switching the authentication mode, your app will be instructed to launch the custom authentication page. - The value can be set to any text to enable the custom authentication function, and the passed text will be displayed on the button for switching the authentication mode. When **navigationButtonText** is not passed, the custom authentication function will not be used. **Since:** 6.0.1(21) - If **key** is set to **algorithmMode**, developers can select a cryptographic algorithm mode. - Currently, the value can be **default** or **SM**. - **default**: The default international cryptographic algorithm supported by the FIDO standards is used. - **SM**: The FIDO standards support Chinese cryptographic algorithms. If this value is passed, the Chinese SM algorithm is used. If **algorithmMode** is not passed, the default international cryptographic algorithm supported by the FIDO standards is used. **Since:** 6.1.0(23) - If **key** is set to **isReturnAuthLock**, the number of authentication failures exceeds the upper limit, the anti-brute-force mode is triggered, the authentication is locked, and a specific error code is returned. The value can be set to **true** or **false**. - **true**: The user identity authentication is locked, and error code 1005900018 is returned. - **false**: The user identity authentication is locked, and error code 1005900018 is not returned. If **isReturnAuthLock** is not passed, the authentication is locked and error code 1005900018 is not returned. **Since:** 26.0.0 |

**Example**

```
  // ...
  let uafMessage: fido.UAFMessage = {
    uafProtocolMessage: ", // uafProtocolMessage is the message obtained from the FIDO server.
    additionalData: JSON.stringify({
      isGuideToSetBiometrics: true,
      navigationButtonText: 'Navigation Button',
      algorithmMode: 'SM'
    }) // If additionalData is not passed, it is replaced with additionalData: ''.
  };
  console.info('uafMessage is:', uafMessage);
  // ...
```

#### Version

Describes the UAF protocol version information.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| major | number | No | No | Major version. The default value is **1**. |
| minor | number | No | No | Minor version. The default value is **0**. |

#### RgbPaletteEntry

Describes the RGB triplet palette.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| r | number | No | No | Red sample value, which ranges from 0 to 255. |
| g | number | No | No | Green sample value, which ranges from 0 to 255. |
| b | number | No | No | Blue sample value, which ranges from 0 to 255. |

#### DisplayPNGCharacteristicsDescriptor

Describes the PNG image characteristics object.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | No | No | Image width, in dpi. The value must meet the uint32 data type requirements. |
| height | number | No | No | Image height, in dpi. The value must meet the uint32 data type requirements. |
| bitDepth | number | No | No | Bit depth, in bits. The value must meet the uint8 data type requirements. |
| colorType | number | No | No | Color type. **0**: grayscale; **2**: true color; **3**: indexed color; **4**: grayscale with alpha; **6**: true color with alpha. |
| compression | number | No | No | Compression method. Currently, only the value **0** (zlib) is defined for PNG files. Other values are reserved for future use. |
| filter | number | No | No | Filter method. **0**: None; **1**: Sub; **2**: Up; **3**: Average; **4**: Paeth. |
| interlace | number | No | No | Interlace method. **0**: no interlace; **1**: Adam7. |
| plte | Array<[RgbPaletteEntry](#rgbpaletteentry)> | No | Yes | Palette entry. The default value is empty. |

#### Authenticator

Describes the authenticator object, which describes information about an available authenticator.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | Yes | No | Name of an authenticator. The length is subject to restrictions defined by different third-party servers. |
| aaid | string | Yes | No | Authenticator Attestation ID (AAID), which uniquely identifies an authenticator. The length is subject to restrictions defined by different third-party servers. The China Financial Certification Authority (CFCA) requires that the value contain nine characters. |
| description | string | Yes | No | Description of an authenticator. The length is subject to restrictions defined by different third-party servers. |
| supportedUAFVersions | Array<[Version](#version)> | Yes | No | UAF protocol version supported by an authenticator. |
| assertionScheme | string | Yes | No | Assertion encoding format. The length is subject to restrictions defined by different third-party servers. The CFCA requires that the value contain eight characters. |
| authenticationAlgorithm | number | Yes | No | Supported authentication algorithm. Currently, the ALG_SIGN_SECP256R1_ECDSA_SHA256_RAW algorithm (value: **0x0001**) is supported. |
| attestationTypes | Array<number> | Yes | No | List of supported attestation types. Currently, TAG_ATTESTATION_BASIC_FULL (value: **0x3E07**) is supported. |
| userVerification | number | Yes | No | User verification method. **2**: fingerprint **16**: face |
| keyProtection | number | Yes | No | Key protection type. Currently, KEY_PROTECTION_TEE (value: **0x0004**) is supported. |
| matcherProtection | number | Yes | No | Matcher protection type. Currently, MATCHER_PROTECTION_TEE (value: **0x0002**) is supported. |
| attachmentHint | number | Yes | No | Mode of connection between an authenticator and the FIDO user device. Currently, ATTACHMENT_HINT_INTERNAL (value: **0x0001**) is supported. |
| isSecondFactorOnly | boolean | Yes | No | Indicates whether an authenticator can only be used as a second factor. Currently, the return value is **false**, indicating no. |
| tcDisplay | number | Yes | No | Transaction confirmation display mode. Currently, TRANSACTION_CONFIRMATION_DISPLAY_ANY (value: **0x0001**) is supported. |
| tcDisplayContentType | string | Yes | No | MIME content type supported by the transaction confirmation display. Currently, text/plain is supported. |
| tcDisplayPNGCharacteristics | Array<[DisplayPNGCharacteristicsDescriptor](#displaypngcharacteristicsdescriptor)> | Yes | No | Set of PNG characteristics supported by the transaction confirmation display. |
| icon | string | Yes | No | PNG icon of an authenticator. The length is restricted by the Base64-encoded size of different PNG images. |
| supportedExtensionIDs | Array<string> | Yes | No | List of supported UAF protocol extension identifiers. |

#### DiscoveryData

Describes FIDO UAF client software status and available authenticator data.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| supportedUAFVersions | Array<[Version](#version)> | No | No | List of FIDO UAF protocol versions supported by a client. |
| clientVendor | string | No | No | Vendor of a UAF client. When the vendor is the CFCA, the value must contain four characters. |
| clientVersion | [Version](#version) | No | No | FIDO UAF client version. |
| availableAuthenticators | Array<[Authenticator](#authenticator)> | No | No | Array containing authenticator dictionaries describing the available UAF authenticators. |

#### fido.discover

discover(context: common.Context): Promise<DiscoveryData>

Discovers the authentication capability of a device and returns the authenticator data supported by the current device software. This API uses a promise to return the result.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | App context of the current ability. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[DiscoveryData](#discoverydata)> | Promise returned that resolves to authenticator data supported by the current device software. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [FIDO Passwordless Authentication Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-onlineauthentication-fido).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 801 | Device type error. Applicable versions: 21+6.0.1(21)+ |
| 1005900015 | System Interruption. |
| 1005900016 | Unknown error. |

**Example**

```
  // ...
  // To use uiContext, you need to obtain the context of the UIAbility of the screen. For each screen, you need to obtain the context only once.
  let uiContext = new UIContext();
  let context: Context = uiContext.getHostContext() as common.UIAbilityContext;
  try {
    let discoverData: fido.DiscoveryData = await fido.discover(context);
    console.info('Succeeded in doing discover, discoverData:', discoverData);
    // ...
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed to call discover. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  // ...
```

#### fido.checkPolicy

checkPolicy(context: common.Context, uafRequest: UAFMessage): Promise<void>

Checks whether the user policy is enabled. This API uses a promise to return the result.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context of an ability. |
| uafRequest | [UAFMessage](#uafmessage) | Yes | Policy and operation to be tested. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [FIDO Passwordless Authentication Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-onlineauthentication-fido).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 801 | Device type error. Applicable versions: 21+6.0.1(21)+ |
| 1005900005 | No authenticator matching the authenticator policy specified is available. |
| 1005900006 | A violation of the UAF protocol occurred. |
| 1005900015 | System Interruption. |
| 1005900016 | Unknown error. |

**Example**

```
  // ...
  // To use uiContext, you need to obtain the context of the UIAbility of the screen. For each screen, you need to obtain the context only once.
  let uiContext = new UIContext();
  let context: Context = uiContext.getHostContext() as common.UIAbilityContext;
  // Obtain the packet message from the FIDO server.
  let uafMessage: fido.UAFMessage = {
    uafProtocolMessage: '{\"header\":{\"upv\":{\"major\":1,\"minor\":0},\"op\":\"Reg\",\"appID\":\"\",\"serverData\":\"xxx\",\"exts\":[{\"id\":\"downloadCer\",\"data\":\"pkcs10\",\"fail_if_unknown\":false}]},\"challenge\":\"bB5D8JaaXskeEMau7Zuffybppbcb4S6_iszUTz5T6n0\",\"username\":\"testName100_2_10\",\"policy\":{\"accepted\":[[{\"aaid\":[\"xxx\"],\"attachmentHint\":1,\"authenticationAlgorithms\":[99],\"authenticatorVersion\":1}]]}}', // uafProtocolMessage is the message obtained from the FIDO server.
    additionalData: '{"isGuideToSetBiometrics":true}'
  };
  try {
    await fido.checkPolicy(context, uafMessage);
    console.info('Succeeded in doing checkPolicy.');
    // ...
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed to call checkPolicy. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  // ...
```

#### fido.processUAFOperation

processUAFOperation(context: common.Context, uafRequest: UAFMessage, channelBindings?: ChannelBinding): Promise<UAFMessage>

User UAF operation API, which processes UAF protocol messages. This API uses a promise to return the result.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context of an ability. |
| uafRequest | [UAFMessage](#uafmessage) | Yes | [UAFMessage](#uafmessage) used by the FIDO client software. |
| channelBindings | [ChannelBinding](#channelbinding) | No | Transmission channel binding parameters used to verify the channel security. By default, this parameter is left empty. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[UAFMessage](#uafmessage)> | Promise returned that resolves to a UAFMessage object containing signed response data. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [FIDO Passwordless Authentication Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-onlineauthentication-fido).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 801 | Device type error. Applicable versions: 21+6.0.1(21)+ |
| 1005900003 | User cancels. |
| 1005900005 | No authenticator matching the authenticator policy specified is available. |
| 1005900006 | A violation of the UAF protocol occurred. |
| 1005900007 | No Facet_ID is registered. |
| 1005900009 | The authenticator denies access to the generated request. |
| 1005900014 | The user does not record biometric features or the authentication module is abnormal. |
| 1005900015 | System Interruption. |
| 1005900016 | Unknown error. |
| 1005900017 | Switched to the custom authentication process. Applicable versions: 21+6.0.1(21)+ |
| 1005900018 | Authentication is locked out. Applicable versions: 26.0.0+ |

**Example**

```
  // ...
  // To use uiContext, you need to obtain the context of the UIAbility of the screen. For each screen, you need to obtain the context only once.
  let uiContext = new UIContext();
  let context: Context = uiContext.getHostContext() as common.UIAbilityContext;
  // Obtain the packet message from the FIDO server.
  let uafMessage: fido.UAFMessage = {
    uafProtocolMessage: ", // uafProtocolMessage is the message obtained from the FIDO server.
    additionalData: '{"navigationButtonText": "Use another authentication mode"}' // This is an optional field. If you want to enable the custom authentication function, pass the text.
  };
  let channelBinding: fido.ChannelBinding = {};
  try {
    let messageResp = await fido.processUAFOperation(context, uafMessage, channelBinding);
    console.info('Succeeded in doing processUAFOperation, messageResp:', JSON.stringify(messageResp));
    // ...
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed to call processUAFOperation. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  // ...
```

#### fido.notifyUAFResult

notifyUAFResult(context: common.Context, uafResponse: UAFMessage): Promise<void>

Notifies a FIDO authenticator of the enabling result of FIDO passwordless authentication. This API uses a promise to return the result.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Security.FIDO

**Since:** 4.1.0(11)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context of an ability. |
| uafResponse | [UAFMessage](#uafmessage) | Yes | UAF response message. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [FIDO Passwordless Authentication Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-onlineauthentication-fido).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 801 | Device type error. Applicable versions: 21+6.0.1(21)+ |
| 1005900006 | A violation of the UAF protocol occurred. |
| 1005900015 | System Interruption. |
| 1005900016 | Unknown error. |

**Example**

```
  // ...
  // To use uiContext, you need to obtain the context of the UIAbility of the screen. For each screen, you need to obtain the context only once.
  let uiContext = new UIContext();
  let context: Context = uiContext.getHostContext() as common.UIAbilityContext;
  // Obtain the packet message from the FIDO server.
  let uafMessage: fido.UAFMessage = {
    uafProtocolMessage: '{\"header\":{\"upv\":{\"major\":1,\"minor\":0},\"op\":\"Reg\",\"appID\":\"\",\"serverData\":\"xxx\",\"exts\":[{\"id\":\"downloadCer\",\"data\":\"pkcs10\",\"fail_if_unknown\":false}]},\"challenge\":\"bB5D8JaaXskeEMau7Zuffybppbcb4S6_iszUTz5T6n0\",\"username\":\"testName100_2_10\",\"policy\":{\"accepted\":[[{\"aaid\":[\"xxx\"],\"attachmentHint\":1,\"authenticationAlgorithms\":[99],\"authenticatorVersion\":1}]]}}', // uafProtocolMessage is the message obtained from the FIDO server.
    additionalData: '{"isGuideToSetBiometrics":true}'
  };
  try {
    await fido.notifyUAFResult(context, uafMessage);
    console.info('Succeeded in doing notifyUAFResult.');
    // ...
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    console.error(`Failed to call notifyUAFResult. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  // ...
```
