---
title: "Obtaining a User-Level Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode
fileName: account-api-obtain-user-token-for-qrcode
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Open API Call Credentials > Signing In After Authorization by QR Code Scanning"
updated: "2026-12-02 11:55:17"
---
# Obtaining a User-Level Credential

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is called to obtain a user-level access token, refresh token, and ID token using a device code.

#### Use Cases

In the scenario of [sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-authorize-by-qrcode), the app server polls this API with a device code to obtain an access token, a refresh token, and an ID token.

#### Constraints

- Ensure normal network connection on the caller side.
- The device code returned by the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) has a validity period (specified by the **expire_in** field in the API response). Once the validity period expires, the API needs to be called again to generate a new QR code.
- The user code returned by the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) has a validity period (specified by the **scan_expire_in** field in the API response). If the user does not scan the QR code generated using the user code within this period, the API needs to be called again to generate a new QR code.
- When your app server polls this API, the number of polling attempts with the same device code cannot exceed the result of **expire_in**/**interval**, where both values are returned in the response of the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype). If the number of polling attempts exceeds this limit, the request will be rejected. In this case, the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) needs to be called again to generate a new QR code.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> Account Kit server
- **URL:** https://oauth-login.cloud.huawei.com/oauth2/v3/token
- **Data format:**
  Request: Content-Type: application/x-www-form-urlencoded
  Response: Content-Type: application/json;charset=utf-8

#### Request Parameters

#### Request Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/x-www-form-urlencoded**. **NOTE** The request body parameters must follow the format defined in the request header. Otherwise, the request may fail. For details on how to pass these parameters, please refer to [Sample Code](#sample-code). |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| grant_type | Yes | String | Authorization mode. The value is always **device_code** in this scenario. |
| client_id | Yes | String | Unique ID allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client ID** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). **NOTE** The value must match the client ID used for obtaining the **code** value. Otherwise, an error (**sub_error=20154**) will be triggered. If such an error occurs, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id) for troubleshooting. |
| client_secret | Yes | String | Client secret allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client secret** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). |
| code | Yes | String | Device code. This parameter is mandatory when **grant_type** is set to **device_code**. Its value must be the same as the value of **device_code** returned by the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info). |
| supportAlg | No | String | Algorithm for generating an ID token. Supported algorithms include the following: - PS256 (recommended) - RS256 If no algorithm is specified or the specified algorithm is not supported, RS256 is used by default. |

#### Request Example

```
POST /oauth2/v3/token HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

grant_type=device_code&code=<device_code>&client_id=<client_id>&client_secret=<client_secret>
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=utf-8**. |

#### Response Body

If the API is successfully called, the response body is as follows.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| token_type | Yes | String | Token type. The value is always **Bearer**. |
| access_token | Yes | String | Access token, which is a credential for accessing resources under permission control. For details about its length, please refer to [What Are the Length Limits of Access Token and Refresh Token?](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-11) |
| scope | No | String | Scopes contained in the access token, separated by spaces. An access token contains a maximum of 150 scopes. This parameter is not returned if no scope is passed when [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) and the app has no prior authorization from the user. |
| expires_in | Yes | Integer | Access token validity period, in seconds. The default value is 3600 seconds. |
| refresh_token | Yes | String | Refresh token, which is used to refresh the access token. The validity period of a refresh token is 180 days. |
| id_token | No | String | ID token that follows the JWT standard. For details, please refer to its description in [Verifying an ID Token](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-verify-id-token). This parameter is not returned if the **openid** scope is not passed when [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) and the user has not previously authorized the app to obtain the OpenID. |
| open_id | Yes | String | OpenID of a user. For details about the format requirements, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). |

If the API fails to be called, the response body is as follows.

| Parameter | Type | Description |
| --- | --- | --- |
| error | int | Error code. For details, please refer to [HTTP Response Codes](#http-response-codes). |
| sub_error | int | Sub-error code. For details, please refer to [HTTP Response Codes](#http-response-codes). |
| error_description | String | Error description. |

#### Response Example

#### Request Success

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

#### Request Failure

```
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
    "sub_error": 12304,
    "error_description": "invalid client_secret",
    "error": 1203
}
```

#### Sample Code

The Java sample code is as follows. Before running it, [set up the environment for the sample code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#environment-configuration-for-the-sample-code). (Place this sample code and the **CallUtils** utility class in the same directory. If not, manually add the corresponding **import** statement to the sample code.)

```
import com.alibaba.fastjson2.JSONObject;
import org.apache.http.NameValuePair;
import org.apache.http.client.entity.UrlEncodedFormEntity;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.message.BasicNameValuePair;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

/**
 * Obtain a user-level credential.
 */
public class UserTokenAPIDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining a user-level credential.
        String url = "https://oauth-login.cloud.huawei.com/oauth2/v3/token";
        // Authorization mode. Use the value device_code to obtain an access token.
        String grantType = "device_code";
        // Replace it with the client ID of your app.
        String clientId = "<Client ID>";
        // Replace it with the client secret corresponding to the client ID of your app.
        String clientSecret = "<Client Secret>";
        // Replace it with the obtained device code.
        String code = "<device_code>";
        JSONObject result = getTokenByDeviceCode(url, code, clientSecret, clientId, grantType);
        // Parse the result to obtain access_token.
        String accessToken = result.getString("access_token");
        // Parse the result to obtain scope.
        String scope = result.getString("scope");
        // Parse the result to obtain token_type.
        String tokenType = result.getString("token_type");
        // Parse the result to obtain refresh_token.
        String refreshToken = result.getString("refresh_token");
        // Parse the result to obtain expires_in.
        Integer expiresIn = result.getInteger("expires_in");
        // Parse the result to obtain id_token.
        String idToken = result.getString("id_token");
        // Parse the result to obtain open_id.
        String openId = result.getString("open_id");
    }

    private static JSONObject getTokenByDeviceCode(String url, String deviceCode, String clientSecret,
                                             String clientId, String grantType) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("code", deviceCode));
        request.add(new BasicNameValuePair("client_secret", clientSecret));
        request.add(new BasicNameValuePair("client_id", clientId));
        request.add(new BasicNameValuePair("grant_type", grantType));
        request.add(new BasicNameValuePair("supportAlg", "PS256"));
        httpPost.setHeader("Content-Type", "application/x-www-form-urlencoded");
        httpPost.setEntity(new UrlEncodedFormEntity(request));
        // For custom exception handling, use the CallUtils#remoteCall(HttpUriRequest, BiFunction<CloseableHttpResponse,String,E>) API.
        return CallUtils.toJsonObject(CallUtils.remoteCallOAuth(httpPost));
    }
}
```

#### HTTP Response Codes

| HTTP Response Code | Description | Solution |
| --- | --- | --- |
| 200 | Success. | - |
| 400 | Parameter error. | Further locate the error based on the relevant **error code** and **sub-error code**. |
| 403 | No access permission. | Check the network environment configuration to see if the access is blocked by the caller's network security policy. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 404 | Service not found. | Ensure that the request URI is correct. |
| 405 | Unsupported HTTP request method. | Ensure that the method for the HTTP request complies with the API specifications. |
| 500 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 502 | Connection error. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Rate limiting has been triggered by the system. Try again later. |
| 504 | Connection timed out. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 590 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |

| Error Code | Sub-error Code | Description | Solution |
| --- | --- | --- | --- |
| 1101 | 20002 | The value of **client_id** is in an invalid format. | Ensure that the value of **client_id** matches the regular expression ^[0-9]{1,64}$. |
| 1101 | 20152 | The format of **code** is incorrect. | Ensure that the value of **code** matches the regular expression ^[0-9a-zA-Z=/\\+]+$. This error code is returned in the following scenarios: - The **code** parameter is tampered with. As a result, the value format is invalid. - The value of **Content-Type** in the request header is **application/x-www-form-urlencoded**. However, the request body is not converted through URL encoding during code running. For details on how to assemble the parameters, please refer to [Sample Code](#sample-code). |
| 1101 | 20154 | The client ID obtained by parsing **code** is different from the value of the input parameter **client_id**. | Check whether the value of the input parameter **client_id** is the same as that used when the [API for obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info#prototype) is called. |
| 1101 | 20171 | The **client_secret** parameter is left empty. | Pass a valid value for the **client_secret** parameter according to the parameter specifications. |
| 1101 | 20172 | The value of **client_secret** is in an invalid format. | Ensure that the value of **client_secret** matches the regular expression ^[0-9a-zA-Z=/\\+]+$. |
| 1101 | 20182 | The **grant_type** parameter has an incorrect value. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **device_code**. |
| 1101 | 20404 | The user code that is used to generate the QR code has expired. | Call the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) again to generate a new QR code. |
| 1101 | 20406 | The device code has been used to successfully obtain a user-level credential and cannot be used again. | Call the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) again to generate a new QR code. |
| 1101 | 20407 | Polling attempts to obtain a user-level credential using the device code has exceeded the allowed limit. | Call the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) again to generate a new QR code. |
| 1101 | 20408 | The value of **scope** parsed from the device code failed the verification. | Pass the specified enumerated values of **scope** based on the input parameter requirements when calling the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info). |
| 1101 | 20411 | The user has not scanned the QR code. | This is an expected error. If this error occurs during polling, do not interrupt the polling. |
| 1101 | 20412 | The user has scanned the QR code but has not completed authorization. | This is an expected error. If this error occurs during polling, do not interrupt the polling. |
| 1101 | 20414 | The user has scanned the QR code but has canceled authorization on the authorization screen. | Call the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) again to generate a new QR code. |
| 1102 | 20001 | The **client_id** parameter is left empty. | Pass a valid value for the **client_id** parameter according to the parameter specifications. |
| 1102 | 20151 | The **code** parameter is left empty. | Pass a valid value for the **code** parameter according to the parameter specifications. |
| 1102 | 20181 | The **grant_type** parameter is left empty. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **device_code**. |
| 1203 | 12303 | The value of **client_id** does not exist. | When **grant_type** is set to **device_code**, an error that the value of **client_id** does not exist occurs. Ensure that the client ID (**client_id**) exists in AppGallery Connect. |
| 1203 | 12304 | Invalid client secret. | Ensure that **client_id** and **client_secret** match. |
| 1600 | 16002 | Failed to parse the device code. | The input parameter **code** is incorrect. The value of **code** should match that of **device_code** returned in the response after calling the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info). |
| 1600 | 16003 | The device code has expired. | Call the API for [obtaining QR code information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-authorize-qrcode-info) again to generate a new QR code. |
| 1203 | 56000 | An exception occurs during an internal system call. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 56100 | Connection timed out during an internal system call. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 56200 | A socket timeout occurs during an internal system call. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 57000 | A circuit breaker is triggered during an internal system call. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 500 | Internal system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 1203 | Unknown system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
