---
title: "Obtaining the Age Group of a User"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-realname-age-range-flag
fileName: account-api-get-realname-age-range-flag
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Identity Verification"
updated: "2026-12-02 11:55:13"
---
# Obtaining the Age Group of a User

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is called by your app server from the Account Kit server to obtain the real-name information (age group) of a HUAWEI ID.

#### Use Cases

After obtaining an access token using an authorization code, your app obtains the account information (age group). This API is used for game apps. For details about the service process, please refer to [Obtaining the Real-Name Age Group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-realname-age).

#### Constraints

- Ensure normal network connection on the caller side.
- Ensure that the [**realNameAgeRange** scope for obtaining the age group has been requested](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions) and that this scope is included when the authorization code is requested.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server -> Account Kit server
- **URL**: https://account-realname-api.cloud.huawei.com/openrealname/v6/realname-info/get
- **Data format**:
  Request: Content-Type: application/json;charset=utf-8
  Response: Content-Type: application/json;charset=utf-8

#### Request Parameters

#### Request Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=utf-8**. **NOTE** The request body parameters must follow the format defined in the request header. Otherwise, the request may fail. For details on how to pass these parameters, please refer to [Sample Code](#sample-code). |
| Authorization | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). Ensure that the app includes the **realNameAgeRange** scope when requesting the authorization code, so that the authorization code carries this scope when it is used to obtain the access token. Parameter format: Bearer ${Access Token} Example: Bearer DgEEn******Y+Aj== |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| clientId | Yes | String | Unique ID allocated by AppGallery Connect to a newly-created app. For details about the value, please refer to the **Client ID** field under **OAuth 2.0 client ID** in [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). **NOTE** The value of this parameter must be the same as the client ID used to obtain the access token. Otherwise, an error (**resultCode=61110003**) will be reported. |

#### Request Example

Send a POST request. Example:

```
POST /openrealname/v6/realname-info/get HTTP/1.1
Host: account-realname-api.cloud.huawei.com
Content-Type: application/json;charset=utf-8
Authorization: Bearer <Access Token>
 
{
    "clientId": "123456789"
}
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=utf-8**. |

#### Response Body

If the API is successfully called, the response body is as follows.

| **Parameter** | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ageRangeFlag | No | Integer | Age group flag of a user. **1**: unknown (not verified) **2**: child (0–14 years old) **3**: minor (14–18 years old) **4**: adult (above 18 years old) **ageRangeFlag** is not returned in the following scenarios: - The app has not requested the **realNameAgeRange** scope. - The **realNameAgeRange** scope is not passed in the request to obtain an authorization code. |

If the API fails to be called, the response body is as follows.

| Parameter | Location | Type | Description |
| --- | --- | --- | --- |
| resultCode | body | Int | Error code. For details, please refer to [HTTP Response Codes](#http-response-codes). |
| resultDesc | body | String | Error description. |

#### Response Example

#### Request Success

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "ageRangeFlag": 4
}
```

#### Request Failure

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "resultCode": 60010014,
    "resultDesc": "Invalid accessToken."
}
```

#### Sample Code

The Java sample code is as follows. Before running it, [set up the environment for the sample code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#environment-configuration-for-the-sample-code). (Place this sample code and the **CallUtils** utility class in the same directory. If not, add the corresponding **import** statement to the sample code as needed.)

```
import com.alibaba.fastjson2.JSONObject;

import org.apache.http.client.methods.HttpPost;

import java.io.IOException;
import java.util.HashMap;
import java.util.Map;

public class GetRealNameAgeRangeDemo {
    public static void main(String[] args) throws IOException {
        // Replace it with the client ID of your app.
        String clientId = "<Client ID>";
        // Replace it with the access token you obtained.
        String accessToken = "Bearer <Access Token>";
        // URL of the API for obtaining real-name information.
        String url = "https://account-realname-api.cloud.huawei.com/openrealname/v6/realname-info/get";
        HttpPost httpPost = new HttpPost(url);
        httpPost.setHeader("Content-Type", "application/json;charset=utf-8");
        httpPost.setHeader("Authorization", accessToken);
        Map<String, Object> reqBody = new HashMap<>();
        reqBody.put("clientId", clientId);
        httpPost.setEntity(CallUtils.wrapJsonEntity(reqBody));
        JSONObject result = CallUtils.toJsonObject(CallUtils.remoteCallAccountApi(httpPost));
    }
}
```

#### HTTP Response Codes

| HTTP Response Code | Description | Solution |
| --- | --- | --- |
| 200 | The current API call is successful. (A successful API call does not mean successful service processing. If the **resultCode** field is returned in the response body, an error occurred during service processing, and you need to identify the root cause of the error.) | - |
| 400 | Parameter error. | Ensure that the request parameters comply with the specifications. |
| 403 | No access permission. | Check the network environment configuration to see if the access is blocked by the caller's network security policy. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 404 | Service not found. | Ensure that the request URI is correct. |
| 405 | Unsupported HTTP request method. | Ensure that the method for the HTTP request complies with the API specifications. |
| 500 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 502 | Connection error. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 504 | Connection timed out. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 590 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |

The **resultCode** field in the response body will not be returned if the service processing is successful.

| resultCode | Description | Solution |
| --- | --- | --- |
| 60010002 | Invalid parameter. | Check the input parameters according to the error description and the parameter description in [Request Body](#request-body). |
| 60010003 | Invalid authentication information. | Check the value of the **Authorization** parameter in the header. The possible cause is that no value is passed or the value is incorrect. |
| 60010014 | Session invalidated. Possible causes: - The access token format is incorrect. - The access token is invalid or has expired. | Check the value of the **Authorization** parameter in the header. Ensure that the app includes the **realNameAgeRange** scope when requesting the authorization code. For details, please refer to [Obtaining a User-Level Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). |
| 61110001 | System rate limiting triggered. | Try again later. |
| 61110002 | The scopes granted in the access token are insufficient. Possible causes: - The app has not requested the **realNameAgeRange** scope. - The **realNameAgeRange** scope is not passed in the request to obtain an authorization code. | - Request the **realNameAgeRange** scope. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions). - Check the value of the **Authorization** parameter in the header. Ensure that the app includes the **realNameAgeRange** scope when requesting the authorization code. For details, please refer to [Obtaining a User-Level Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). |
| 61110003 | The client ID in the access token is inconsistent with the input parameter **clientId**. | Ensure that the client ID included in the request for obtaining the authorization code is the same as the value of **clientId** in the request body. |
| 60010001 | Internal system error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
