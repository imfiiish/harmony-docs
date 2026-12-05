---
title: "Obtaining Authorization from the Server"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661
fileName: agc-help-connect-api-obtain-server-auth-0000002271134661
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API"
updated: "2026-04-03 06:34:14"
---
# Obtaining Authorization from the Server

To call an AppGallery Connect API, you need to obtain authorization from the AppGallery Connect server. You can obtain authorization in the following ways:

- [(Recommended) Service Account mode](#section104621343151212)
  You can use Service Accounts to implement authentication between server-to-server API calls, which is more secure than the API client mode.
  Service Accounts will replace API clients. When creating new credentials, create a Service Account instead of an API client, and switch your current API clients to Service Accounts as soon as possible.
- [API client mode](#section1679462873111)
  In this mode, you can access APIs from your app with the permissions assigned to your API client role. Use this mode when you need to connect your own IT system to AppGallery Connect.
- [OAuth client mode](#section797720532313)
  The OAuth client enables your app to provide various management services for users, who can be Huawei developers. Users can sign in to your app using HUAWEI IDs and access APIs according to the permissions assigned to their roles in the team. Use this mode when you are developing a third-party IDE or development tool that needs to connect to AppGallery Connect.
  The OAuth client mode is available only to platform developers, not common app developers.

#### (Recommended) Service Account Mode

To call an API in Service Account mode, you need to manage your Service Account in AppGallery Connect.

The basic process is as follows:

1. Create a Service Account.
2. Obtain an authentication token.
3. Access an API.

#### Creating a Service Account

A Service Account is an identity credential used by AppGallery Connect to manage user access to AppGallery Connect APIs. You can create different Service Accounts for various roles so that the roles can access relevant APIs. Before accessing an API, you must create a Service Account with the API access permission.

1. Sign in to AppGallery Connect and click Users and permissions.
2. In the navigation pane, choose API key > Connect API, click the Service Account tab, and click Create.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/iZKYOX8pSaq8TUvZQHbatw/en-us_image_0000002555034583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A6D0FF305749AB72F1CACDC15D80F7991D186427AA7AA1846A4E2C34311441F)
3. In the Create Service Account window, configure the Service Account information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/YxRXro-jR56Vsc-o8NqzZg/en-us_image_0000002524154630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=49A9142F518FFA9E95664C64FFB015EE43A2B3E18362068158A92180589AA8B7)
  | Parameter | Description |
  | --- | --- |
  | Name | Enter a custom Service Account name. |
  | Type | Select a type for the Service Account to be created. The Connect API requires developer-level credentials. Therefore, select **Developer-level**. A maximum of 100 developer-level Service Accounts can be created. |
  | Roles | The selected roles determine the permissions granted to the Service Account. For details about the permissions of each role, please refer to [Roles and Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-rolepermission-0000002271930352). |
4. After the Service Account is created, the credential file ******private.json will be automatically downloaded. Keep it properly.
  ```
  {
      "project_id": "",
      "key_id": "79******b9",
      "private_key": "-----BEGIN PRIVATE KEY-----\n******\n-----END PRIVATE KEY-----\n",
      "sub_account": "10*****19",
      "auth_uri": "https://******",
      "token_uri": "https://oauth-login.cloud.huawei.com/oauth2/v3/token",
      "auth_provider_cert_uri": "https://******",
      "client_cert_uri": "https://******"
  }
  ```
5. (Optional) Click Add in the Operation column of the Service Account. AppGallery Connect will generate a new key for you and automatically download the credential file containing the new key. A maximum of 10 keys can be added to a Service Account.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/l7vUIm29QYWzp6uxy_6G1A/en-us_image_0000002555049701.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CE7F5391D4774BE17A31BB1AC4AB2C2390D348DD186E4614676175E990184DC)
  To delete a key, click the delete icon next to the corresponding key ID. If there are more than three keys, click **More** to open the **Manage key IDs** window and delete the unneeded keys.
  Deleting a key will delete its associated API permissions and resources. Therefore, exercise caution when performing this operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ywKzwTYLRmSNHJeIbOZaJw/en-us_image_0000002555169683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5FE4E89D6435013BE97E8FBEF1CEBBA24DC05999CD3F026A1E4FBFD2074CF40)
6. (Optional) The Service Account is automatically enabled after being created. You can also click Disable in the Operation column to disable the Service Account.
  Disabling a Service Account prevents it from authenticating with APIs and may cause resources that rely on it to stop functioning properly. Therefore, exercise caution when performing this operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/pHyIZCv1SFW8sLsIj2ezmg/en-us_image_0000002524010294.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE08061EE656188002D1467553B0C2DAE3F00103B4D1963DC65BA7642FD10C85)
  To enable the Service Account again, click **Enable** in the **Operation** column.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/RCDN-oCLTUiUWczADmfkag/en-us_image_0000002555050229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=058B9836E697262EE4F74B110407D64C6069912828B4E3FF643B65EDCBE35E2A)

#### Obtaining an Authentication Token

After creating a Service Account, you can use the **key_id** and **private_key** fields returned in the credential file to obtain an authentication token to access AppGallery Connect APIs.

A Service Account authentication token is a string in JSON Web Token (JWT) format. The JWT data format consists of a header, payload, and signature. An example is as follows: **eyJraWQiOiIx******.eyJhdWQiOiJodHR******.QRodgXa2xeXSt4Gp**

1. Generate the JWT header data.
  Construct the JSON body using the **key_id** field in the file, Base64-encode the JSON body, and generate the header data, for example, **eyJraWQiOiIx**.
  ```
  {
    "kid": "79******b9",
    "typ": "JWT",
    "alg": "PS256"
  }
  ```
  | Parameter | Description |
  | --- | --- |
  | kid | Set this parameter to the value of **key_id** in the JSON credential file. |
  | typ | Data type. The value must be **JWT**. |
  | alg | Algorithm type. The value must be **PS256**. |
2. Generate the JWT payload data.
  Construct the JSON body using the **sub_account** field in the file, Base64-encode the JSON body, and generate the payload data, for example, **eyJhdWQiOiJodHR**.
  ```
  {
    "aud": "https://oauth-login.cloud.huawei.com/oauth2/v3/token",
    "iss": "10*****19",
    "exp": 1581410664,
    "iat": 1581407064
  }
  ```
  | Parameter | Description |
  | --- | --- |
  | aud | The value must be **https://oauth-login.cloud.huawei.com/oauth2/v3/token**. |
  | iss | Value of the **sub_account** field in the JSON credential file, which identifies the data generator. |
  | exp | JWT expiration time, expressed as a UTC timestamp, which is 3600 seconds later than the timestamp specified by **iat**. |
  | iat | Time at which the JWT was issued, expressed as a UTC timestamp. It indicates the number of seconds since 00:00:00 on January 1, 1970 (UTC). Your server time must be synchronized with the standard time. |
3. Generate the JWT signature data.
  Concatenate the Base64-encoded header string and the payload string using a period (.). In actual usage, use the **private_key** field (Huawei does not store this; please keep it securely) in the key JSON file to sign the concatenated string with the SHA256withRSA/PSS algorithm and generate the signature data, for example, **QRodgXa2xeXSt4Gp**.

You can obtain the authentication token by referring to the following code in your app. For details about the complete demo, please refer to [Server Sample Code](https://developer.huawei.com/consumer/en/doc/HMSCore-Examples/server-sample-code-0000001057110387).

```
public class JWTGenerateDemo {
    // Replace it with the value of private_key in your JSON file.
    // The private key is shown in plaintext in this demo. In your implementation, encrypt the private key, and extract only the content between
    // '-----BEGIN PRIVATE KEY-----\n' and '\n-----END PRIVATE KEY-----\n'
    private static final String PRIVATE_KEY = "******";

    // Replace it with the value of sub_account in your JSON file.
    private static final String ISS = "10*****19";

    // Replace it with the value of key_id in your JSON file.
    private static final String KID = "79******b9";

    private static final String AUD = "https://oauth-login.cloud.huawei.com/oauth2/v3/token";

    private static final String ALG_PS256 = "PS256";

    private static final String DOT = ".";

    private static PrivateKey getPrivateKey(String key) throws NoSuchAlgorithmException, InvalidKeySpecException {
        PKCS8EncodedKeySpec keySpec = new PKCS8EncodedKeySpec(decodeBase64(key));
        KeyFactory keyFactory = KeyFactory.getInstance("RSA");
        return keyFactory.generatePrivate(keySpec);
    }

    private static byte[] decodeBase64(String Base64Str) {
        return Base64.decodeBase64(Base64Str.getBytes(StandardCharsets.UTF_8));
    }

    private String createJwt()
        throws NoSuchAlgorithmException, InvalidKeySpecException, InvalidKeyException, SignatureException {
        long iat = System.currentTimeMillis() / 1000;
        long exp = iat + 3600;

        // JWT header.
        JSONObject header = new JSONObject();
        header.put("alg", ALG_PS256);
        header.put("kid", KID);
        header.put("typ", "JWT");

        // JWT payload.
        JSONObject payload = new JSONObject();
        payload.put("aud", AUD);
        payload.put("iss", ISS);
        payload.put("exp", exp);
        payload.put("iat", iat);

        // JWT signature.
        byte[] encodeHeaderBytes = Base64.encodeBase64URLSafe(header.toString().getBytes(StandardCharsets.UTF_8));
        byte[] encodePayloadBytes = Base64.encodeBase64URLSafe(payload.toString().getBytes(StandardCharsets.UTF_8));
        String encodeHeader = new String(encodeHeaderBytes, StandardCharsets.UTF_8);
        String encodePayload = new String(encodePayloadBytes, StandardCharsets.UTF_8);
        String jwtHeaderAndPayload = encodeHeader + DOT + encodePayload;
        Signature signatureInstance = Signature.getInstance("SHA256withRSA/PSS", new BouncyCastleProvider());
        signatureInstance.initSign(getPrivateKey(PRIVATE_KEY));
        signatureInstance.update(jwtHeaderAndPayload.getBytes(StandardCharsets.UTF_8));
        String signature =
            new String(Objects.requireNonNull(Base64.encodeBase64URLSafe(signatureInstance.sign())), StandardCharsets.UTF_8);

        return jwtHeaderAndPayload + DOT + signature;
    }

    public static void main(String args[])
        throws InvalidKeySpecException, NoSuchAlgorithmException, SignatureException, InvalidKeyException {
        JWTGenerateDemo JWTGenerateDemo = new JWTGenerateDemo();
        System.out.println(JWTGenerateDemo.createJwt());
    }
}
```

#### Accessing an API

When calling an API, place the obtained access token in the **Authorization** header for authentication.

```
GET /v1/demo/indexes HTTP/1.1
Authorization: Bearer eyJraWQiOiIx******.eyJhdWQiOiJodHR******.QRodgXa2xeXSt4Gp******
Host: connect-api.cloud.huawei.com
```

#### API Client Mode

To call an API in API client mode, you need to manage your API client in AppGallery Connect. The API client can be managed only by your team account holder.

The basic process is as follows:

1. Create an API client.
2. Obtain the token for accessing the API.
3. Access the API.

#### Creating an API Client

An API client is an identity credential used by AppGallery Connect to manage user access to AppGallery Connect APIs. You can create different API clients for various roles so that the roles can access relevant APIs. Before accessing an API, you must create an API client with the permission for accessing the API. The procedure is as follows:

1. Sign in to AppGallery Connect and click Users and permissions.
2. In the navigation pane, choose Connect API under API key, click the API client tab, and click Create.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/iBagXR6IRqa2hxP4vp3x8g/en-us_image_0000002524109662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=09ECC6472619E54C00141805F6E839DED779814CECEAF4217C53AD492D61189B)
3. In the Create API client window, configure the API client information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/rsxz2JugSi6KrXvgonMDng/en-us_image_0000002515834393.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9C681A6666E7AFF72D03AED0BF7E6916B9FA49C30A2733AE35CCBCDE16100C5)
  | Parameter | Description |
  | --- | --- |
  | Name | Enter a custom API client name. |
  | Project | Retain the default value **N/A**, which indicates to create a team-level API client. CAUTION: If the value is not **N/A**, result code 403 will be returned during API calls. |
  | Roles | The selected roles determine the permissions granted to the API client. For details about the permissions of each role, please refer to [Roles and Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-rolepermission-0000002271930352). |
4. After the client is successfully created, the client ID and key will be displayed. You can use the ID and key to obtain the token for accessing APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Bzk1AY7-QeCRVPKw09juHA/en-us_image_0000002523949666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=D40F7FD7406DD00A5C7149CD68D9DE4FF2A7569FECC9A8B234A4AD7FCC9EC0FC)

#### Obtaining the Token for Accessing an API

After you create an API client, it needs to be authenticated by AppGallery Connect. After the authentication is successful, you will obtain an access token to access the AppGallery Connect API. To obtain an access token, you can call the API for [obtaining a token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712).

Java sample code:

```
public static String getToken(String domain, String clientId, String clientSecret) {
    String token = null;
    try {
        HttpPost post = new HttpPost(domain + "/oauth2/v1/token");

        JSONObject keyString = new JSONObject();
        keyString.put("client_id", "18893***83957248");
        keyString.put("client_secret", "B15B497B44E080EBE2C4DE4E74930***52409516B2A1A5C8F0FCD2C579A8EB14");
        keyString.put("grant_type", "client_credentials");

        StringEntity entity = new StringEntity(keyString.toString(), Charset.forName("UTF-8"));
        entity.setContentEncoding("UTF-8");
        entity.setContentType("application/json");
        post.setEntity(entity);

        CloseableHttpClient httpClient = HttpClients.createDefault();
        HttpResponse response = httpClient.execute(post);
        int statusCode = response.getStatusLine().getStatusCode();
        if (statusCode == HttpStatus.SC_OK) {

            BufferedReader br =
                new BufferedReader(new InputStreamReader(response.getEntity().getContent(), Consts.UTF_8));
            String result = br.readLine();
            JSONObject object = JSON.parseObject(result);
            token = object.getString("access_token");
        }

        post.releaseConnection();
        httpClient.close();
    } catch (Exception e) {

    }
    return token;
}
```

After obtaining an access token, you can use the access token for identity authentication when calling an AppGallery Connect API. The validity period of the access token is specified by the returned parameter **expires_in**. If the access token expires, you need to call the API for [obtaining a token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712) to obtain an access token again.

#### Accessing an API

After obtaining an access token, you can use it to call the AppGallery Connect API to complete function development. For details about the API call method, please refer to the API reference document.

#### OAuth Client Mode

The OAuth client mode is available only to platform developers, not common app developers.

To call the AppGallery Connect API in the OAuth client mode, you need to obtain an authorization credential for API access from Huawei. The API access scope is determined by the user's role in their team.

The basic process is as follows:

1. Apply for the API scope.
2. Integrate Huawei's Account Kit.
3. Obtain an access token.
4. Access the API.

#### Applying for the API Scope

If you want to use the OAuth client mode to call the AppGallery Connect API, fill in a request form and send it to [agconnect@huawei.com](mailto:agconnect@huawei.com). In the form, you can specify the APIs that you need to access in **Scope**.

Request template:

- Subject: [OAuth service request]-[Company name]-[Developer account]-[Server app ID]
- Request form: AppGallery Connect API Scope Application Form.xlsx

The following table describes the API scopes provided by AppGallery Connect.

| API Type | Scope URL |
| --- | --- |
| Upload Management API | https://www.huawei.com/auth/agc/publish |
| Provisioning API | https://www.huawei.com/auth/agc/develop |

The preceding scopes are sensitive and must be reviewed by Huawei operations personnel before being used.

#### Integrating Huawei's Account Kit

Account Kit implements the OAuth client mode to access the AppGallery Connect API. To use the mode, you need to integrate Account Kit first.

- For a HarmonyOS app, please refer to this document.
- For an atomic service, please refer to this document.

#### Obtaining an Access Token

After integrating Account Kit, you can obtain an access token upon successful sign-in authorization for API access in OAuth client mode.

- For a HarmonyOS app, please refer to this document.
- For an atomic service, please refer to this document.

#### Accessing an API

After obtaining an access token, you can use it to call the AppGallery Connect API to complete function development. For details about the API call method, please refer to the API reference.

Users must be authorized to call a specific API. If API calls fail due to insufficient permissions, you need to instruct the user to apply for the role with the required permission from their team.

#### Obtaining a Token

#### Function

This API is used to obtain a token for calling the AppGallery Connect API in API client mode after your client is authenticated by AppGallery Connect.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/oauth2/v1/token |
| Data Format | Request: Content-Type: application/json Response: Content-Type: application/json |

#### Request Parameters

The request parameters are passed in JSON format and described as follows.

| Parameter | Mandatory | Data Type | Description |
| --- | --- | --- | --- |
| grant_type | Yes | String(256) | This parameter has a fixed value of **client_credentials**. |
| client_id | Yes | String(256) | Client ID, which is generated when [the API client is created](#section103mcpsimp). |
| client_secret | Yes | String(2048) | Client key, which is generated when [the API client is created](#section103mcpsimp). |

#### Request Example

```
POST /api/oauth2/v1/token
Host: connect-api.cloud.huawei.com
Content-Type: application/json
{
   "grant_type":"client_credentials",
   "client_id":"26********20",
   "client_secret":"************************"
}
```

#### Response Parameters

The return value is a character string in JSON format. The following table describes the response parameters.

| Parameter | Mandatory | Data Type | Description |
| --- | --- | --- | --- |
| access_token | No | String | Access token, which is used to call the AppGallery Connect API. NOTE: This parameter is returned only when an access token is successfully obtained. |
| expires_in | No | Long | Validity period of the access token. The unit is second. You need to call this API again to obtain a new access token when the current one expires. The validity period is 48 hours. If the API is called to obtain the value of **access_token** twice within 48 hours, both access tokens are valid. NOTE: This parameter is returned only when an access token is successfully obtained. |
| ret | No | String(100) | JSON character string containing the result code and description upon failure to obtain a token. Format: {"code":*retcode*, "msg": "*description*"} In the preceding information, *retcode* indicates the result code and *description* indicates the result code description. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
{
    "access_token": "eyJhbGciOiJIUzU****************",    
    "expires_in": 172800
}
```

#### Obtaining a Project-Level Token

#### Function

This API is used to obtain a token for calling the AppGallery Connect API in API client mode after your client is authenticated by AppGallery Connect.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://*{domain}*/api/oauth2/v1/token Domain name for the China site: connect-api.cloud.huawei.comDomain name for the Germany site: connect-api-dre.cloud.huawei.comDomain name for the Singapore site: connect-api-dra.cloud.huawei.comDomain name for the Russia site: connect-api-drru.cloud.huawei.com CAUTION: Ensure that the domain name used for calling this API is the same as the data processing location set for the project. For example, if a project's data processing location is China, the domain name in the API call must be **connect-api.cloud.huawei.com**. |
| Data Format | Request: Content-Type: application/json Response: Content-Type: application/json |

#### Request Parameters

The request parameters are passed in JSON format and described as follows.

| Parameter | Mandatory | Data Type | Description |
| --- | --- | --- | --- |
| grant_type | Yes | String(256) | This parameter has a fixed value of **client_credentials**. |
| client_id | Yes | String(256) | Client ID, that is, **client_id** in the **agc-apiclient-*.json** file. This client ID is obtained when [a project-level credential is downloaded](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-get-started-server-0000001058092593#section1778162811430). |
| client_secret | Yes | String(2048) | Client secret, that is, **client_secret** in the **agc-apiclient-*.json** file. This client secret is obtained when [a project-level credential is downloaded](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-get-started-server-0000001058092593#section1778162811430). |

#### Request Example

```
POST /api/oauth2/v1/token
Host: connect-api.cloud.huawei.com
Content-Type: application/json
{
   "grant_type":"client_credentials",
   "client_id":"26********20",
   "client_secret":"************************"
}
```

#### Response Parameters

The return value is a character string in JSON format. The following table describes the response parameters.

| Parameter | Mandatory | Data Type | Description |
| --- | --- | --- | --- |
| access_token | No | String | Access token, which is used to call the AppGallery Connect API. NOTE: This parameter is returned only when an access token is successfully obtained. |
| expires_in | No | Long | Validity period of the access token. The unit is second. You need to call this API again to obtain a new access token when the current one expires. The validity period is 48 hours. If the API is called to obtain the value of **access_token** twice within 48 hours, both access tokens are valid. NOTE: This parameter is returned only when an access token is successfully obtained. |
| ret | No | String(100) | JSON character string containing the result code and description upon failure to obtain a token. Format: {"code":*retcode*, "msg": "*description*"} In the preceding information, *retcode* indicates the result code and *description* indicates the result code description. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
{
    "access_token": "eyJhbGciOiJIUzU****************",    
    "expires_in": 172800
}
```
