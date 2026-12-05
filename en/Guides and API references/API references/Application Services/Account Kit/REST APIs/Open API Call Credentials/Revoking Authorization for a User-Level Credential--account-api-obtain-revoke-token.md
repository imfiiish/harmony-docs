---
title: "Revoking Authorization for a User-Level Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-revoke-token
fileName: account-api-obtain-revoke-token
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Open API Call Credentials"
updated: "2026-12-02 11:55:15"
---
# Revoking Authorization for a User-Level Credential

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API allows your app to revoke the authorization for the obtained user-level access token or refresh token. The access token and refresh token are in a pair. If the authorization of one token is revoked, the authorization of the other token also becomes invalid.

#### Use Cases

When your app no longer needs to use the obtained user-level access token or refresh token, it calls this API to revoke the authorization.

#### Constraints

Ensure normal network connection on the caller side.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> Account Kit server
- **URL:** https://oauth-login.cloud.huawei.com/oauth2/v3/revoke
- **Data format:**
  Request: Content-Type: application/x-www-form-urlencoded
  Response: Content-Type: application/json

#### Request Parameters

#### Request Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/x-www-form-urlencoded**. **NOTE** The request body parameters must follow the format defined in the request header. Otherwise, the request may fail. For details on how to pass these parameters, please refer to [Sample Code](#sample-code). |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| token | Yes | String | Access token (user-level credential) or refresh token (credential used to obtain a new access token). |

#### Request Example

```
POST /oauth2/v3/revoke HTTP/1.1
Host: oauth-login.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

token=<token>
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json**. |

#### Response Body

If the API is successfully called, an empty JSON object will be returned.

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
Content-Type: application/json

{}
```

#### Request Failure

```
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
    "sub_error": 31204,
    "error_description": "token revoked",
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
 * Revoke the authorization for a user-level credential.
 */
public class RevokeTokenAPIDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for revoking the authorization for a user-level credential.
        String url = "https://oauth-login.cloud.huawei.com/oauth2/v3/revoke";
        // Access token (user-level credential) or refresh token (credential used to obtain a new access token).
        String token = "<Access Token or Refresh Token>";
        JSONObject result = revokeToken(url, token);
    }

    private static JSONObject revokeToken(String url, String token) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("token", token));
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
| 1101 | 20222 | Malformed token. | The token format is incorrect. The possible cause is as follows: The value of **Content-Type** in the request header is **application/x-www-form-urlencoded**. However, the request body is not converted through URL encoding during code running. For details on how to assemble the parameters, please refer to [Sample Code](#sample-code). |
| 1102 | 20221 | The **token** parameter is left empty. | Pass a valid value for the **token** parameter according to the parameter specifications. |
| 1203 | 11205 | Expired tokens. The access token expires after 3600 seconds, and the refresh token expires after 180 days. Once expired, they become invalid. | Guide the user to re-authorize the app to obtain new tokens, and retry the operation. |
| 1203 | 17009 | Invalid token. | Obtain a new token. |
| 1203 | 17010 | Failed to verify the token. | Ensure that the **token** parameter is valid. |
| 1203 | 31202 | Failed to parse the token. | Ensure that the **token** parameter is valid. |
| 1203 | 31204 | Tokens invalidated. Although the normal validity period of the access token is 3600 seconds and that of the refresh token is 180 days, they may be revoked prematurely by the Huawei server due to user operations such as password change or app authorization revocation. | Guide the user to re-authorize the app to obtain new tokens, and retry the operation. |
| 1203 | 500 | Internal system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 1203 | 1203 | Unknown system error. | Record the error code and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
