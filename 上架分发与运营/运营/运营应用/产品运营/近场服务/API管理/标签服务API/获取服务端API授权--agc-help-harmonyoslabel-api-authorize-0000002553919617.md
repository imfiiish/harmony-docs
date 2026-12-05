---
title: "获取服务端API授权"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-authorize-0000002553919617
fileName: agc-help-harmonyoslabel-api-authorize-0000002553919617
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > API管理 > 标签服务API"
updated: "2026-10-30 08:10:16"
---
# 获取服务端API授权

在向服务端发起REST API请求前，您需要先获得服务端的授权。

获得授权的方式有如下两种：

- [（推荐）Service Account方式](#section104621343151212)
  使用Service Account方式，您可以实现服务器与服务器之间接口的鉴权，相比API客户端方式更安全。
  Service Account即将替代API客户端，新创建凭据请您选择Service Account，并请尽快将您使用的API客户端切换到Service Account。

- [API客户端方式](#section1539134785114)
  使用API客户端，您可以以应用的身份进行API操作，API访问权限由API客户端的角色来确定。此方式适合开发者自己的IT系统对接HarmonyOS 开发者中心时使用。

#### （推荐）Service Account方式

要发起一个基本的Service Account方式的API调用，您需要在HarmonyOS 开发者中心管理您的Service Account。

基本流程如下：

1. 创建服务账号凭证
2. 获取鉴权令牌
3. 访问API

#### 创建服务账号凭证

服务账号凭证是用于管理使用Service Account鉴权方式访问API的身份凭据，您可以给不同角色创建不同的服务账号凭证，使不同角色可以访问对应权限的API。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 凭证”，选择“项目级凭证”页签，在“服务账号凭证”栏点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/a4bzJCsNTZaASWG4pMs2tg/zh-cn_image_0000002735784398.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=0962639332826AF02D0130597CA98A79E5D2542AA2B992A47639803DFBD0DC62)
3. 在“创建服务账号凭证”页面，配置相关信息后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/WhSUvv4hSXa6CHBwGQJMRg/zh-cn_image_0000002735944264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=02BA5A55692E6376ADAC7445027BAD8D506803ABD6782BF95A8A8567B132E1F1)
  | 参数 | 说明 |
  | --- | --- |
  | 凭证名称 | 输入自定义的服务账号名称。 |
  | 凭证级别 | 默认为“项目级凭证”，不可更改。 |
  | 项目 | 选择你希望通过创建的项目级凭据访问的项目。 |
  | 角色 | 选择的角色决定了该服务账号密钥具有的权限，具体角色对应的权限请参考[角色与权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-rolepermission-admin-0000002732287028)。 |
  | 描述 | 填写服务账号描述。 |
  | 公钥 | 点击下方“生成公私钥”，平台会为您生成公私钥。公钥信息会填充至“公钥”文本框，私钥将包含在凭证文件中。 注意： 如果不点击“生成公私钥”，后续下载的凭证文件中将不包含私钥信息。 |
4. 服务账号创建成功，平台将自动下载对应的“******private.json”格式的凭证文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/jVuTD4-nR_m5ojKX93O84Q/zh-cn_image_0000002735784638.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D96E377C781478C5060559D673F734D5C583BC9F4887A939D3BEEB44C32E0E9)
  凭证文件信息如下，请妥善保存。
  ```
  {
      "project_id": "244********17868",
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/DFz0H7J3SkuOb4M2Af5Ykg/zh-cn_image_0000002735945978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=4603C8CE79E3FC3000A9C5D75047F5839454CE8779791ED879FF39AA58675F25)

#### 获取鉴权令牌

创建服务账号凭证后，您可以使用凭据文件中返回的key_id和private_key来获取鉴权令牌，从而访问API。

Service Account鉴权令牌为JWT（JSON Web Token）格式字符串，JWT数据格式包括Header（头部）、Payload（负载）和Signature（签名），示例：eyJraWQiOiIx******.eyJhdWQiOiJodHR******.QRodgXa2xeXSt4Gp******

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
  | kid | 填写JSON凭据文件中的key_id字段的值。 |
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
  | iss | JSON凭据文件中sub_account字段的值，标识数据生成者。 |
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

要发起一个基本的API客户端方式的API调用，您需要在HarmonyOS 开发者中心管理您的API客户端。

基本流程如下：

1. 创建API客户端凭证（项目级）
2. 获取访问API的Token
3. 访问API

#### 创建API客户端凭证（项目级）

API客户端凭证是用于管理使用API客户端鉴权方式访问API的身份凭据，您可以给不同角色创建不同的API客户端凭证，使不同角色可以访问对应权限的API。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 凭证”，选择“项目级凭证”页签，在“API客户端凭证”栏点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/9-5nDUq6Sx-uxoxPgziUcg/zh-cn_image_0000002765467031.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF9133FF966F499E61E01D3BED43C34351F0989F88A8663F89CDC09B63F1C90F)
3. 在“创建API客户端凭证”页面，配置相关信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/HnBXQ7wcSam7DfC0UBTKlQ/zh-cn_image_0000002735947612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=228907B5E8AEC13000E336996F5C265DB0E93F51EF8C5F9B604F939BADF8D602)
  | 参数 | 说明 |
  | --- | --- |
  | 凭证名称 | 输入自定义的API客户端名称。 |
  | 项目 | 选择服务所属的项目。 |
  | 角色 | 选择的角色决定了该API客户端具有的权限，具体角色对应的权限请参考[角色与权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-rolepermission-admin-0000002732287028)。 |
4. API客户端凭证创建成功后，可获取“凭证ID”和“密钥”。后续需要使用凭证ID和密钥获取访问API的Token。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/kQEBtPI4RTCF0_aPrmUsrQ/zh-cn_image_0000002765467255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121355Z&HW-CC-Expire=31536000000&HW-CC-Sign=29795AE062B2967E7B07DBC684FAAAE461A6B6DDAC053F34B61F23D9248E6BBE)

#### 获取访问API的Token

创建完API客户端后需要到华为HarmonyOS 开发者中心进行鉴权，鉴权通过后将获得Access Token，用户凭借该Access Token即可访问REST API。您可以调用[获取Token](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-obtain-token-project-0000001477336048)接口来获取Access Token。

#### 访问API

获取鉴权通过后的Access Token后，您即可以调用对应的服务API来完成相应的功能开发。
