---
title: "Obtaining the JWT Public Key for ID Token Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-rest-jwt-public-key
fileName: account-rest-jwt-public-key
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Extended Capabilities"
updated: "2026-12-02 11:55:11"
---
# Obtaining the JWT Public Key for ID Token Verification

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is used to obtain the JWT public key information required for parsing and verifying an ID token. This API returns the JWT public keys of the current day and the previous day. The app server can compare the value of **kid** in the ID token with the **kid** returned by this API to obtain the corresponding public keys.

#### Use Cases

After obtaining an ID token, your app needs to parse it to obtain user data and verify the signature.

- The JWT public key is updated at 00:00 every day.
- The JWT public key is the same for PS256 and RS256. For details about how to parse and verify the ID token using the JWT public key, please refer to [Parsing and Verification on the Server](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-12#parsing-and-verification-on-the-server).

#### Constraints

Ensure normal network connection on the caller side.

#### Prototype

- **Protocol:** HTTPS POST/GET
- **Direction:** Your server -> Account Kit server
- **URL:** https://oauth-login.cloud.huawei.com/oauth2/v3/certs
- **Data format:**
  Response: Content-Type: application/json;charset=utf-8

#### Request Parameters

None

#### Request Example

Send a POST request. Example:

```
POST /oauth2/v3/certs HTTP/1.1
Host: oauth-login.cloud.huawei.com
```

Send a GET request. Example:

```
GET /oauth2/v3/certs HTTP/1.1
Host: oauth-login.cloud.huawei.com
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=utf-8**. |

#### Response Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| keys | Yes | JSONArray | Array of JWT public keys. |

Below lists the fields contained in each element in the **keys** array.

| **Parameter** | Mandatory | Type | Description |
| --- | --- | --- | --- |
| kty | Yes | String | JWK type. The value is always **RSA**. |
| e | Yes | String | Value of **e** in the RSA algorithm. |
| use | Yes | String | Intended use of the key. **sig**: signature. |
| kid | Yes | String | Unique JWK ID. |
| alg | Yes | String | Algorithm type. The value is always **RS256**. |
| n | Yes | String | Value of **n** in the RSA algorithm. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{
  "keys": [
    {
      "kty": "RSA",
      "e": "AQAB",
      "use": "sig",
      "kid": "046fad4b211a9cbfbdc75debb4044901e029ba857c9d84f26f2839ba8aad22e8",
      "alg": "RS256",
      "n": "h_6JivtuClNwkUxMg******ZJKo239SANnkAfIgU6ECY5fxEZdIMBf7RJigO******uMuK064QfT0Dw"
    },
    {
      "kty": "RSA",
      "e": "AQAB",
      "use": "sig",
      "kid": "65f642e667650cc0db5bad81c6781c1f20b00c0ec977e89aaca964e9beafd5d2",
      "alg": "RS256",
      "n": "m8-SeDRLSd-Y02u******BbxzizQfSkEDLRjvksb74S2Bw2qQ82Er58******yoc0j2yujCRZTpiF9-w"
    }
  ]
}
```

#### Sample Code

The Java sample code is as follows. Before running it, [set up the environment for the sample code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#environment-configuration-for-the-sample-code). (Place this sample code and the **CallUtils** utility class in the same directory. If not, manually add the corresponding **import** statement to the sample code.)

```
import com.alibaba.fastjson2.JSONArray;
import com.alibaba.fastjson2.JSONObject;
import org.apache.http.client.methods.HttpGet;
import java.io.IOException;

/**
 * Obtain the JWT public key for ID token verification.
 */
public class GetIdTokenCerts {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining the JWT public key used to verify the ID token.
        String url = "https://oauth-login.cloud.huawei.com/oauth2/v3/certs";
        JSONObject result = CallUtils.toJsonObject(CallUtils.remoteCallOAuth(new HttpGet(url)));
        // Parse relevant fields to obtain keys in the response.
        JSONArray keys = result.getJSONArray("keys");
        for (Object keyInfo : keys) {
            // Obtain the field information in each element in keys.
            JSONObject jsonObj = (JSONObject) keyInfo;
            // Parse the JSON object to obtain kty.
            String kty = jsonObj.getString("kty");
            // Parse the JSON object to obtain e.
            String e = jsonObj.getString("e");
            // Parse the JSON object to obtain use.
            String use = jsonObj.getString("use");
            // Parse the JSON object to obtain kid.
            String kid = jsonObj.getString("kid");
            // Parse the JSON object to obtain alg.
            String alg = jsonObj.getString("alg");
            // Parse the JSON object to obtain n.
            String n = jsonObj.getString("n");
        }
    }
}
```

#### HTTP Response Codes

| HTTP Response Code | Description | Solution |
| --- | --- | --- |
| 200 | Success. | - |
| 403 | No access permission. | Check the network environment configuration to see if the access is blocked by the caller's network security policy. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 404 | Service not found. | Ensure that the request URI is correct. |
| 405 | Unsupported HTTP request method. | Ensure that the method for the HTTP request complies with the API specifications. |
| 500 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 502 | Connection error. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 503 | System rate limiting triggered. | Rate limiting has been triggered by the system. Try again later. |
| 504 | Connection timed out. This typically occurs when network connectivity is unstable. | Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
| 590 | Internal service error. | [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). |
