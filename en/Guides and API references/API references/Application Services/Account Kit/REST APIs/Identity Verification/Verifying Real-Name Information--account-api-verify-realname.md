---
title: "Verifying Real-Name Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-verify-realname
fileName: account-api-verify-realname
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Identity Verification"
updated: "2026-12-02 11:55:15"
---
# Verifying Real-Name Information

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

This API is temporarily unavailable.

#### Functions

Your app server calls this API on the Account Kit server to verify whether the user-provided real-name information matches the information associated with the HUAWEI ID.

#### Use Cases

After obtaining an access token using an authorization code, your app verifies the real-name information provided by a user against the real-name information associated with their HUAWEI ID, and retrieves the verification result.

#### Constraints

This API is temporarily unavailable.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> Account Kit server
- **URL:** https://openrealname.cloud.huawei.com/rest.php?nsp_svc=OpenRealName.User.verifyRealName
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
| access_token | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). **NOTE** In this scenario, an access token can only be used once. Subsequent attempts to use it will result in an **access forbidden** error. |
| sceneID | Yes | Integer | Scenario. **0**: Use the real-name information associated with a HUAWEI ID to verify a user's name, ID document type, and ID number. **1**: Use the real-name information associated with a HUAWEI ID to verify a user's name, ID document type, ID number, and face. **2**: Use the real-name information associated with a HUAWEI ID to verify a user's face. |
| idType | Yes | Integer | Enumeration object of ID types. **1**: UserID **2**: OpenID **3**: UnionID |
| idValue | Yes | String | ID value, for example, UnionID and OpenID of a user. The value type is defined by **idType**. |
| ctfType | No | Integer | ID document type. **1**: ID card (This parameter needs to be passed when **sceneID** is set to **0** or **1**.) |
| realName | No | String | Real name to be verified. The name must be hashed using the SHA-512 algorithm, and is mandatory when **sceneID** is set to **0** or **1**. |
| ctfCode | No | String | ID card number to be verified. If the number ends with x, convert it to uppercase X for verification. The number must be hashed using the SHA-512 algorithm, and is mandatory when **sceneID** is set to **0** or **1**. |
| supportAlg | Yes | String | Signing algorithm type of the returned **verifyToken**. - RS256 - PS256 - ES256 |

#### Request Example

Send a POST request. Example:

```
POST /rest.php?nsp_svc=OpenRealName.User.verifyRealName HTTP/1.1
Host: openrealname.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

access_token=<access_token>&sceneID=1&ctfType=1&realName=<realName>&ctfCode=<ctfCode>&idType=2&idValue=<idValue>&supportAlg=PS256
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
| state | Yes | Integer | Real-name verification status. The options are as follows: **0**: not verified **1**: verified **2**: being verified |
| realNameLevel | No | Integer | Level of real-name verification. **0**: identity not verified **10**: information submitted, pending verification by an authoritative source **20**: identity verified via the submitted name and ID number **30**: identity verified via the submitted ID photo **35**: identity verified via the linked bank card **40**: identity verified via facial recognition |
| verifyResult | No | Integer | Consistency check result. **0**: Information is consistent. **1**: Names are inconsistent. **2**: The name does not match the ID number. |
| verifyToken | No | String | Token returned after the verification is successful. The value is in JWT format. |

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
    "state": 1,
    "verifyResult": 0,
    "realNameLevel": 20,
    "verifyToken": "eyJraWQ****Aad-dw"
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
import lombok.extern.slf4j.Slf4j;
import org.apache.http.NameValuePair;
import org.apache.http.client.entity.UrlEncodedFormEntity;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.message.BasicNameValuePair;
import javax.xml.bind.annotation.adapters.HexBinaryAdapter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Verify real-name information.
 */
@Slf4j
public class VerifyRealNameDemo {

  public static void main(String[] args) throws IOException {
    // URL of the API for verifying real-name information.
    String url = "https://openrealname.cloud.huawei.com/rest.php?nsp_svc=OpenRealName.User.verifyRealName";
    // Replace it with the access token you obtained.
    String accessToken = "<Access Token>";
    // Replace it with the desired scenario ID.
    Integer sceneID = 1;
    // Name to be verified. This parameter is mandatory when sceneID is 0 or 1. (Note: Do not perform SHA-512 hashing here; the subsequent logic handles it.)
    String realName = "<realName>";
    // Replace it with the ID card number from the real-name information to be verified. Do not perform SHA-512 hashing here; the subsequent logic handles it.
    String ctfCode = "<ctfCode>";
    // Type of the ID document. This parameter is mandatory and must be set to 1 when sceneID is 0 or 1. Set it to null when sceneID is not 0 or 1.
    Integer ctfType = 1;
    // Replace it with the actual idType for your scenario (1: UserID; 2: OpenID; 3: UnionID).
    Integer idType = 2;
    // Replace it with the actual idValue (the user's identifier corresponding to idType, such as a UserID, an OpenID, or a UnionID).
    String idValue = "<idValue>";

    JSONObject result = verifyRealName(url, accessToken, sceneID, realName, ctfCode, ctfType, idType, idValue);

    // Parse the result to obtain state.
    Integer state = result.getInteger("state");
    // Parse the result to obtain realNameLevel.
    Integer realNameLevel = result.getInteger("realNameLevel");
    // Parse the result to obtain verifyResult.
    Integer verifyResult = result.getInteger("verifyResult");
    // Parse the result to obtain verifyToken.
    String verifyToken = result.getString("verifyToken");
  }

  /**
   * Call Account Kit to verify real-name information.
   *
   * @param url URL of the API for verifying real-name information.
   * @param accessToken Access Token
   * @param sceneID Scenario ID. 0: Use the real-name information associated with a HUAWEI ID to verify a user's name, ID document type, and ID number. 1: Use the real-name information associated with a HUAWEI ID to verify a user's name, ID document type, ID number, and face. 2: Use the real-name information associated with a HUAWEI ID to verify a user's face.
   * @param realName Name to be verified. This parameter is mandatory when sceneID is 0 or 1. (Note: Do not perform SHA-512 hashing here; the subsequent logic handles it.) Set it to null when sceneID is not 0 or 1.
   * @param ctfCode ID card number to be verified. This parameter is mandatory when sceneID is 0 or 1. (Note: Do not perform SHA-512 hashing here; the subsequent logic handles it.) Set it to null when sceneID is not 0 or 1.
   * @param ctfType Type of the ID document. This parameter is mandatory and must be set to 1 when sceneID is 0 or 1. Set it to null when sceneID is not 0 or 1.
   * @param idType ID type enumeration. 1: UserID; 2: OpenID; 3: UnionID.
   * @param idValue User identifier corresponding to idType, such as a UserID, a UnionID, or an OpenID.
   * @return JSONObject Service response data.
   * @throws IOException An error occurs during the API call.
   */
  private static JSONObject verifyRealName (
          String url, String accessToken, Integer sceneID,
          String realName, String ctfCode, Integer ctfType,
          Integer idType, String idValue
  ) throws IOException {
    HttpPost httpPost = new HttpPost(url);
    List<NameValuePair> request = new ArrayList<>();
    request.add(new BasicNameValuePair("access_token", accessToken));
    request.add(new BasicNameValuePair("sceneID", String.valueOf(sceneID)));
    request.add(new BasicNameValuePair("realName", encryptBySHA512(realName)));
    request.add(new BasicNameValuePair("ctfCode", encryptBySHA512(ctfCode.toUpperCase(Locale.US))));
    if (ctfType != null) {
      request.add(new BasicNameValuePair("ctfType", String.valueOf(ctfType)));
    }
    request.add(new BasicNameValuePair("idType", String.valueOf(idType)));
    request.add(new BasicNameValuePair("idValue", idValue));
    // Adjust the value of supportAlg based on the actual situation.
    request.add(new BasicNameValuePair("supportAlg", "PS256"));
    httpPost.setHeader("Content-Type", "application/x-www-form-urlencoded");
    httpPost.setEntity(new UrlEncodedFormEntity(request));
    // Use the default exception handling logic. For custom exception handling, use the CallUtils#remoteCall(HttpUriRequest, BiFunction<CloseableHttpResponse,String,E>) API.
    return CallUtils.toJsonObject(CallUtils.remoteCall(httpPost));
  }

  private static String encryptBySHA512(String str) {
    try {
      MessageDigest md = MessageDigest.getInstance("SHA-512");
      return new HexBinaryAdapter().marshal(md.digest(str.getBytes(StandardCharsets.UTF_8)))
              .toLowerCase(Locale.US);
    } catch (NoSuchAlgorithmException e) {
      log.error("no such alg", e);
    }
    return null;
  }
}
```

#### HTTP Response Codes

| HTTP Response Code | Description | Solution |
| --- | --- | --- |
| 200 | The API call is successful. The actual service processing result is indicated by **NSP_STATUS** in the response header. | - |
| 400 | Parameter error. | Ensure that the request parameters comply with the specifications. |
| 403 | No access permission. | Check the network environment configuration to see if the access is blocked by the caller's network security policy. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 404 | Service not found. | Ensure that the request URI is correct. |
| 405 | Unsupported HTTP request method. | Ensure that the method for the HTTP request complies with the API specifications. |
| 500 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 502 | Connection error. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Rate limiting has been triggered by the system. Try again later. |
| 504 | Connection timed out. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 590 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |

The **NSP_STATUS** field in the response header will not be returned if the service processing is successful.

| NSP_STATUS | Description | Solution |
| --- | --- | --- |
| 6 | Session invalidated (**session timeout**). Possible causes: - The access token is invalid or has expired. - The access token format is incorrect. | - For invalid or expired access tokens, check whether the passed parameters are correct. If yes, try to obtain a new access token. - For access tokens that have not been URL-encoded, please refer to the [sample code](#sample-code) for instructions on how to assemble the parameters. |
| 105 | Incorrect value of **nsp_svc** in the request URL. | Ensure that **nsp_svc** in the request URL is correct. |
| 403 | No access permission. | Check related [constraints](#constraints). |
| 500 | Internal API error. | Rectify the error based on the returned error description. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | API rate limiting triggered. | The API is called too frequently. Try again later. |
| 70001201 | Request parameter error. | Locate the error cause based on the error description, rectify the error, and try again. |
| 70001401 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70009019 | The real-name information does not exist. | Guide the user to complete real-name verification or use a real-name verified account. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
