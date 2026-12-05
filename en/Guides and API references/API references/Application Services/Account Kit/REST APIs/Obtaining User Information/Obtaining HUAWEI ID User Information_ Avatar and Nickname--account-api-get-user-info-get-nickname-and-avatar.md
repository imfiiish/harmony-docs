---
title: "Obtaining HUAWEI ID User Information: Avatar and Nickname"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar
fileName: account-api-get-user-info-get-nickname-and-avatar
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Obtaining User Information"
updated: "2026-12-02 11:55:12"
---
# Obtaining HUAWEI ID User Information: Avatar and Nickname

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is called by your app server from the Account Kit server to obtain the avatar and nickname information and the UnionID/OpenID. For details, please refer to [Obtaining the Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname).

#### Use Cases

After obtaining the access token through the authorization code, the app obtains the avatar and nickname information and the UnionID/OpenID.

#### Constraints

- Ensure normal network connection on the caller side.
- Before obtaining the nickname and avatar, your app must include the **profile** (nickname and avatar) scope in the request for the authorization code. For details, please refer to the [service process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname#service-process).

If the app does not include the **profile** (nickname and avatar) scope when requesting the authorization code, the response will not contain the nickname and avatar after a successful call.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server -> Account Kit server
- **URL**: https://account.cloud.huawei.com/rest.php?nsp_svc=GOpen.User.getInfo
- **Data format**:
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
| access_token | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). Ensure that the app includes the **profile** scope when requesting the authorization code, so that the authorization code carries this scope when it is used to obtain the access token. |
| getNickName | No | int | Type of the returned nickname. The default value is **0**. **0**: The anonymized account is returned. **1**: The nickname of the HUAWEI ID is returned. If no nickname exists, an anonymized account is returned. |

#### Request Example

Send a POST request. Example:

```
POST /rest.php?nsp_svc=GOpen.User.getInfo HTTP/1.1
Host: account.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

access_token=<Access Token>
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
| openID | Yes | String | OpenID of a user. For details about the format requirements, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). |
| unionID | Yes | String | UnionID of a user. For details about the format requirements, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). |
| displayName | No | String | Nickname of a user. For details about the return scenario, please refer to [Obtaining the Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname). - If **getNickName** is set to **0** or not passed, the anonymized account is returned. - If **getNickName** is set to **1**, the nickname is returned. If no nickname exists, the anonymized account is returned. **NOTE** If the response does not contain the nickname field **displayName** after a successful call, check whether the obtained authorization code includes the **profile** (nickname and avatar) scope. For details, please refer to [App-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname#app-side-development). |
| displayNameFlag | No | int | Returned nickname type. **0**: nickname. **1**: anonymized account. **NOTE** If the response does not contain the nickname type field **displayNameFlag** after a successful call, check whether the obtained authorization code includes the **profile** (nickname and avatar) scope. For details, please refer to [App-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname#app-side-development). |
| headPictureURL | No | String | User avatar link. For details about the return scenario, please refer to [Obtaining the Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname). If the user has not set an avatar, this parameter is not returned. **NOTE** The original avatar link becomes invalid immediately after the user updates the avatar. To ensure that the avatar can be properly displayed, it is advised to download and save the avatar before using it. This prevents service processes from being affected due to invalid avatar links. |

If the API fails to be called, the response body is as follows.

| Parameter | Location | Type | Description |
| --- | --- | --- | --- |
| NSP_STATUS | header | String | Error code. For details, please refer to [HTTP Response Codes](#http-response-codes). |
| error | body | String | Error description. |

#### Response Example

#### Request Success

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "displayName": "182******74",
    "displayNameFlag": 1,
    "openID": "AQAxrBzThFv*****lv9tV_4rMCc",
    "unionID": "AQAxrB1HNA*****n-IfWRSUVq2M7xU",
    "headPictureURL": "https://upfile-*****.jpg"
}
```

#### Request Failure

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8
NSP_STATUS: 6

{
    "error": "session timeout"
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
import java.util.Objects;

/**
 * Obtain the avatar and nickname of a HUAWEI ID user.
 */
public class GetUserAvatarAndNickNameDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining the avatar and nickname of a HUAWEI ID user.
        String url = "https://account.cloud.huawei.com/rest.php?nsp_svc=GOpen.User.getInfo";
        // Replace it with the obtained user-level access token.
        String accessToken = "<Access Token>";
        JSONObject result = getUserAvatarAndNickName(url, accessToken, 1);
        // Parse the result to obtain openID.
        String openID = result.getString("openID");
        // Parse the result to obtain unionID.
        String unionID = result.getString("unionID");
        // Parse the result to obtain displayName.
        String displayName = result.getString("displayName");
        // Parse the result to obtain displayNameFlag.
        Integer displayNameFlag = result.getInteger("displayNameFlag");
        // Parse the result to obtain headPictureURL.
        String headPictureURL = result.getString("headPictureURL");
    }

    private static JSONObject getUserAvatarAndNickName(String url, String access_token, Integer getNickName) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("access_token", access_token));
        request.add(new BasicNameValuePair("getNickName", Objects.isNull(getNickName) ? null : String.valueOf(getNickName)));
        httpPost.setHeader("Content-Type", "application/x-www-form-urlencoded");
        httpPost.setEntity(new UrlEncodedFormEntity(request));
        // Use the default exception handling logic. For custom exception handling, use the CallUtils#remoteCall(HttpUriRequest, BiFunction<CloseableHttpResponse,String,E>) API.
        return CallUtils.toJsonObject(CallUtils.remoteCall(httpPost));
    }
}
```

#### HTTP Response Codes

| HTTP Response Code | Description | Solution |
| --- | --- | --- |
| 200 | The API call is successful. (A successful API call does not mean successful service processing. If the **NSP_STATUS** field is returned in the response header, an error occurred during service processing, and you need to identify the root cause of the error.) | - |
| 400 | Parameter error. | Ensure that the request parameters comply with the specifications. |
| 403 | No access permission. | Check the network environment configuration to see if the access is blocked by the caller's network security policy. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 404 | Service not found. | Ensure that the request URI is correct. |
| 405 | Unsupported HTTP request method. | Ensure that the method for the HTTP request complies with the API specifications. |
| 500 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 502 | Connection error. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 504 | Connection timed out. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 590 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |

The **NSP_STATUS** field in the response header will not be returned if the service processing is successful.

| NSP_STATUS | Description | Solution |
| --- | --- | --- |
| 6 | The session is invalid or has timed out (**session timeout**). Possible causes: - The access token is invalid or has expired. - The access token format is incorrect. - Other internal causes. | - Check whether the passed parameters are correct. If yes, try to obtain a new access token. - For access tokens that have not been URL-encoded, please refer to the [sample code](#sample-code) for instructions on how to assemble the parameters. - Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 105 | Parameter error. | Modify the value according to the API Reference. |
| 403 | No access permission. | Go to AppGallery Connect to request scopes for your app. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions). |
| 500 | Internal API error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Try again later. |
| 70001201 | Invalid parameter. | Modify the value according to the API Reference. |
| 70001402 | System authentication error. | The authentication system is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70020002 | Internal network error. | The internal network is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70001401 | Internal system error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
