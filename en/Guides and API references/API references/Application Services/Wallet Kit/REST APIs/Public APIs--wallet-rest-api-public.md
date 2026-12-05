---
title: "Public APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-public
fileName: wallet-rest-api-public
lang: en
section: "Guides and API references > API references > Application Services > Wallet Kit > REST APIs"
updated: "2026-12-02 11:54:58"
---
# Public APIs

#### Obtaining an Access Token

This API is used to obtain an access token. Each HTTPS request sent to the HUAWEI Wallet server needs to contain an access token, which will be verified by the HUAWEI Wallet server.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server -> HUAWEI Wallet server
- **URL**: https://oauth-login.cloud.huawei.com/oauth2/v3/token
- **Data format**:
  Request: Content-Type: application/x-www-form-urlencoded
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Request data type. The value is **application/x-www-form-urlencoded**. |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| grant_type | Yes | String | Permission grant mode. Set this parameter to **client_credentials**, which indicates the client credential mode. |
| client_id | Yes | String | Client ID generated during [app development preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview). You can obtain the value by choosing **Project settings** > **General information** and then finding **App ID** in the **App information** area. |
| client_secret | Yes | String | Client secret allocated to the client ID during [app development preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview). You can obtain the value by choosing **Project settings** > **General information** and then finding **Client secret** in the **App information** area. |

#### Request Example

```
POST /oauth2/v3/token HTTP/1.1
Content-Type: application/x-www-form-urlencoded
grant_type=client_credentials&client_id=<Client ID>&client_secret=<Client secret>
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Response data type. The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| token_type | Yes | String | Token type. The value is always **Bearer**. |
| access_token | Yes | String | Access token. |
| expires_in | No | Long | Access token validity period, in seconds. The default value is 3600 seconds (that is, 60 minutes). |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "access_token": "<Returned access token>",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

#### Call Example

```
public static String getToken(String clientId, String clientSecret) {
    HttpHeaders header = new HttpHeaders();
    header.setContentType(MediaType.APPLICATION_FORM_URLENCODED);

    MultiValueMap<String, String> map = new LinkedMultiValueMap<>();
    map.add("grant_type", "client_credentials");
    map.add("client_id", clientId);
    map.add("client_secret", clientSecret);

    String tokenUrl = ConfigUtil.instants().getValue("gw.tokenUrl");

    HttpEntity<MultiValueMap<String, String>> entity = new HttpEntity<>(map, header);
    ResponseEntity<JSONObject> exchange =
        REST_TEMPLATE.exchange(tokenUrl, HttpMethod.POST, entity, JSONObject.class);

    JSONObject response = exchange.getBody();
    if (response == null) {
        throw new NullPointerException("Get null token response.");
    }
    String accessToken = response.getString("access_token");
    if (Strings.isEmpty(accessToken)) {
        throw new NullPointerException("Get null access token.");
    }
    return accessToken;
}
```

#### Device Authentication

This API is used to request your server to authenticate the authorization certificate after pre-personalization. The authentication request is forwarded by the HUAWEI Wallet server, and the request body contains the applet's identity public key and its corresponding signature issued by the HUAWEI Wallet server.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: https://{webServiceURL}/v1/passes/registrations
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

**webServiceURL** indicates the domain name of your server.

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Request data type. The value is **application/json;charset=UTF-8**. |
| Authorization | Yes | String | Token value in the **linkDevicePass** parameter passed to [apply for an ICCE vehicle key](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#applying-for-an-icce-car-key). The token is used to check whether the request is valid. |

**Request Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| requestBody | passTypeIdentifier | String | Yes | Service ID registered when applying for Wallet Kit in AppGallery Connect. |
| requestBody | serialNumber | String | Yes | ID of the vehicle key pass on the HUAWEI Wallet server, which is used by the issuer to identify a specific pass record during callback. |
| requestBody | passVersion | String | No | **Pass** version, which is always **10.0**. |
| requestBody | userDeviceId | String | Yes | Unique identifier combining the user account and device ID. |
| requestBody | transId | String | Yes | Unique request ID, which is a random number. |
| requestBody | openId | String | No | OpenID of a HUAWEI ID, which is used by the pass issuer to associate with the HUAWEI ID. |
| signature | - | String | Yes | Signature of the SHA-256 hash value of **requestBody**, created by using the applet's identity private key. The signature algorithm is SHA256withECDSA (for campus cards) or SHA256WithRSAandMGF1 (for other cards). |
| certificate | signature | String | Yes | Signature value generated for the public key by the HUAWEI Wallet server using the private key. When receiving the request, your server needs to use the public key provided by the HUAWEI Wallet server to authenticate the signature. |
| certificate | publicKey | String | Yes | Identity public key of the applet. |

#### Request Example

```
POST /v1/passes/registrations HTTP/1.1
Content-Type: application/json;charset=UTF-8
Authorization: Bearer bKyECwrVGw********************e
{
  "requestBody": {
    "passTypeIdentifier": "hwpass.xxx.xxx.xxx",
    "passVersion": "10.0",
    "serialNumber": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "transId": "16198381994485116358",
    "userDeviceId": "xxx",
    "openId": "xxx"
  },
  "certificate": {
    "publicKey": "xxx",
    "signature": "xxx"
  },
  "signature": "xxx"
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Response data type. The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| Httpstatus | - | String | Yes | HTTP status code of the API. For details about the handling methods, please refer to [REST API Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-error-code). |
| response | certificate | Certificate | No | Certificate returned after **publicKey** is signed by your server using the private key generated during the Wallet Kit application process. |

**Certificate Parameters**

| Certificate Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| signature | String | Yes | Signature value generated for the public key by the HUAWEI Wallet server using the private key. When receiving the request, your server needs to use the public key provided by the HUAWEI Wallet server to authenticate the signature. |
| publicKey | String | Yes | Identity public key of the applet. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "httpStatus": "0",
  "response": {
    "certificate": {
      "signature": "xxx",
      "publicKey": "xxx"
    }
  }
}
```

#### Call Example of Your Server

For details about the complete call example, please refer to [Wallet Kit NFC Capability Sample Code](https://gitcode.com/harmonyos_samples/wallet-kit-sample-code-severdemo-nfc-java).

```
public RegistrationsResponse dealWithRegisterRequest(String token, RegistrationsRequest request) {
    RegistrationsResponse response = new RegistrationsResponse();
    if (token == null) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }
    if (!ParamChecker.isValidRegistrationsRequest(request)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }
    Certificate walletCertificate = request.getCertificate();
    if (!verifyWalletCert(walletCertificate)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }

    if (!ParamChecker.hashSignatureCheck(request.toJsonString(), request.getSignature(),
            appletAuthPublicKey, DataConvertUtil.SIGN_MODE_SHA256_RSA_MGF1)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }

    String userDeviceId = request.getRequestBody().getUserDeviceId();
    response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_OK));
    Response responseBody = new Response();
    Certificate serverCert = PassData.getServerCert(appletAuthPublicKey);
    responseBody.setCertificate(serverCert);
    response.setResponse(responseBody);
    deviceIdCertMap.put(userDeviceId, serverCert);
    return response;
}
```

#### Obtaining a Personalization Data Token

This API is used to obtain a personalization data token from your server. The request is forwarded by the HUAWEI Wallet server. The token will be used to calculate the hash value in the personalization data request.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: https://{webServiceURL}/v1/passes/requestPersonalizeToken
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Request data type. The value is **application/json;charset=UTF-8**. |
| Authorization | Yes | String | Token value in the **linkDevicePass** parameter passed to [apply for an ICCE vehicle key](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-carkey#applying-for-an-icce-car-key). The token is used to check whether the request is valid. |

**Request Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| requestBody | passTypeIdentifier | String | Yes | Service ID registered when applying for Wallet Kit in AppGallery Connect. |
| requestBody | serialNumber | String | Yes | ID of the vehicle key pass on the HUAWEI Wallet server, which is used by the issuer to identify a specific pass record during callback. |
| requestBody | passVersion | String | No | **Pass** version, which is always **10.0**. |
| requestBody | userDeviceId | String | Yes | Unique identifier combining the user account and device ID. |
| requestBody | transId | String | Yes | Unique request ID, which is a random number. |
| signature | - | String | Yes | Signature of the SHA-256 hash value of **requestBody**, created by using the applet's identity private key. The signature algorithm is SHA256withECDSA (for campus cards) or SHA256WithRSAandMGF1 (for other cards). |
| certificate | signature | String | Yes | Signature of the certificate returned by the [device authentication](#device-authentication) API. Your server signs the identity public key of the applet using the private key generated when applying for Wallet Kit. |
| certificate | publicKey | String | Yes | Identity public key of the applet in the certificate returned by the [device authentication](#device-authentication) API. |

#### Request Example

```
POST /v1/passes/requestPersonalizeToken HTTP/1.1
Content-Type: application/json;charset=UTF-8
Authorization: Bearer bKyECwrVGw********************e
{
  "requestBody": {
    "passTypeIdentifier": "hwpass.xxx.xxx.xxx",
    "passVersion": "10.0",
    "serialNumber": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "transId": "16198381994485116358",
    "userDeviceId": "xxx"
  },
  "certificate": {
    "publicKey": "xxx",
    "signature": "xxx"
  },
  "signature": "xxx"
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Response data type. The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| Httpstatus | - | String | Yes | HTTP status code of the API. For details about the handling methods, please refer to [REST API Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-error-code). |
| response | token | String | Yes | Personalization token. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "httpStatus": "0",
  "response": {
    "token": "sp.token.1619838979341"
  }
}
```

#### Call Example of Your Server

For details about the complete call example, please refer to [Wallet Kit NFC Capability Sample Code](https://gitcode.com/harmonyos_samples/wallet-kit-sample-code-severdemo-nfc-java).

```
public RequestTokenResponse dealWithTokenRequest(RequestTokenRequest request) {
    RequestTokenResponse response = new RequestTokenResponse();
    String userDeviceId = request.getRequestBody().getUserDeviceId();
    Certificate spCertFromRequest = request.getCertificate();
    if (CommonUtils.isStringEmpty(userDeviceId) || !ParamChecker.checkSpServerCertificate(spCertFromRequest)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }
    Certificate cachedCert = deviceIdCertMap.get(userDeviceId);
    if (cachedCert == null) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }
    if (!ParamChecker.hashSignatureCheck(request.toJsonString(), request.getSignature(),
            appletAuthPublicKey, DataConvertUtil.SIGN_MODE_SHA256_RSA_MGF1)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }
    response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_OK));
    Response responseBody = new Response();
    String personalizeToken = PassData.getPersonalizeToken();
    responseBody.setToken(personalizeToken);
    deviceIdTokenMap.put(userDeviceId, personalizeToken);
    response.setResponse(responseBody);
    return response;
}
```

#### Obtaining Personalization Data

This API is used by HUAWEI Wallet to obtain personalization data from your server. The request is forwarded by the HUAWEI Wallet server.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: https://{webServiceURL}/v1/passes/requestPersonalize
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Request data type. The value is **application/json;charset=UTF-8**. |
| Authorization | Yes | String | Token value returned by the API for [obtaining a personalization data token](#obtaining-a-personalization-data-token). The token is used to check whether the request is valid. |

**Request Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| requestBody | cardSEId | String | Yes | Unique ID of an applet, which can be used to distribute the vehicle key. |
| requestBody | passTypeIdentifier | String | Yes | Service ID registered when applying for Wallet Kit in AppGallery Connect. |
| requestBody | serialNumber | String | Yes | ID of the vehicle key pass on the HUAWEI Wallet server, which is used by the issuer to identify a specific pass record during callback. |
| requestBody | passVersion | String | No | **Pass** version, which is always **10.0**. |
| requestBody | userDeviceId | String | Yes | Unique identifier combining the user account and device ID. |
| requestBody | personalizePublicKey | String | Yes | Personalized public key of the applet, which is used to encrypt personalization data field values. |
| requestBody | personalizeCert | String | Yes | Signature of **personalizePublicKey**, created by using the applet's identity private key. |
| requestBody | personalizeCertType | String | Yes | Fixed value. The private-key signature is used by default. |
| requestBody | transPublicKey | String | Yes | Transaction public key, which is used to encrypt the returned symmetric key and make a digital envelope for the returned data. |
| requestBody | transId | String | Yes | Transaction ID, which is used to combine the returned symmetric key. |
| signature | - | String | Yes | Signature of the SHA-256 hash value of **requestBody**, created by using the applet's identity private key. The token obtained by calling the API for [obtaining a personalization data token](#obtaining-a-personalization-data-token) is used as a key value in **requestBody** for hash value calculation. The signature algorithm is SHA256withECDSA (for campus cards) or SHA256WithRSAandMGF1 (for other cards). |
| certificate | signature | String | Yes | Signature of the certificate returned by the [device authentication](#device-authentication) API. Your server signs the identity public key of the applet using the private key generated when applying for Wallet Kit. |
| certificate | publicKey | String | Yes | Identity public key of the applet in the certificate returned by the [device authentication](#device-authentication) API. |

#### Request Example

```
POST /v1/passes/requestPersonalize HTTP/1.1
Content-Type: application/json;charset=UTF-8
Authorization: Bearer bKyECwrVGw********************e
{
  "requestBody": {
    "cardSEId": "xxxxxxxxxxxxxxxx",
    "personalizeCert": "xxx",
    "personalizeCertType": "",
    "personalizePublicKey": "xxx",
    "transPublicKey": "xxx",
    "passTypeIdentifier": "hwpass.xxx.xxx.xxx",
    "passVersion": "10.0",
    "serialNumber": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "transId": "858947076d58a5e66ee22b9ed1c43c4d",
    "userDeviceId": "xxx"
  },
  "certificate": {
    "publicKey": "xxx",
    "signature": "xxx"
  },
  "signature": "xxx"
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Response data type. The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parent Node Parameter | Subnode Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- | --- |
| Httpstatus | - | String | Yes | HTTP status code of the API. For details about the handling methods, please refer to [REST API Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-error-code). |
| response | encryptSessionKey | String | Yes | Session key encrypted by your server using **transPublicKey** in the request. The fields involved in encryption using Base64 encoding are described as follows: The AES-128 values of **aesKey** and **aesIv** are generated by your server and are used to generate **encryptAppletPersonalizeFields** and **encryptDevicePass** after encryption. The values of **transId**, **aesKey**, and **aesIv** are concatenated in sequence and then encrypted using **transPublicKey** in the request. The result is encoded by Base64 to generate **encryptSessionKey**. Encryption algorithm: RSA/ECB/OAEPWithSHA-256AndMGF1Padding. |
| response | encryptDevicePass | String | No | Empty string. |
| response | encryptAppletPersonalizeFields | String | Yes | Personalization data parameters of the applet, used for authentication and data encryption and decryption during Bluetooth/NFC pass swiping. The parameters are encrypted by your server using the generated session key. The value is then encoded by Base64. |
| signature | - | String | Yes | Signature value generated by signing the hash value of the response using the private key of your server. The private key must be paired with the value of **spPublicKey** in the **linkDevicePass** parameter delivered during pass activation. |

| encryptAppletPersonalizeFields Subnode Parameter | Type | Mandatory | Storage Format | Description |
| --- | --- | --- | --- | --- |
| temp_key | String | Yes | - | Plaintext of AES-128 key, left padded with a fixed hexadecimal string **34810233** and then encrypted using **appletPublicKey**. The AES-128 key contains 16 bytes and is used to encrypt **CardId** and **cardPrivateInfo**. The encryption algorithm is RSA/NONE/OAEPWithSHA1AndMGF1Padding. |
| temp_iv | String | Yes | - | AES-128 IV encrypted using **appletPublicKey**, which contains 16 bytes and is used by the applet to decrypt the pass data. The encryption algorithm is RSA/NONE/OAEPWithSHA1AndMGF1Padding. |
| card_id | String | Yes | 9F3B + Lc + CardId | Unique ID of a pass provided by the pass issuer, which contains 16 bytes. The ID is stored in TLV format, where **T=9F3B** indicates the data type, **Lc=10** specifies the length as 16 bytes, and **V** represents the pass ID. Before encryption, the plaintext is padded with 0x80 followed by 0x00 until the length is a multiple of 16 bytes. The entire TLV is then encrypted using **aesKey** and **aesIv**, and the result is converted into a hexadecimal string. The CBC encryption mode is used and the encryption algorithm is AES/CBC/NoPadding. |
| card_key | String | Yes | - | Issuer-assigned pass key, which contains 16 bytes and is used to calculate **SessionKey**. Each pass supports one key. The key is left padded with **34010133**, and then the entire string is converted into a hexadecimal string and encrypted using **appletPublicKey**. The encryption algorithm is RSA/NONE/OAEPWithSHA1AndMGF1Padding. |
| card_info | String | Yes | 9F05 + Lc + CardInfo1 + 9F31 + Lc + CardAuthParameter | Issuer-defined private information of the pass, which can be read before authentication (**GetProcessData** step) and stored in TLV format (with multiple TLV records combined). Before encryption, the TLV plaintext is padded with 0x80 followed by 0x00 until the length is a multiple of 16 bytes. The result is encrypted using **aesKey** and **aesIv**, and then converted into a hexadecimal string. The CBC encryption mode is used and the encryption algorithm is AES/CBC/NoPadding. **CardInfo1** supports up to 150 bytes. If the length exceeds 127 bytes, the **Lc** field needs to use two-byte encoding. The first byte is fixed at 0x81. For example, if **CardInfo1** contains exactly 150 bytes, **Lc** is 0x81 0x96. **CardAuthParameter** supports up to 30 bytes. |
| card_privateInfo | String | Yes | - | Issuer-defined private information of a pass, such as the validity period and permissions. The information is read after authentication and parsed by your server. Before encryption, the plaintext is padded with 0x80 followed by 0x00 until the length is a multiple of 16 bytes. The result is encrypted using **aesKey** and **aesIv**, and then converted into a hexadecimal string. The CBC encryption mode is used and the encryption algorithm is AES/CBC/NoPadding. |
| card_key_iv | String | Yes | Lc + CardKeyIV | Session key negotiated in the transaction process (which needs to be delivered to the vehicle synchronously). The value contains 16 bytes. If you do not need to use this value, pass zeros for all bytes. |

For the **encryptAppletPersonalizeFields** data of a campus card, ECDH is used for key agreement and AES-GCM is used for data encryption. The key derivation process based on the ECDH shared secret is as follows:

1. Your server generates an ephemeral ECC-256 key pair (using the secp256r1 curve) to get the ephemeral public key eccPK and the ephemeral private key.
2. Your server uses the ephemeral private key and personalizePublicKey (applet personalization public key) carried in the request to perform ECDH key agreement to obtain sharedSecret.
3. Your server uses the KDF algorithm to derive the AES key. Specifically, it concatenates sharedSecret, 0x00000001, and eccShareInfo, performs SHA-256 hashing on the concatenated data, and then uses the first 16 bytes of the hash output as the AES-128 key.
4. The applet uses its own ECC private key and eccPK in eccParam to perform ECDH key agreement, and derives the identical AES key using the same KDF algorithm together with eccShareInfo.

| encryptAppletPersonalizeFields Subnode Parameter for a Campus Card | Type | Mandatory | Description |
| --- | --- | --- | --- |
| card_id | String | Yes | **CardId** encrypted using AES-GCM. The 16-byte plaintext **CardId** is encrypted with AES/GCM/NoPadding, using **aesKey** derived from ECDH key agreement and a randomly generated 12-byte IV. The encryption result format is as follows: **L** (1 byte, fixed at **0x0C**) + IV (12 bytes) + ciphertext + GCM tag (16 bytes). The entire result is then hex-encoded. |
| card_key | String | Yes | Card key encrypted using AES-GCM. The plaintext consists of a 4-byte prefix (**18010133**) and a 16-byte CMAC value (calculated from **cardSEId** and **cardKeyRoot**). The AES/GCM/NoPadding algorithm is used for encryption, together with **aesKey** derived from ECDH key agreement and a randomly generated 12-byte IV. The format of the encrypted result is the same as that of **card_id**. |
| card_privateInfo | String | Yes | Private card information encrypted using AES-GCM. The plaintext is private information in TLV format (such as the ID number, **serialNumber**, and face key). The AES/GCM/NoPadding algorithm is used for encryption, together with **aesKey** derived from ECDH key agreement and a randomly generated 12-byte IV. The format of the encrypted result is the same as that of **card_id**. |
| ecc_param | String | Yes | ECDH parameter used by the applet to derive the identical **aesKey**. The format is as follows: **C341** + **eccPK** (65-byte uncompressed public key, consisting of a **04** prefix, 32-byte X coordinate, and 32-byte Y coordinate) + **C410** + **eccShareInfo** (16-byte random number). The applet performs ECDH key agreement using its own ECC private key and **eccPK**, and then derives **aesKey** using KDF (SHA-256) together with **eccShareInfo**. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "httpStatus": "0",
  "response": {
    "encryptDevicePass": "xxx",
    "encryptAppletPersonalizeFields": "xxx",
    "encryptSessionKey": "xxx"
  },
  "signature": "xxx"
}
```

#### Call Example of Your Server

For details about the complete call example, please refer to [Wallet Kit NFC Capability Sample Code](https://gitcode.com/harmonyos_samples/wallet-kit-sample-code-severdemo-nfc-java).

```
public PersonalizeResponse dealWithPersonalizeDataRequest(String token, PersonalizeRequest request) {
    PersonalizeResponse response = new PersonalizeResponse();
    RequestBody requestBody = request.getRequestBody();
    String userDeviceId = requestBody.getUserDeviceId();
    Certificate spCertFromRequest = request.getCertificate();
    String cachedToken = deviceIdTokenMap.remove(userDeviceId);
    if (cachedToken == null || !cachedToken.equals(token)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }
    if (CommonUtils.isStringEmpty(userDeviceId) || !ParamChecker.checkSpServerCertificate(spCertFromRequest)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }

    Certificate cachedCert = deviceIdCertMap.get(userDeviceId);
    if (cachedCert == null) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_PARAM_ERROR));
        return response;
    }
    if (!ParamChecker.hashSignatureCheck(request.toJsonString(token), request.getSignature(),
            appletAuthPublicKey, DataConvertUtil.SIGN_MODE_SHA256_RSA_MGF1)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }
    String personalizePKSign = requestBody.getPersonalizeCert();
    byte[] srcBytes = DataConvertUtil.base64Decode(requestBody.getPersonalizePublicKey());
    if (!DataConvertUtil.checkSign(srcBytes, personalizePKSign,
            appletAuthPublicKey, DataConvertUtil.SIGN_MODE_SHA256_RSA_MGF1)) {
        response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_SIGN_ERROR));
        return response;
    }
    response.setHttpStatus(String.valueOf(Constants.RESULT_CODE_OK));
    PassDataResponse passData = getDevicePassData(requestBody);
    response.setResponse(passData);
    String passDataStr = passData.toJsonString();
    String passHashValue = DataConvertUtil.encodeSHA256(passDataStr);
    String signature = DataConvertUtil.signData(passHashValue, Constants.SERVER_SECRET_KEY);
    response.setSignature(signature);
    return response;
}
```

#### API for NFC Event Callback Notification

This API is used by the HUAWEI Wallet server to notify your server when a user uses the NFC capabilities in HUAWEI Wallet.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: NFC callback URL you provided in AppGallery Connect
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| HMSSignType | Yes | String | Signing method. The value is always **SHA256WithRSA/PSS**. |
| HMSSign | Yes | String | Signature. |
| Version | Yes | String | Callback API version. The value is always **V2**. |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| eventId | Yes | String | Event ID. This parameter can be used to deduplicate callback notifications sent from the HUAWEI Wallet server. |
| eventTime | Yes | String | Event occurrence time, expressed in UTC and formatted as yyyy-MM-dd'T'HH:mm:ss:SSS'Z'. |
| eventType | Yes | String | Event type. **RECEIVE_CARD**: A user claims an NFC pass. **DELETE_CARD**: A user deletes an NFC pass. **SWIPE_CARD**: A user swipes an NFC pass. |
| passNumber | Yes | String | Pass number. The value is the same as that of **serialNumber**. |
| passTypeIdentifier | Yes | String | Service ID that you registered in AppGallery Connect. |
| sceneType | Yes | String | Scenario type. **USER_OPERATION_DELETE_CARD**: A user deletes a pass from HUAWEI Wallet, or signs out of the current HUAWEI ID in HUAWEI Wallet, which also triggers pass deletion. **RESTORE_FACTORY_SETTINGS**: A user restores the device to factory settings, which triggers pass deletion. **REMOTE_DELETE_CARD**: The Huawei server deletes a pass, for example, when a user reports pass loss. **THIRD_PARTY_DELETE_CARD**: You delete a pass. |
| pushToken | Yes | String | Unique identifier combining the user account and device ID. |
| noticeToken | Yes | String | Identifier of an NFC event, which is used to call the API for pushing messages to users who use the NFC capabilities. This identifier is valid for 3 minutes. |

#### Request Example

```
POST /api/callback HTTP/1.1
HMSSignType: SHA256WithRSA/PSS
HMSSign: u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExH********************g
Version: V2
{
  "requestBody": {
    "eventId": "0a1f133471c4102c8171f845919906f3",
    "eventTime": "2020-04-27T07:40:24.259Z",
    "eventType": "DELETE_CARD",
    "passNumber": "40001",
    "passTypeIdentifier": "hwpass.com.partner.examplepasstype"
 },
  "certificate": {
    "publicKey": "xxx",
    "signature": "xxx"
  },
  "signature": "xxx"
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Response data type. The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| returnCode | Yes | String | Response code. For details about the handling methods, please refer to [REST API Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-rest-api-error-code). |
| returnDesc | Yes | String | Result description. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "returnCode": "0",
  "returnDesc": "success",
}
```

#### Call Example

```
@Data
public class CallbackRequest {
    // Event ID, which is a random value.
      private String eventId;
    // Template ID.
    private String modelId;
    // Pass instance ID.
       private String instanceId;
    // Event occurrence time.
       private String eventTime;
    // Event type, which can be RECEIVE_CARD, DELETE_CARD, or TASK_RESULT_NOTIFY.
    private String eventType;
    // Service ID.
       private String passTypeIdentifier;
    // Scenario type.
       private String sceneType;
}
// Receive the callback request from the HUAWEI Wallet server.
public HwWalletObject getHwCallback(@RequestBody CallbackRequest request, @RequestHeaders Map<String, String> headers) {
    // Obtain the signature information carried in the request header.
    String version = headerMaps.get("version");
       String signType = headerMaps.get("HMSSignType");
       String sign = headerMaps.get("HMSSign");
    // Verify the signature of the request body.
    String signContent = ToStringUtil.signString(request);
    String verifyHwSignPubKey = "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA1+b2/q6KEJfvI65xJLXhPMT8YRUO618zsgaW4pNGZ+r/mwfFC1EOZbcBp7sV0IaxSWeMy0WNyJPSh/JltuiC1R93hfA0Kh3DlaRWaDgJz9VC1b+aPjUOx+uqndOEFiZcKGGnM60YPXfyo7xCDH76/WsWR0G4Ov6MoYQ76RAUT0t+G0oumYGgdLYwx5hJ1ywDKPXszj7A/mKHtWJKiylPIhUK2mLwKR8Y/+3dLNuNomvb7miVgeBFiriwGS1FolQMu433zEugAqRgsiasZAKfVK1BChPmiC812IMS1UPhz1wwpXzzkjQ1YQUGjnbHpooKobeCyctKKgF27F84egpzsQIDAQAB";
    verifySignature(signContent, verifyHwSignPubKey, sign);
    // Obtain the callback request body information sent by the Huawei server, including eventType and instanceId.
       String eventType = request.getEventType();
       String instanceId = request.getInstanceId();
       // Process the service logic based on your service requirements and perform operations such as updating the status of relevant passes based on the event type.

       // The success result is returned.
       BaseResponse response = new BaseResponse();
       response.setReturnCode("0");
       response.setReturnDesc("success");
       return response;
}
// Utility class for sorting request body fields in sequence and generating a plaintext character string to be signed during signature verification.
public class ToStringUtil {
    public static String signString(Object obj) {
        if (obj == null) {
            return StringUtils.EMPTY;
        }
        if (obj instanceof Map) {
            return signStringFromMap((Map<?, ?>) obj);
        }
        return signStringFromObject(obj);
    }

    private static String signStringFromMap(Map<?, ?> map) {
        if (map == null || map.isEmpty()) {
            return StringUtils.EMPTY;
        }
        String result = map.entrySet().stream()
                .filter(entry -> !isEmptyValue(entry.getValue()))
                .sorted(Comparator.comparing(e -> String.valueOf(e.getKey())))
                .map(entry -> entry.getKey() + "=" + convertValueToString(entry.getValue()))
                .collect(Collectors.joining("&"));
        return result;
    }

    private static String signStringFromObject(Object obj) {
        Class<?> clazz = obj.getClass();
        List<Field> fields = Arrays.asList(clazz.getDeclaredFields());
        String result = fields.stream()
                .filter(field -> {
                    field.setAccessible(true);
                    try {
                        Object value = field.get(obj);
                        return !isEmptyValue(value);
                    } catch (Exception e) {
                        return false;
                    }
                })
                .sorted(Comparator.comparing(Field::getName))
                .map(field -> {
                    try {
                        field.setAccessible(true);
                        Object value = field.get(obj);
                        return field.getName() + "=" + convertValueToString(value);
                    } catch (Exception e) {
                        return null;
                    }
                })
                .filter(Objects::nonNull)
                .collect(Collectors.joining("&"));
        return result;
    }

    private static boolean isEmptyValue(Object value) {
        if (value == null) {
            return true;
        }
        if (value instanceof String) {
            return StringUtils.isEmpty((String) value);
        }
        return false;
    }

    private static String convertValueToString(Object value) {
        if (value == null) {
            return StringUtils.EMPTY;
        }
        if (value instanceof Map) {
            return signStringFromMap((Map<?, ?>) value);
        }
        if (value instanceof List) {
            return ((List<?>) value).stream()
                    .map(ToStringUtil::convertValueToString)
                    .collect(Collectors.joining(","));
        }
        return String.valueOf(value);
    }
}
// Utility class for signing and verifying signatures using the SHA256WithRSA/PSS algorithm.
public class RsaUtil {
    private static final String SIGN_ALGORITHMS256 = "SHA256WithRSA/PSS";
    private static final BouncyCastleProvider BOUNCY_CASTLE_PROVIDER = new BouncyCastleProvider();
    static {
        if (Security.getProvider("BC") == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    public static String sign(String content, String privateKey) {
        String charset = "utf-8";
        try {
            PKCS8EncodedKeySpec privatePKCS8 = new PKCS8EncodedKeySpec(Base64.getDecoder().decode(privateKey));
            KeyFactory keyFactory = KeyFactory.getInstance("RSA");
            PrivateKey priKey = keyFactory.generatePrivate(privatePKCS8);

            java.security.Signature signatureObj = java.security.Signature.getInstance(SIGN_ALGORITHMS256);
            signatureObj.initSign(priKey);
            signatureObj.update(content.getBytes(charset));

            byte[] signed = signatureObj.sign();
            return Base64.getEncoder().encodeToString(signed);
        } catch (Exception e) {
            throw new IllegalArgumentException("Get signature failed. Error: " + e.getMessage());
        }
    }

    public static String encrypt(byte[] bytes, String publicKey, String algorithm) throws Exception {
        Key key = getPublicKey(publicKey);
        Cipher cipher = Cipher.getInstance(algorithm, BOUNCY_CASTLE_PROVIDER);
        cipher.init(Cipher.ENCRYPT_MODE, key);
        byte[] b1 = cipher.doFinal(bytes);
        return Base64.getEncoder().encodeToString(b1);
    }

    public static PublicKey getPublicKey(String key) throws Exception {
        X509EncodedKeySpec keySpec = new X509EncodedKeySpec(Base64.getDecoder().decode(key));
        KeyFactory keyFactory = KeyFactory.getInstance("RSA");
        return keyFactory.generatePublic(keySpec);
    }

    public static boolean verifySignature(String content, String publicKey, String sign) throws Exception {
        PublicKey key = getPublicKey(publicKey);
        Signature signature = Signature.getInstance(SIGN_ALGORITHMS256);
        signature.initVerify(key);
        signature.update(content.getBytes());
        return signature.verify(Base64.getDecoder().decode(sign.getBytes()));
    }
}
```

#### Checking for Updates

When a user opens HUAWEI Wallet and selects a pass on the pass details screen or the pass swiping screen, your server is triggered to check updates to data such as the security check information and membership level, and then return the check result.

This automatic triggering mechanism is time-driven. For example, the time condition for travel passes is 48 hours before departure.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: {webServiceURL}/v1/passes/detectChange
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| signType | Yes | String | Signature algorithm type. The value is **SHA256withRSA/PSS**. |
| sign | Yes | String | Signature value, which is generated by using the private key of your server to sign the request body. |
| signVersion | No | String | Signature version. The value is always **0**. |
| version | Yes | String | API version. The value is always **V1**. |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| apiKey | Yes | String | Unique request ID. |
| requestNo | No | String | Request sequence number. |
| passType | Yes | String | Service ID, in the format of hwpass.xxx.xxx.xxx. |
| serialNumber | Yes | String | Unique identifier of a pass. |
| timestamp | Yes | String | Timestamp. |
| detectMode | No | String | Check mode. The value is always **detectChange**. |

#### Request Example

```
{
  "apiKey": "xxx",
  "passType": "hwpass.xxx.xxx",
  "serialNumber": "xxxxxxxxxxxxxxxx",
  "timestamp": "1619838199448",
  "detectMode": "detectChange"
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Result code. The value **0** indicates success, and other values indicate failure. |
| resultDesc | Yes | String | Result description. |
| detectResult | Yes | String | Update check result. The value **0** indicates no change, and **1** indicates a change. |
| signature | Yes | String | Signature value, which is generated by using the private key of your server to sign the response body. |

#### Response Example

```
{
  "resultCode": "0",
  "resultDesc": "success",
  "detectResult": "1",
  "signature": "xxx"
}
```

#### Account Association

This API is used to establish a mapping between IDs of a user in the Huawei account system and your account system. After these two IDs are associated, new passes created by the user will be automatically pushed to HUAWEI Wallet, without the need to manually add them.

#### API Prototype

- **Protocol**: HTTPS POST
- **Direction**: HUAWEI Wallet server -> Your server
- **URL**: {webServiceURL}/v1/synchHwOpenId
- **Data format**:
  Request: Content-Type: application/json;charset=UTF-8
  Response: Content-Type: application/json;charset=UTF-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| signType | Yes | String | Signature algorithm type. The value is **SHA256withRSA/PSS**. |
| sign | Yes | String | Signature value, which is generated by using the private key of your server to sign the request body. |
| signVersion | No | String | Signature version. The value is always **0**. |
| version | Yes | String | API version. The value is always **V1**. |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| apiKey | Yes | String | Unique request ID. |
| requestNo | No | String | Request sequence number. |
| hwOpenId | Yes | String | OpenID in the Huawei system, which is the unique identifier of a user in the Huawei account system. |
| spOpenId | Yes | String | OpenID in your system, which is the unique identifier of a user in your account system. |

#### Request Example

```
{
  "apiKey": "xxx",
  "requestNo": "202107011234567890",
  "hwOpenId": "hw_openid_xxx",
  "spOpenId": "sp_openid_xxx"
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Result code. The value **0** indicates success, and other values indicate failure. |
| resultDesc | Yes | String | Result description. |

#### Response Example

```
{
  "resultCode": "0",
  "resultDesc": "success"
}
```
