---
title: "Obtaining the UnionID/OpenID and Mobile Number Bound to a HUAWEI ID with One-Tap Sign-In (Not Recommended)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-getid
fileName: account-api-get-user-info-quicklogin-getid
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Appendix"
updated: "2026-12-02 11:55:08"
---
# Obtaining the UnionID/OpenID and Mobile Number Bound to a HUAWEI ID with One-Tap Sign-In (Not Recommended)

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

To optimize your development experience, Account Kit recommends that you use the new API for [obtaining the UnionID/OpenID and mobile number bound to a HUAWEI ID with one-tap sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-by-code) to develop your app server. This can reduce the number of calls to the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token), simplify the integration, and shorten the overall latency.

#### Functions

This API is called by your app server from the Account Kit server to obtain the UnionID, OpenID, mobile number bound to the HUAWEI ID, and other related information in the scenario of [signing in with HUAWEI ID through just one tap (obtaining the mobile number and UnionID/OpenID)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login). This service is available only to users in the Chinese mainland.

#### Use Cases

Your app has obtained an access token using the authorization code, and needs to obtain the UnionID, OpenID, mobile number bound to the HUAWEI ID, and other related information.

#### Constraints

- Ensure normal network connection on the caller side.
- The one-tap HUAWEI ID sign-in service is available only to users in the Chinese mainland. When your app server requests the mobile number bound to a HUAWEI ID, ensure that your app server is deployed in the Chinese mainland.
- To use the one-tap HUAWEI ID sign-in function, your app first needs to request the **quickLoginMobilePhone** scope. For details, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#prerequisites).

If your app has not requested the **quickLoginMobilePhone** scope (scope for one-tap HUAWEI ID sign-in) or does not include the **quickLoginMobilePhone** scope when requesting the authorization code, the response will not contain the mobile number bound to the HUAWEI ID upon a successful API call.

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
| access_token | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). Ensure that the app includes the **quickLoginMobilePhone** scope when requesting the authorization code, so that the authorization code carries this scope when it is used to obtain the access token. |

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
| loginMobileNumber | No | String | Mobile number bound to the HUAWEI ID. The mobile number is used for one-tap sign-in. For details, please refer to [Signing In with HUAWEI ID Through Just One Tap (Obtaining the Mobile Number, UnionID, and OpenID)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login). **loginMobileNumber** is not returned in the following scenarios: - The user has not bound a mobile number. - The app does not have the **quickLoginMobilePhone** scope. - The **quickLoginMobilePhone** scope is not passed in the request to obtain an authorization code. - The app server is deployed outside the Chinese mainland. |
| loginMobileValid | No | int | Indicates whether the validity of a mobile number, which is bound to a HUAWEI ID, obtained through one-tap sign-in has been verified. If **loginMobileNumber** is not returned, this parameter is not returned. If the value of **verifyPhoneNumber** passed in [LoginPanelParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#loginpanelparams) during one-tap sign-in is **true**, Huawei verifies the mobile number. You can ignore this parameter. If the passed value of **verifyPhoneNumber** is **false**, determine the processing based on the following status values: **0**: indicates that it cannot be proved that the user has ever been reached through the mobile number in the past 90 days and mobile number verification is required. **1**: indicates that it can be proved that the user has ever been reached through the mobile number in the past 90 days and mobile number verification is not required. |
| purePhoneNumber | No | String | Mobile number without a country/region code. The value is derived from **loginMobileNumber** by removing the international call prefix and country/region code. If **loginMobileNumber** is not returned, this parameter is not returned. |
| phoneCountryCode | No | String | International call prefix (**00**) and country/region code of **purePhoneNumber**. If **loginMobileNumber** is not returned, this parameter is not returned. |
| warning | No | String | If the app server is deployed outside the Chinese mainland, this parameter will be returned instead of the mobile number bound to the HUAWEI ID. |

Unless otherwise specified, the mobile number returned by the Account Kit server is in the following format:

- If the HUAWEI ID is registered in the Chinese mainland and bound to a Chinese mainland mobile number, the mobile number is returned without the international call prefix and country/region code, for example, **111****0008**.
- In other cases, the format is as follows: international call prefix (00) + country/region code + mobile number, for example, **0085261*****67** (Hong Kong SAR) and **00798*****4560** (Russia).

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
    "openID": "MDFAMTAxMDA1MTg1QGFlMzM0OWIyOGY0*****MDRiaNTI5ODAxYTA3MDh*****A4ZTZmNTA2ZTE4ZT*****lmNGVmN2E1ZjY1OTg4NWRiaN2QxMzQy*****TU0YWQ3",
    "unionID": "MDF9pBd6xxxxA8iaG4ZNPTw*****3fyXzG9WgUcmY8XibBvQ",
    // Mobile number bound to the HUAWEI ID. The mobile number is used for one-tap sign-in. (The returned data is in plaintext.)
    "loginMobileNumber": "191******08",
    // Real-time validity of the mobile number bound to the HUAWEI ID. The mobile number is obtained through the one-tap sign-in function. Value 0 indicates that the validity needs to be further verified, and value 1 indicates that the mobile number can be directly used.
    "loginMobileValid": 1,
    // Mobile number excluding the international call prefix and country/region code, in plaintext format.
    "purePhoneNumber": "191******08",
    "phoneCountryCode": "0086"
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

#### Requesting from Servers Outside the Chinese Mainland

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "openID": "MDFAMTAxMDA1MTg1QGFlMzM0OWIyOGY0*****MDRiaNTI5ODAxYTA3MDh*****A4ZTZmNTA2ZTE4ZT*****lmNGVmN2E1ZjY1OTg4NWRiaN2QxMzQy*****TU0YWQ3",
    "unionID": "MDETDFsu1k*****KAATfuqNSH*****7AW3Afh*****iaWeQ",
    "warning": "xxx site doesn't support quick login, see the guide for details"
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
 * Obtain the UnionID/OpenID and mobile number bound to a HUAWEI ID with one-tap sign-in.
 */
public class GetMobileByQuickLoginDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining the UnionID/OpenID and mobile number bound to a HUAWEI ID with one-tap sign-in.
        String url = "https://account.cloud.huawei.com/rest.php?nsp_svc=GOpen.User.getInfo";
        // Replace it with the obtained user-level access token.
        String accessToken = "<Access Token>";
        JSONObject result = getQuickLoginMobile(url, accessToken);
        // Parse the result to obtain openID.
        String openID = result.getString("openID");
        // Parse the result to obtain unionID.
        String unionID = result.getString("unionID");
        // Parse the result to obtain loginMobileNumber.
        String loginMobileNumber = result.getString("loginMobileNumber");
        // Parse the result to obtain loginMobileValid.
        Integer loginMobileValid = result.getInteger("loginMobileValid");
        // Parse the result to obtain purePhoneNumber.
        String purePhoneNumber = result.getString("purePhoneNumber");
        // Parse the result to obtain phoneCountryCode.
        String phoneCountryCode = result.getString("phoneCountryCode");
        // Parse the result to obtain warning.
        String warning = result.getString("warning");
    }

    private static JSONObject getQuickLoginMobile(String url, String accessToken) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("access_token", accessToken));
        httpPost.setHeader("Content-Type", "application/x-www-form-urlencoded");
        httpPost.setEntity(new UrlEncodedFormEntity(request));
        // For custom exception handling, use the CallUtils#remoteCall(HttpUriRequest, BiFunction<CloseableHttpResponse,String,E>) API.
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
| 6 | The session is invalid or has timed out (**session timeout**). Possible causes: - The access token is invalid or has expired. - The access token format is incorrect. - Other internal causes. | - Check whether the passed parameters are correct. If yes, try to obtain a new access token. - For access tokens that have not been URL-encoded, please refer to the [sample code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar#sample-code) for instructions on how to assemble the parameters. - Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 403 | No access permission. | Go to AppGallery Connect to request scopes for your app. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions). |
| 500 | Internal API error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Try again later. |
| 70001402 | System authentication error. | The authentication system is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70020002 | Internal network error. | The internal network is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70001401 | Internal system error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
