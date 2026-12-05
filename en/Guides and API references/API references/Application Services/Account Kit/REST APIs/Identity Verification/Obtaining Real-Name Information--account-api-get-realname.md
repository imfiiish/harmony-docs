---
title: "Obtaining Real-Name Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-realname
fileName: account-api-get-realname
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Identity Verification"
updated: "2026-12-02 11:55:11"
---
# Obtaining Real-Name Information

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

This API is temporarily unavailable.

#### Functions

This API is called by your app server from the Account Kit server to obtain the real-name information (name and ID number) of a HUAWEI ID.

#### Use Cases

After obtaining an access token using an authorization code, your app needs to obtain the real-name information (name and ID number) of a HUAWEI ID.

#### Constraints

This API is temporarily unavailable.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server -> Account Kit server
- **URL**: https://openrealname.cloud.huawei.com/rest.php?nsp_svc=OpenRealName.User.getDetailInfo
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
| access_token | Yes | String | Access token obtained by calling the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). |
| queryRangeFlag | Yes | String | Real-name information query scope. The value is always **0001**. |
| serviceAccountClientID | Yes | String | Service account. The value of this parameter is the same as that of **sub_account** in the service account key file that you generate under **Credentials** on the [HUAWEI Developers console](https://developer.huawei.com/consumer/en/console/service/AppService). |
| serviceAccountKeyID | Yes | String | Service account key ID. The value of this parameter is the same as that of **key_id** in the key file generated when the service account key is created. |

#### Request Example

Send a POST request. Example:

```
POST /rest.php?nsp_svc=OpenRealName.User.getDetailInfo HTTP/1.1
Host: openrealname.cloud.huawei.com
Content-Type: application/x-www-form-urlencoded

access_token=<access_token>&queryRangeFlag=0001&serviceAccountClientID=<serviceAccountClientID>&serviceAccountKeyID=<serviceAccountKeyID>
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
| encryptedInfo | No | String | Encrypted name and ID card number. Use the Base64.decodeBase64 method to decode the string and use the private key corresponding to the **serviceAccountKeyID** passed in the request to decrypt the string. The decryption algorithm is RSA/ECB/OAEPWithSHA-256AndMGF1Padding. After decryption, you can obtain the plaintext name and ID card number in JSON format, for example, {realName:xxx, ctfCode:xxx**xxx}. **encryptedInfo** is not returned in the following scenarios: - The app does not have the permission to obtain real-name information. - The scope for obtaining real-name information is not passed in the request to obtain an authorization code. |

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
    "encryptedInfo": "Uqk1s2m2Go-wN0bZIvgDawGUXjQb5i73pyhwQp******************ytyISICH0zSKP87zrw"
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
import org.apache.commons.codec.binary.Base64;
import org.apache.http.NameValuePair;
import org.apache.http.client.entity.UrlEncodedFormEntity;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.message.BasicNameValuePair;
import javax.crypto.Cipher;
import javax.crypto.spec.OAEPParameterSpec;
import javax.crypto.spec.PSource;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.security.KeyFactory;
import java.security.PrivateKey;
import java.security.spec.MGF1ParameterSpec;
import java.security.spec.PKCS8EncodedKeySpec;
import java.util.ArrayList;
import java.util.List;

/**
 * Obtain real-name information.
 */
@Slf4j
public class GetDetailInfoDemo {

  public static void main(String[] args) throws IOException {
    // URL of the API for obtaining real-name information.
    String url = "https://openrealname.cloud.huawei.com/rest.php?nsp_svc=OpenRealName.User.getDetailInfo";
    // Replace it with the access token you obtained.
    String accessToken = "<Access Token>";
    // Replace it with the value of sub_account in the key file generated during service account creation.
    String serviceAccountClientID = "<Service Account Client ID>";
    // Replace it with the value of key_id in the key file generated during service account creation.
    String serviceAccountKeyID = "<Service Account Key ID>";
    // Private key used to decrypt the API response. Replace it with the private key assigned to your service account during account creation. (Remove the "-----BEGIN PRIVATE KEY-----\n" prefix and "\n-----END PRIVATE KEY-----\n" suffix, using only the core key material in between.)
    String privateKey = "<Private Key>";
    JSONObject result = getDetailInfo(url, accessToken, serviceAccountClientID, serviceAccountKeyID);
    // Parse the result to obtain encryptedInfo.
    String encryptedInfo = result.getString("encryptedInfo");
    // Decrypt encryptedInfo.
    String plainData = null;
    try {
      plainData = decryptByPrivateKey(Base64.decodeBase64(encryptedInfo), privateKey);
    } catch (GeneralSecurityException e) {
      // Handle the decryption failure, for example, by printing logs.
      log.error("decrypt encryptedInfo failed");
    }
  }

  private static JSONObject getDetailInfo(String url, String accessToken, String serviceAccountClientID, String serviceAccountKeyID) throws IOException {
    HttpPost httpPost = new HttpPost(url);
    List<NameValuePair> request = new ArrayList<>();
    request.add(new BasicNameValuePair("access_token", accessToken));
    request.add(new BasicNameValuePair("serviceAccountClientID", serviceAccountClientID));
    request.add(new BasicNameValuePair("serviceAccountKeyID", serviceAccountKeyID));
    // Pass the fixed value 0001.
    request.add(new BasicNameValuePair("queryRangeFlag", "0001"));
    httpPost.setHeader("Content-Type", "application/x-www-form-urlencoded");
    httpPost.setEntity(new UrlEncodedFormEntity(request));
    // Use the default exception handling logic. For custom exception handling, use the CallUtils#remoteCall(HttpUriRequest, BiFunction<CloseableHttpResponse,String,E>) API.
    return CallUtils.toJsonObject(CallUtils.remoteCall(httpPost));
  }

  public static String decryptByPrivateKey(byte[] data, String privateKey) throws GeneralSecurityException {
    String KEY_RSA = "RSA";
    String KEY_RSA_OAEP = "RSA/ECB/OAEPWithSHA-256AndMGF1Padding";
    byte[] bytes = Base64.decodeBase64(privateKey);
    PKCS8EncodedKeySpec keySpec = new PKCS8EncodedKeySpec(bytes);
    PrivateKey pk = KeyFactory.getInstance(KEY_RSA).generatePrivate(keySpec);
    Cipher cipher = Cipher.getInstance(KEY_RSA_OAEP);
    OAEPParameterSpec spec = new OAEPParameterSpec("SHA-256", "MGF1", MGF1ParameterSpec.SHA256,
            PSource.PSpecified.DEFAULT);
    cipher.init(Cipher.DECRYPT_MODE, pk, spec);
    return new String(cipher.doFinal(data), StandardCharsets.UTF_8);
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
| 70001401 | Internal service error. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 70009019 | The real-name information does not exist. | Guide the user to complete real-name verification or use a real-name verified account. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
