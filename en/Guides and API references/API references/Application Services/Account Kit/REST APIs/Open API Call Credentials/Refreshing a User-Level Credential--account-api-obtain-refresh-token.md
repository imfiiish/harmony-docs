---
title: "Refreshing a User-Level Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token
fileName: account-api-obtain-refresh-token
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Open API Call Credentials"
updated: "2026-12-02 11:55:12"
---
# Refreshing a User-Level Credential

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API allows your app server to obtain a new access token using a refresh token.

#### Use Cases

The access token is about to expire or has expired, and you want to use the refresh token to obtain a new access token.

#### Constraints

- Ensure normal network connection on the caller side.
- The validity period of a refresh token is 180 days.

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
| grant_type | Yes | String | Authorization mode. The value is always **refresh_token** in this scenario. |
| client_id | Yes | String | Unique ID allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client ID** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). **NOTE** The value must match the client ID used for obtaining **refresh_token**. Otherwise, an error (**sub_error=20154**) will be triggered. If such an error occurs, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id) for troubleshooting. |
| client_secret | Yes | String | Client secret allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client secret** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). |
| refresh_token | Yes | String | Refresh token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token), which is used to get a new access token. |
| scope | No | String | It is used to specify the scopes to include in the new access token. The value must be a subset of the **scope** value contained in the refresh token. Separate multiple scopes by spaces. A maximum of 150 scopes can be passed at a time. - If the **scope** parameter is not passed, the scopes contained in the generated access token are the same as those in the refresh token. - If the **scope** parameter is passed, the scopes contained in the access token are the intersection of the scopes in the refresh token and the value of **scope**. |
| supportAlg | No | String | Algorithm for generating an ID token. Supported algorithms include the following: - PS256 (recommended) - RS256 If no algorithm is specified or the specified algorithm is not supported, RS256 is used by default. |

#### Request Example

```
POST /oauth2/v3/token HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

grant_type=refresh_token&client_id=<client_id>&client_secret=<client_secret>&refresh_token=<refresh_token>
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
| scope | No | String | Scope contained in an access token. If no scope is contained, this parameter will not be returned. For details, please refer to the description of the **scope** parameter in the **Request Body** table above. |
| expires_in | Yes | Integer | Access token validity period, in seconds. The default value is 3600 seconds. |
| id_token | No | String | This parameter is returned in JWT format if the **scope** parameter in the response body contains **openid**. For details about the ID token, please refer to its description in [Verifying an ID Token](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-verify-id-token). |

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
    "id_token": "eyJraW*****ifQ.eyJhdF9oYX*****Q2fQ.TT05lFYe*****vDwb_Gj1ccR59yyB2Ig",
    "expires_in": 3600,
    "scope": "openid profile email",
    "token_type": "Bearer"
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
 * Refresh a user-level credential.
 */
public class RefreshTokenAPIDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for refreshing a user-level credential.
        String url = "https://oauth-login.cloud.huawei.com/oauth2/v3/token";
        // Authorization mode. The value is always refresh_token.
        String grantType = "refresh_token";
        // Replace it with the client ID of your app.
        String clientId = "<Client ID>";
        // Replace it with the client secret corresponding to the client ID of your app.
        String clientSecret = "<Client Secret>";
        // Replace it with the refresh token obtained based on the client ID of your app.
        String refreshToken = "<Refresh Token>";
        JSONObject result = refreshToken(url, refreshToken, clientSecret, clientId, grantType);
        // Parse the result to obtain scope.
        String scope = result.getString("scope");
        // Parse the result to obtain token_type.
        String tokenType = result.getString("token_type");
        // Parse the result to obtain access_token.
        String accessToken = result.getString("access_token");
        // Parse the result to obtain expires_in.
        Integer expiresIn = result.getInteger("expires_in");
        // Parse the result to obtain id_token.
        String idToken = result.getString("id_token");
    }

    private static JSONObject refreshToken(String url, String refreshToken, String clientSecret,
                                           String clientId, String grantType) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("client_secret", clientSecret));
        request.add(new BasicNameValuePair("refresh_token", refreshToken));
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
| 1101 | 20041 | The scope format is incorrect, or the number of scopes exceeds 150. | - Ensure that the **scope** parameter matches the regular expression ^[0-9a-zA-Z:/\\.\u0020]+$. - Ensure that the number of scopes does not exceed 150. |
| 1101 | 20042 | Invalid scope. | The **scope** parameter contains a forged value. Pass a correct parameter according to the parameter specifications. |
| 1101 | 20154 | The value of **client_id** in **refresh_token** is different from that of the input parameter **client_id**. | Ensure that the value of the input parameter **client_id** is the same as the configured value, as described in [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). |
| 1101 | 20171 | The **client_secret** parameter is left empty. | Pass a valid value for the **client_secret** parameter according to the parameter specifications. |
| 1101 | 20172 | The value of **client_secret** is in an invalid format. | Ensure that the value of **client_secret** matches the regular expression ^[0-9a-zA-Z=/\\+]+$. |
| 1101 | 20182 | The **grant_type** parameter has an incorrect value. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **refresh_token**. |
| 1101 | 20192 | The value of **refresh_token** is in an invalid format. | Ensure that the value of **refresh_token** matches the regular expression ^[0-9a-zA-Z=/\\+]+$. |
| 1102 | 20001 | The **client_id** parameter is left empty. | Pass a valid value for the **client_id** parameter according to the parameter specifications. |
| 1102 | 20181 | The **grant_type** parameter is left empty. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **refresh_token**. |
| 1102 | 20191 | The **refresh_token** parameter is left empty. | Pass a valid value for the **refresh_token** parameter according to the parameter specifications. |
| 1203 | 11205 | The refresh token has expired. It is valid for 180 days and becomes unusable thereafter. | Guide the user to re-authorize the app to obtain a new refresh token. |
| 1203 | 12303 | The value of **client_id** does not exist. | Ensure that the client ID (**client_id**) exists in AppGallery Connect. |
| 1203 | 12304 | Invalid client secret. | Ensure that **client_id** and **client_secret** match. |
| 1203 | 31202 | Failed to parse the refresh token. | Ensure that the **refresh_token** parameter is valid. |
| 1203 | 31204 | The refresh token is invalidated. Although its normal validity period is 180 days, it may be revoked prematurely by the Huawei server due to user operations such as password change or app authorization revocation. | Guide the user to re-authorize the app to obtain a new refresh token. |
| 1203 | 500 | Internal system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 1203 | Unknown system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
