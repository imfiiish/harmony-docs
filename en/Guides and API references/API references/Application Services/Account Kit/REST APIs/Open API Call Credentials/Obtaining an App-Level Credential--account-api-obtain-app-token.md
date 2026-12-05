---
title: "Obtaining an App-Level Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token
fileName: account-api-obtain-app-token
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Open API Call Credentials"
updated: "2026-12-02 11:55:15"
---
# Obtaining an App-Level Credential

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is used by your app server to obtain an app-level access token.

#### Use Cases

This API is used to obtain an app-level credential and access resources controlled by app-level permissions with the credential. For example, [obtain a UnionID through an OpenID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-unionid).

#### Constraints

- Ensure normal network connection on the caller side.
- The validity period of an app-level access token is 3600 seconds. To avoid unnecessary network overhead, your app server should reuse the access token within the validity period. A single client ID is limited to obtaining app-level access tokens at a frequency of 1000 times per 5 minutes. Exceeding this limit may trigger rate limiting and cause request failures.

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
| grant_type | Yes | String | Authorization mode. The value is always **client_credentials** in this scenario. |
| client_id | Yes | String | Unique ID allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client ID** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). |
| client_secret | Yes | String | Client secret allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client secret** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). |

#### Request Example

```
POST /oauth2/v3/token HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials&client_id=<client_id>&client_secret=<client_secret>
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
| expires_in | Yes | Integer | Access token validity period, in seconds. The default value is 3600 seconds. |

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
    "expires_in": 3600,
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
    "error": 1101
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
 * Obtain an app-level credential.
 */
public class AppTokenAPIDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining an app-level credential.
        String url = "https://oauth-login.cloud.huawei.com/oauth2/v3/token";
        // Authorization mode. The value is always client_credentials.
        String grantType = "client_credentials";
        // Replace it with the client ID of your app.
        String clientId = "<Client ID>";
        // Replace it with the client secret corresponding to the client ID of your app.
        String clientSecret = "<Client Secret>";
        JSONObject result = getAppToken(url, clientSecret, clientId, grantType);
        // Parse the result to obtain access_token.
        String accessToken = result.getString("access_token");
        // Parse the result to obtain token_type.
        String tokenType = result.getString("token_type");
        // Parse the result to obtain expires_in.
        Integer expiresIn = result.getInteger("expires_in");
    }

    private static JSONObject getAppToken(String url, String clientSecret,
                                          String clientId, String grantType) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("client_secret", clientSecret));
        request.add(new BasicNameValuePair("client_id", clientId));
        request.add(new BasicNameValuePair("grant_type", grantType));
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
| 1101 | 12304 | The value of **client_secret** is incorrect. | Ensure that **client_secret** is correct in AppGallery Connect. |
| 1101 | 20002 | The value of **client_id** is in an invalid format. | Ensure that the value of **client_id** matches the regular expression ^[0-9]{1,64}$. |
| 1101 | 20003 | The value of **client_id** does not exist. | Ensure that the client ID (**client_id**) exists in AppGallery Connect. |
| 1101 | 20171 | The **client_secret** parameter is left empty. | Pass a valid value for the **client_secret** parameter according to the parameter specifications. |
| 1101 | 20172 | The value of **client_secret** is in an invalid format. | Ensure that the value of **client_secret** matches the regular expression ^[0-9a-zA-Z=/\\+]+$. |
| 1101 | 20182 | The **grant_type** parameter has an incorrect value. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **client_credentials**. |
| 1102 | 20001 | The **client_id** parameter is left empty. | Pass a valid value for the **client_id** parameter according to the parameter specifications. |
| 1102 | 20181 | The **grant_type** parameter is left empty. | The options of **grant_type** are as follows: - **authorization_code**: It is used to [obtain a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). - **device_code**: It is used to [obtain a user-level credential in the scenario of sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token-for-qrcode). - **refresh_token**: It is used to [refresh a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token). - **client_credentials**: It is used to [obtain an app-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-app-token). In the current scenario, the value should be **client_credentials**. |
| 1203 | 500 | Internal system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 1203 | Unknown system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
