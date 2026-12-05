---
title: "Obtaining HUAWEI ID User Information: Mobile Number"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone
fileName: account-api-get-user-info-get-phone
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Obtaining User Information"
updated: "2026-12-02 11:55:14"
---
# Obtaining HUAWEI ID User Information: Mobile Number

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

In the scenario of [obtaining the mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber), this API is called by your app server from the Account Kit server to obtain the UnionID, OpenID, mobile number authorized by the user, and other related information.

#### Use Cases

Your app has obtained an access token using the authorization code, and needs to obtain the UnionID, OpenID, mobile number authorized by the user, and other related information. This function is usually used for atomic services and games.

#### Constraints

- Ensure normal network connection on the caller side.
- Before obtaining the mobile number, your app needs to request the **phone** scope (required for obtaining the mobile number) and pass this scope when requesting an authorization code. For details, please refer to the [service process](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber#service-process).

If your app has not requested the **phone** scope (required for obtaining the mobile number) or does not include the **phone** scope when requesting an authorization code, the response will not contain the mobile number after this API is successfully called.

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
| access_token | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). Ensure that the app includes the **phone** scope when requesting the authorization code, so that the authorization code carries this scope when it is used to obtain the access token. |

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
| mobileNumber | No | String | Mobile number authorized by a user to your app, either the mobile number bound to the HUAWEI ID or a mobile number selected by the user. For details, please refer to [Obtaining the Mobile Number](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber). **mobileNumber** is not returned in the following scenarios: - The user has not bound a mobile number. - The mobile number authorized by the user is unassociated from the HUAWEI ID. - The app does not have the **phone** scope. - The **phone** scope is not passed in the request to obtain an authorization code. |
| purePhoneNumber | No | String | Mobile number without the international call prefix and country/region code. If **mobileNumber** is not returned, this parameter is not returned. |
| phoneCountryCode | No | String | International call prefix (**00**) and country/region code of **purePhoneNumber**. If **mobileNumber** is not returned, this parameter is not returned. |

Unless otherwise specified, the mobile number returned by the Account Kit server is in the following format (the returned data is in plaintext):

- If the HUAWEI ID is registered in the Chinese mainland and bound to a Chinese mainland mobile number, the mobile number is returned without the international call prefix and country/region code, for example, **111****0008**.
- In other cases, the format is as follows: international call prefix (00) + country/region code + mobile number, for example, **0085261*****67** (Hong Kong SAR) and **00798*****4560** (Russia).

If the API fails to be called, the response body is as follows.

| Parameter | Location | Type | Description |
| --- | --- | --- | --- |
| NSP_STATUS | header | String | Error code. For details, please refer to [HTTP Response Codes](#http-response-codes). |
| error | body | String | Error description. |

#### Response Example

#### Request Success

- For HUAWEI IDs registered in the Chinese mainland and bound to a Chinese mainland mobile number:

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "openID": "AQAxrBzThFv*****lv9tV_4rMCc",
    "unionID": "AQAxrB1HNA*****n-IfWRSUVq2M7xU",
    // Mobile number authorized by the user, in plaintext format.
    "mobileNumber": "191******08",
    // Mobile number excluding the international call prefix and country/region code, in plaintext format.
    "purePhoneNumber": "191******08",
    "phoneCountryCode": "0086"
}
```

- For other cases:

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
    "openID": "AQAxrBzThFv*****lv9tV_4rMCc",
    "unionID": "AQAxrB1HNA*****n-IfWRSUVq2M7xU",
    // Mobile number authorized by the user, in plaintext format.
    "mobileNumber": "00790******43",
    // Mobile number excluding the international call prefix and country/region code, in plaintext format.
    "purePhoneNumber": "90******43",
    "phoneCountryCode": "007"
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

/**
 * Obtain the mobile number of a HUAWEI ID user.
 */
public class GetUserMobileDemo {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining the mobile number of a HUAWEI ID user.
        String url = "https://account.cloud.huawei.com/rest.php?nsp_svc=GOpen.User.getInfo";
        // Replace it with the obtained user-level access token.
        String accessToken = "<Access Token>";
        JSONObject result = getInfo(url, accessToken);
        // Parse the result to obtain openID.
        String openID = result.getString("openID");
        // Parse the result to obtain unionID.
        String unionID = result.getString("unionID");
        // Parse the result to obtain mobileNumber.
        String mobileNumber = result.getString("mobileNumber");
        // Parse the result to obtain purePhoneNumber.
        String purePhoneNumber = result.getString("purePhoneNumber");
        // Parse the result to obtain phoneCountryCode.
        String phoneCountryCode = result.getString("phoneCountryCode");
    }

    private static JSONObject getInfo(String url, String accessToken) throws IOException {
        HttpPost httpPost = new HttpPost(url);
        List<NameValuePair> request = new ArrayList<>();
        request.add(new BasicNameValuePair("access_token", accessToken));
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
| 6 | The session is invalid or has timed out (**session timeout**). Possible causes: - The access token is invalid or has expired. - The access token format is incorrect. - Other internal causes. | - Check whether the passed parameters are correct. If yes, try to obtain a new access token. - For access tokens that have not been URL-encoded, please refer to the [sample code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone#sample-code) for instructions on how to assemble the parameters. - Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 105 | Parameter error. | Modify the value according to the API Reference. |
| 403 | No access permission. | Go to AppGallery Connect to request scopes for your app. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions). |
| 500 | Internal API error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Try again later. |
| 70001402 | System authentication error. | The authentication system is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70020002 | Internal network error. | The internal network is abnormal. If the error persists after retry, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70001401 | Internal system error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
