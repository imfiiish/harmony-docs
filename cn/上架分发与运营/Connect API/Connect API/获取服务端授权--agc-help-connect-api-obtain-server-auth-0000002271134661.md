---
title: "获取服务端授权"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661
fileName: agc-help-connect-api-obtain-server-auth-0000002271134661
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-12-01 03:24:02"
---
# 获取服务端授权

要发起一个基本的Connect API调用，您需要先获得服务端的授权。目前您可以通过以下方式获得授权：

- [（推荐）Service Account方式](#section104621343151212)
  使用Service Account方式，您可以实现服务器与服务器之间接口的鉴权，相比API客户端方式更安全。
  Service Account即将替代API客户端，新创建凭证请您选择Service Account，并请尽快将您使用的API客户端切换到Service Account。
- [API客户端方式](#section1679462873111)
  使用API客户端，您可以以应用的身份进行API操作，API访问权限由API客户端的角色来确定。

#### （推荐）Service Account方式

基本流程如下：

1. 创建服务账号凭证
2. 获取鉴权令牌
3. 访问API

#### 创建服务账号凭证

服务账号凭证是用于管理使用Service Account鉴权方式访问Connect API的身份凭证，您可以给不同角色创建不同的服务账号凭证，使不同角色可以访问对应权限的Connect API。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 凭证”，选择“开发者级凭证”页签，在“服务账号凭证”栏点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/PGzndvJaTGinlP91pYIh-Q/zh-cn_image_0000002820822643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EF586022E794D37A6C766CA55183F371D170230389275C32750652735B22ABC)
3. 在“创建服务账号凭证”页面，配置相关信息后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/7WWAmstYRCiWEj5LdEtIug/zh-cn_image_0000002792062690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C1D30753BBDC44D46E6C68C70963B77B7FD8F400D65FD9034656FAE10F50963)
  | 参数 | 说明 |
  | --- | --- |
  | 凭证名称 | 输入自定义的服务账号名称。 |
  | 凭证级别 | 默认为“开发者级凭证”，不可更改。 |
  | 角色 | 选择的角色决定了该服务账号密钥具有的权限，具体角色对应的权限请参考[角色与权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-rolepermission-admin-0000002732287028)。 |
  | 描述 | 填写服务账号描述。 |
  | 公钥 | 点击下方“生成公私钥”，平台会为您生成公私钥。公钥信息会填充至“公钥”文本框，私钥将包含在凭证文件中。 注意： 如果不点击“生成公私钥”，后续下载的凭证文件中将不包含私钥信息。 |
4. 点击“确认”，服务账号创建成功。平台将自动下载对应的“******private.json”格式的凭证文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/6TXIm9E8QNGoJCKGpEoCjQ/zh-cn_image_0000002791902720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C292784B3002650C10AF91CFD910F56B24FE9FF7F94051AB9B2E91C90BBA37C)
  凭证文件信息如下，请妥善保存。
  ```
  {
      "key_id": "79******b9",
      "private_key": "-----BEGIN PRIVATE KEY-----\n******\n-----END PRIVATE KEY-----\n",
      "sub_account": "10*****19",
      "auth_uri": "https://******",
      "token_uri": "https://oauth-login.cloud.huawei.com/oauth2/v3/token",
      "auth_provider_cert_uri": "https://******",
      "client_cert_uri": "https://******"
  }
  ```
5. （可选）每个服务账号凭证最多可以添加10对公私钥，可点击服务账号凭证所在行的“添加”增加新的公私钥。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/Vx4g6GikTPyCXVy6Aa5DtA/zh-cn_image_0000002820862649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCCE84FBFE516C6BD2407F1CFCC63AE5EB2C6CA559093318B5CCA13D6F9D2226)

#### 获取鉴权令牌

创建服务账号凭证后，您可以使用凭证文件中返回的key_id和private_key来获取鉴权令牌。

鉴权令牌为JWT（JSON Web Token）格式字符串，JWT数据格式包括Header（头部）、Payload（负载）和Signature（签名），示例：eyJraWQiOiIx******.eyJhdWQiOiJodHR******.QRodgXa2xeXSt4Gp******

1. 生成JWT Header数据。
  根据文件中的key_id字段拼接JSON体，对JSON体进行BASE64编码，生成Header数据，示例：eyJraWQiOiIx******。
  ```
  {
    "kid": "79******b9",
    "typ": "JWT",
    "alg": "PS256"
  }
  ```
  | 参数 | 说明 |
  | --- | --- |
  | kid | 填写JSON凭证文件中的key_id字段的值。 |
  | typ | 数据类型，固定为：JWT。 |
  | alg | 算法类型，固定为：PS256。 |
2. 生成JWT Payload数据。
  根据文件中的sub_account字段拼接JSON体，对JSON体进行BASE64编码，生成Payload数据，示例：eyJhdWQiOiJodHR******。
  ```
  {
    "aud": "https://oauth-login.cloud.huawei.com/oauth2/v3/token",
    "iss": "10*****19",
    "exp": 1581410664,
    "iat": 1581407064
  }
  ```
  | 参数 | 说明 |
  | --- | --- |
  | aud | 固定为：https://oauth-login.cloud.huawei.com/oauth2/v3/token。 |
  | iss | JSON凭证文件中sub_account字段的值，标识数据生成者。 |
  | exp | JWT到期时间，UTC时间戳，比iat晚3600秒。 |
  | iat | JWT签发时间，UTC时间戳，为自UTC时间1970年1月1日00:00:00的秒数（您的服务器时间需要校准为标准时间）。 |
3. 生成JWT Signature数据。
  将完成BASE64编码后的Header字符串与Payload字符串，通过“.”进行连接，并在业务应用中，通过密钥JSON文件中的private_key（华为不进行存储，请您妥善保管），使用SHA256withRSA/PSS算法对拼接的字符串签名，生成Signature数据，示例：QRodgXa2xeXSt4Gp******。

您可以在应用程序中参考如下代码来获取鉴权令牌，完整Demo请参见[服务端示例代码](https://developer.huawei.com/consumer/cn/doc/HMSCore-Examples/server-sample-code-0000001057110387)。

```
public class JWTGenerateDemo {
    // please replace it with the private_key in your json file
    // this is the plain text in this demo, please encrypt the private key in your code, only get the string between
    // '-----BEGIN PRIVATE KEY-----\n' and '\n-----END PRIVATE KEY-----\n'
    private static final String PRIVATE_KEY = "******";

    // please replace it with the sub_account in your json file
    private static final String ISS = "10*****19";

    // please replace it with the key_id in your json file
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

        // jwt header
        JSONObject header = new JSONObject();
        header.put("alg", ALG_PS256);
        header.put("kid", KID);
        header.put("typ", "JWT");

        // jwt payload
        JSONObject payload = new JSONObject();
        payload.put("aud", AUD);
        payload.put("iss", ISS);
        payload.put("exp", exp);
        payload.put("iat", iat);

        // jwt signature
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

#### 访问API

在调用API时，把已获取的鉴权令牌置于Authorization头部以完成鉴权。

```
GET /v1/demo/indexes HTTP/1.1
Authorization: Bearer eyJraWQiOiIx******.eyJhdWQiOiJodHR******.QRodgXa2xeXSt4Gp******
Host: connect-api.cloud.huawei.com
```

#### API客户端方式

基本流程如下：

1. 创建API客户端凭证（开发者级）
2. 获取访问API的Token
3. 访问API

为了帮助您更好地开发，我们提供了[示例代码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-demo-0000002238448026)。您可以参考Demo工程中的示例代码编写您的应用程序。

#### 创建API客户端凭证（开发者级）

API客户端凭证是用于管理使用API客户端鉴权方式访问Connect API的身份凭证，您可以给不同角色创建不同的API客户端凭证，使不同角色可以访问对应权限的API。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 凭证”，选择“开发者级凭证”页签，在“API客户端凭证”栏点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/6XUzIaShRcuGv_s6JYPPYw/zh-cn_image_0000002798842860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D61958AD590A64D376BF5B6AB36340615EE9E73564BF2E90989C8029C96E9239)
3. 在“创建API客户端凭证”页面，配置相关信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/dRYqIA_rSPayjWrKZOtLaQ/zh-cn_image_0000002827366711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=550F7686D06339754DABEFC22EC39D51299F6019772162E6A8B266B35D212DB2)
  | 参数 | 说明 |
  | --- | --- |
  | 凭证名称 | 输入自定义的API客户端名称。 |
  | 角色 | 选择的角色决定了该API客户端具有的权限，具体角色对应的权限请参考[角色与权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-rolepermission-admin-0000002732287028)。 |
4. API客户端凭证创建成功后，可获取“凭证ID”和“密钥”。后续需要使用凭证ID和密钥获取访问API的Token。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/SI-s-yOgRUmAOWS5wFHCyw/zh-cn_image_0000002791902724.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F8ED2F691F1D2D766C29BA3F8CB915538EFEC1A6FCD2027692077D07A37A63A)

#### 获取访问API的Token

创建完API客户端后需要到HarmonyOS 开发者中心进行鉴权，鉴权通过后将获得用于访问Connect API的Access Token。用户凭借该Access Token即可访问Connect API。您可以调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口来获取Access Token。

Java代码示例如下：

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

获取Access Token后，您在访问Connect API接口时可携带该Access Token进行身份验证。该Access Token的有效期由返回参数expires_in指定，如果Access Token失效，则需要重新调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口获取。

#### 访问API

获取鉴权通过后的Access Token后，您即可以调用对应的Connect API来完成相应的功能开发，具体如何调用请参考对应的API文档。

#### 获取Token

#### 功能介绍

在使用API客户端方式调用Connect API的接口前，需要通过华为开放平台进行鉴权，并获取认证通过后的Token。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/oauth2/v1/token |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

请求参数以JSON格式传入，包含参数如下。

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| grant_type | M | String(256) | 固定传入“client_credentials”。 |
| client_id | M | String(256) | 客户端ID，即[创建API客户端](#section103mcpsimp)中生成的“ID”。 |
| client_secret | M | String(2048) | 客户端密钥，即[创建API客户端](#section103mcpsimp)中生成的“密钥”。 |

#### 请求示例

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

#### 响应参数

返回值为JSON格式的字符串，包含参数如下。

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| access_token | O | String | 认证Token，用于Connect API接口调用。 说明： 此参数只在获取成功时返回。 |
| expires_in | O | Long | access_token的有效期。 单位：秒 您需要在过期时间到达时重新调用本接口获取新的access_token。有效期为48小时，如果在有效期内再次调用接口获取access_token时，新老access_token都是有效的。 说明： 此参数只在获取成功时返回。 |
| ret | O | String(100) | 获取Token失败时的错误信息，包含错误码及描述信息的JSON字符串。 格式：{"code":*retcode*, "msg": "*description*"} 其中：retcode为错误码，description为错误码描述信息。 |

#### 响应示例

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
{
    "access_token": "eyJhbGciOiJIUzU****************",    
    "expires_in": 172800
}
```

#### 获取Token（项目级）

#### 功能介绍

在使用API客户端方式调用Connect API的接口前，需要通过华为开放平台进行鉴权，并获取认证通过后的Token。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://*{domain}*/api/oauth2/v1/token 中国站点的domain：connect-api.cloud.huawei.com德国站点的domain：connect-api-dre.cloud.huawei.com新加坡站点的domain：connect-api-dra.cloud.huawei.com俄罗斯站点的domain：connect-api-drru.cloud.huawei.com 注意： 本接口使用的domain必须是项目设置的数据处理位置对应的domain，例如：项目设置数据处理位置为中国，那么本接口中的domain必须使用“connect-api.cloud.huawei.com”； |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

请求参数以JSON格式传入，包含参数如下。

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| grant_type | M | String(256) | 固定传入“client_credentials”。 |
| client_id | M | String(256) | 客户端ID，即[下载项目级凭证](https://developer.huawei.com/consumer/cn/doc/development/AppGallery-connect-Guides/agc-get-started-server-0000001058092593#section1778162811430)agc-apiclient-*.json文件中的client_id。 |
| client_secret | M | String(2048) | 客户端密钥，即[下载项目级凭证](https://developer.huawei.com/consumer/cn/doc/development/AppGallery-connect-Guides/agc-get-started-server-0000001058092593#section1778162811430)agc-apiclient-*.json文件中的client_secret。 |

#### 请求示例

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

#### 响应参数

返回值为JSON格式的字符串，包含参数如下。

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| access_token | O | String | 认证Token，用于Connect API接口调用。 说明： 此参数只在获取成功时返回。 |
| expires_in | O | Long | access_token的有效期。 单位：秒 您需要在过期时间到达时重新调用本接口获取新的access_token。有效期为48小时，如果在有效期内再次调用接口获取access_token时，新老access_token都是有效的。 说明： 此参数只在获取成功时返回。 |
| ret | O | String(100) | 获取Token失败时的错误信息，包含错误码及描述信息的JSON字符串。 格式：{"code":*retcode*, "msg": "*description*"} 其中：retcode为错误码，description为错误码描述信息。 |

#### 响应示例

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
{
    "access_token": "eyJhbGciOiJIUzU****************",    
    "expires_in": 172800
}
```
