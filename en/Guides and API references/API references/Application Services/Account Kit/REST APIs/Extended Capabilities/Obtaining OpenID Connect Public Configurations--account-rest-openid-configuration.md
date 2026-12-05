---
title: "Obtaining OpenID Connect Public Configurations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-rest-openid-configuration
fileName: account-rest-openid-configuration
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Extended Capabilities"
updated: "2026-12-02 11:55:15"
---
# Obtaining OpenID Connect Public Configurations

To ensure secure network access, use the TLS 1.2 protocol and supported cipher suites. If your app server accesses Account Kit using TLS 1.0, TLS 1.1, or unsupported cipher suites, the connection may fail.

For details about TLS 1.2 and supported cipher suites, please refer to [TLS Protocol and Cipher Suites](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-common#tls-protocol-and-cipher-suites).

#### Functions

This API is used to obtain OpenID Connect public configurations.

#### Use Cases

Your app calls this API to obtain public configuration information about the OAuth2 service, such as authorization, token obtaining, authorization revocation, JWT public key, and other access endpoint information.

#### Constraints

Ensure normal network connection on the caller side.

#### Prototype

- **Protocol:** HTTPS POST/GET
- **Direction:** Your server -> Account Kit server
- **URL:** https://oauth-login.cloud.huawei.com/.well-known/openid-configuration
- **Data format:**
  Response: Content-Type: application/json

#### Request Parameters

None

#### Request Example

Send a POST request. Example:

```
POST /.well-known/openid-configuration HTTP/1.1
Host: oauth-login.cloud.huawei.com
```

Send a GET request. Example:

```
GET /.well-known/openid-configuration HTTP/1.1
Host: oauth-login.cloud.huawei.com
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json**. |

#### Response Body

| **Parameter** | Mandatory | Type | Description |
| --- | --- | --- | --- |
| issuer | Yes | String | Issuer. |
| authorization_endpoint | Yes | String | Authorization endpoint. |
| token_endpoint | Yes | String | Token endpoint. |
| revocation_endpoint | Yes | String | Authorization revocation endpoint. |
| jwks_uri | Yes | String | Endpoint for obtaining the JWT public key information. |
| response_modes_supported | Yes | String[] | Supported response modes for identity verification. The value is always **["form_post"]**, indicating that the authorization code is returned via HTTP POST form submission. |
| response_types_supported | Yes | String[] | Supported authorization type. The value is always **["code"]**, indicating that the authorization code mode is supported. |
| subject_types_supported | Yes | String[] | Supported subject type. The value is always **["pairwise"]**, indicating that the OpenID provider (OP) will assign a distinct **sub** value to each relying party (RP), thereby protecting user uniqueness across different RPs. |
| id_token_signing_alg_values_supported | Yes | String[] | Supported ID token signing algorithms. - **RS256** - **PS256** |
| scopes_supported | Yes | String[] | Supported scopes. The following scopes are supported: - **openid** - **email** - **profile** |
| token_endpoint_auth_methods_supported | Yes | String[] | List of client authentication methods supported at the token endpoint. The value is always **["client_secret_post"]**, indicating that the client ID and client secret are passed to the authorization server as form fields using the HTTP POST method. |
| claims_supported | Yes | String[] | Supported claims. - **aud**: client ID - **email**: user email - **email_verified**: whether the email address has been verified - **exp**: time when the ID token expires - **family_name**: family name of the user - **given_name**: given name of the user (excluding the family name) - **iat**: time when the ID token is issued - **iss**: issuer of the ID token - **locale**: preferred language and region of the user - **name**: full name of the user - **picture**: URL of the user's avatar - **sub**: unique user ID (UnionID) - **display_name**: user nickname |
| code_challenge_methods_supported | Yes | String[] | Method of encoding **code_verifier** in PKCE authorization. The value is always **["S256"]**, indicating that the SHA-256 algorithm is used for encoding. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json

{
   "issuer": "https://accounts.huawei.com",
   "authorization_endpoint": "https://oauth-login.cloud.huawei.com/oauth2/v3/authorize",
   "token_endpoint": "https://oauth-login.cloud.huawei.com/oauth2/v3/token",
   "revocation_endpoint": "https://oauth-login.cloud.huawei.com/oauth2/v3/revoke",
   "jwks_uri": "https://oauth-login.cloud.huawei.com/oauth2/v3/certs",
   "response_modes_supported": [
      "form_post"
   ],
   "response_types_supported": [
      "code"
   ],
   "subject_types_supported": [
      "pairwise"
   ],
   "id_token_signing_alg_values_supported": [
      "RS256",
      "PS256"
   ],
   "scopes_supported": [
      "openid",
      "email",
      "profile"
   ],
   "token_endpoint_auth_methods_supported": [
      "client_secret_post"
   ],
   "claims_supported": [
       "aud",
       "email",
       "email_verified",
       "exp",
       "family_name",
       "given_name",
       "iat",
       "iss",
       "locale",
       "name",
       "picture",
       "sub",
       "display_name"
    ],
    "code_challenge_methods_supported": [
        "S256"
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
 * Obtain OpenID Connect public configurations.
 */
public class GetOpenIdConnect {
    public static void main(String[] args) throws IOException {
        // URL of the API for obtaining public configuration information about OpenID Connect.
        String url = "https://oauth-login.cloud.huawei.com/.well-known/openid-configuration";
        HttpGet httpGet = new HttpGet(url);
        JSONObject result = CallUtils.toJsonObject(CallUtils.remoteCallOAuth(httpGet));
        // Parse the result to obtain issuer.
        String issuer = result.getString("issuer");
        // Parse the result to obtain authorization_endpoint.
        String authorizationEndpoint = result.getString("authorization_endpoint");
        // Parse the result to obtain token_endpoint.
        String tokenEndpoint = result.getString("token_endpoint");
        // Parse the result to obtain revocation_endpoint.
        String revocationEndpoint = result.getString("revocation_endpoint");
        // Parse the result to obtain jwks_uri.
        String jwksUri = result.getString("jwks_uri");
        // Parse the result to obtain response_modes_supported.
        JSONArray responseModesSupported = result.getJSONArray("response_modes_supported");
        // Parse the result to obtain response_types_supported.
        JSONArray responseTypesSupported = result.getJSONArray("response_types_supported");
        // Parse the result to obtain subject_types_supported.
        JSONArray subjectTypesSupported = result.getJSONArray("subject_types_supported");
        // Parse the result to obtain id_token_signing_alg_values_supported.
        JSONArray idTokenSigningAlgValuesSupported = result.getJSONArray("id_token_signing_alg_values_supported");
        // Parse the result to obtain scopes_supported.
        JSONArray scopesSupported = result.getJSONArray("scopes_supported");
        // Parse the result to obtain token_endpoint_auth_methods_supported.
        JSONArray tokenEndpointAuthMethodsSupported = result.getJSONArray("token_endpoint_auth_methods_supported");
        // Parse the result to obtain claims_supported.
        JSONArray claimsSupported = result.getJSONArray("claims_supported");
        // Parse the result to obtain code_challenge_methods_supported.
        JSONArray codeChallengeMethodsSupported = result.getJSONArray("code_challenge_methods_supported");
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
