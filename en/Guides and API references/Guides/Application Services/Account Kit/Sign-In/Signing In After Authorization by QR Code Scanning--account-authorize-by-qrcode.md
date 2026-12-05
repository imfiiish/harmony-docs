---
title: "Signing In After Authorization by QR Code Scanning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-authorize-by-qrcode
fileName: account-authorize-by-qrcode
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Sign-In"
updated: "2026-12-02 11:49:11"
---
# Signing In After Authorization by QR Code Scanning

#### Use Cases

For scenarios where users need to sign in to an app on devices that lack a convenient touch interface or have limited input capabilities, signing in after authorization by QR code scanning is recommended for Account Kit integration. The user scans the app's QR code using a device that is signed in to a HUAWEI ID (for example, a phone or tablet) and completes the authorization. The app can then obtain user identifiers such as the UnionID and OpenID to implement sign-in through QR code-based authorization.

#### Service Process

The overall process of signing in after authorization by QR code scanning is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/CR0gyldWRvKju0oHnbWIBQ/en-us_image_0000002800110266.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D82AB185AD3AFDC328A31D53A87FA83A3D579A851565D4ED5BC4D61CC939C6)

#### Step Description

1. Displaying the QR code (steps 1 to 5)
  1. The user chooses to sign in to your app by scanning a QR code using a HUAWEI ID. Your app requests the QR code information from the Account Kit server.
  2. Your app generates a QR code image based on the QR code information returned by the Account Kit server.
2. Waiting for the user to scan the QR code for authorization and signing in (steps 6 to 9)
  1. Your app sends the obtained device code to the app server, and the app server uses the device code to poll the API for obtaining a user-level credential.
  2. Your app needs to process the response from the API for obtaining a user-level credential.
3. User scanning the QR code for authorization to sign in (steps 10 to 21)
  1. The user scans the QR code of your app using a device (such as a phone or tablet) that has signed in to a HUAWEI ID and completes authorization. The app server polls the API for obtaining a user-level credential to obtain an access token, and then uses the access token to call the API for obtaining user information to obtain the user's UnionID, OpenID, and other information.
  2. The app server sends the service sign-in credential SessionId and UnionID/OpenID to the app. The app can use the UnionID/OpenID to determine whether the user has signed in with a HUAWEI ID.
  3. The app performs security authentication on the user's UnionID/OpenID and service sign-in credential SessionId, and then completes sign-in after authorization through QR code scanning.

#### API Description

The following table lists the key APIs related to sign-in after authorization by QR code scanning.

| API | Description |
| --- | --- |
| [Obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) | This API is called by an app to obtain the QR code information. |
| [Obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode#prototype) | This API is used to obtain a user-level credential in polling mode. |
| [Obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#prototype) | This API is used to obtain the user information, such as the UnionID and OpenID, after the user-level credential is obtained. |

#### Development Procedure

#### Obtaining QR Code Information

The app server calls the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) provided by Account Kit to obtain the QR code information.

**Request Example**

Send a POST request. Example:

```
POST /oauth2/v3/device/code HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

client_id=<client_id>&scope=openid profile
```

**Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "create_time": 1569813512,
    "device_code": "AgEAAN7qd*****U0TvQ",
    "expire_in": 1800,
    "interval": 3,
    "scan_expire_in": 120,
    "user_code": "ABCDEFGH",
    "verification_url": "https://oauth-login1.cloud.huawei.com/oauth2/v3/device"
}
```

For details about the request parameters, response parameters, and error codes, please refer to the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype).

#### Generating a QR Code

The app generates and displays a QR code based on the **verification_url** and **user_code** in the response.

**QR Code URL**

```
https://oauth-login1.cloud.huawei.com/oauth2/v3/device?user_code=<user_code>
```

The app can use the [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode) to generate a QR code and display it in the app, waiting for the user to scan the code.

The **user_code** returned by the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) has a validity period (specified by the **scan_expire_in** field in the API response). If the user does not scan the QR code generated using the **user_code** within this period, the API needs to be called again to generate a new QR code.

#### Polling to Obtain a User-Level Credential

The app server repeatedly calls the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode#prototype) (the polling interval can be set based on the value of the **interval** field in the response from the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype)) until the polling limit is reached, the device code expires, or an access token is successfully obtained.

**Request Example**

Send a POST request. Example:

```
POST /oauth2/v3/token HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

grant_type=device_code&code=<device_code>&client_id=<client_id>&client_secret=<client_secret>
```

**Response Example**

When the user does not scan the QR code:

```
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
    "sub_error": 20411,
    "error_description": "user code not scan",
    "error": 1101
}
```

When the user has scanned the QR code and granted authorization:

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "access_token": "DgEAAN7qd*****U0TvQ/eXpE4x+gvhoYh5/UuzL",
    "refresh_token": "DgECAL++vCn******NQ/UOL8+wm0jJi+o4NI793H",
    "expires_in": 3600,
    "id_token": "eyJraW*****ifQ.eyJhdF9oYX*****Q2fQ.TT05lFYe*****vDwb_Gj1ccR59yyB2Ig",
    "scope": "openid profile",
    "token_type": "Bearer",
    "open_id": "AQAxrBzThFv*****lv9tV_4rMCc"
}
```

For details about the request parameters, response parameters, and error codes, please refer to the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode#prototype).

The **device_code** returned by the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) has a validity period (specified by the **expire_in** field in the API response). Once the validity period expires, the API needs to be called again to generate a new QR code.

When the app server polls the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode#prototype), the number of polling attempts for the same **device_code** must not exceed the value of **expire_in**/**interval** in the response from the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype). If the polling limit is exceeded, the request will be rejected, and the app must call the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) again to generate a new QR code.

#### Scanning a QR Code to Authorize

1. The user scans the app's QR code using a device that is signed in to a HUAWEI ID (for example, a phone or tablet). An authorization page is displayed, showing the app name, icon, and requested permissions. The user taps the allow button to complete the authorization.
2. After the user completes the authorization, the app server obtains an access token by polling the API for obtaining a user-level credential, and then uses the access token to call the API for obtaining user information to obtain the user's UnionID, OpenID, and other information.
3. The app server sends the service sign-in credential SessionId and UnionID/OpenID to the app. The app can use the UnionID/OpenID to determine whether the user has signed in with a HUAWEI ID.
4. The app performs security authentication on the user's UnionID/OpenID and service sign-in credential SessionId, and then completes sign-in after authorization through QR code scanning.

If the access token has expired, use the refresh token to call the [API for refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token) to obtain a new access token.
