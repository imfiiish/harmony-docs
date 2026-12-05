---
title: "Real-Name Information Verification/Authorization Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-verification
fileName: payment-real-name-verification
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > User Identity Verification Service"
updated: "2026-12-02 11:48:34"
---
# Real-Name Information Verification/Authorization Scenario

#### Use Cases

Since version 5.1.1(19), the real-name information verification/authorization scenario is supported.

For example, during app/atomic service sign-in, registration, or account authentication, you can integrate the real-name information verification/authorization capability when you need to verify or obtain users' real-name information.

Supported merchant model: N/A

The following figure shows the real-name information verification/authorization screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/ouXuxQcuTvG-gBMV5FGR5A/en-us_image_0000002800110566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE207C9B90FDEC1969186D9FA2BE364369F5D7334818609CEB64FE69D3D25773)

#### Integration Process

The following table describes the process of integrating the real-name information verification/authorization capability of Huawei Pay.

| Step | Description |
| --- | --- |
| Prepare for the development | Complete the development preparations before proceeding with the integration. - [On-device app configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info) - [Preparation for integration of the user information verification and authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-preparations) |
| Integrate real-name information verification/authorization | Complete the integration according to the [development procedure](#development-procedure) for real-name information verification/authorization. |

#### Service Process

By integrating the real-name information verification/authorization capability of Payment Kit, you can easily verify a user's real-name information or obtain the user's real-name information after authorization. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/fNE0ygUlTwea7nLD-VO8EA/en-us_image_0000002828550461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=01D939CF64AA90109654F447F9D7BA6422448BE1BAAFB5E53FC4FF7D8BDE99CB)

#### Real-Name Information Verification

1. Your client collects the user's real-name information and sends a request to your server to initiate real-name information pre-verification.
2. Your server calls the [API for real-name information pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-preverify) of the Payment Kit server to obtain the pre-verification ID (**preVerifyId**).
3. The Payment Kit server returns the pre-verification ID to your server.
4. Your server returns the pre-verification information to your client.
5. Your client uses the pre-verification ID to call the [startRealNameVerification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startrealnameverification) API to launch the real-name information verification screen.
6. The Payment Kit client displays the verification information.
7. The user agrees to authorize real-name information verification. The Payment Kit client requests the Payment Kit server to process the verification.
8. The Payment Kit server completes the verification and returns the verification result to the Payment Kit client for display to the user.
9. The Payment Kit client synchronously returns the real-name information verification ID to your client.
10. Your client uses the real-name information verification ID to request your server to query the real-name information verification result.
11. Your server calls the [API for querying the real-name information verification result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-result) of the Payment Kit server to query the verification result.
12. The Payment Kit server returns the real-name information verification result to your server.
13. Your server returns the real-name information verification result to your client, and your client performs the next-step service processing based on the verification result.

#### Real-Name Information Authorization

1. If your client needs to obtain the user's real-name information, it can call the [startRealNameAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startrealnameauth) API to launch the real-name information authorization screen.
2. The Payment Kit client displays the real-name information authorization screen to the user.
3. The user agrees to authorize real-name information obtaining. The Payment Kit client requests the Payment Kit server to process the authorization.
4. The Payment Kit server completes the verification and returns the authorization verification result to the Payment Kit client for display to the user.
5. The Payment Kit client synchronously returns the real-name information authorization ID to your client.
6. Your client uses the real-name information authorization ID to request your server to query the real-name information.
7. Your server calls the [API for querying the real-name information authorization result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-auth-result) of the Payment Kit server to query the real-name information authorization result and user information.
8. The Payment Kit server uses the [public key certificate uploaded by the developer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-preparations#uploading-the-developer-public-key-and-downloading-the-huawei-public-key) to encrypt the privacy information and returns the encrypted information to your server.
9. Your server uses the paired private key certificate to decrypt the information and obtain the user's real-name information.
10. Your server returns the user's real-name information to your client, and your client performs the next-step service processing based on the service requirements.

#### API Description

The following table describes the APIs for launching the real-name information verification and authorization screens. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startrealnameverification).

| API Name | Description |
| --- | --- |
| startRealNameVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; | Launches the real-name information verification screen. |
| startRealNameAuth(context: common.UIAbilityContext \| common.UIExtensionContext): Promise<string>; | Launches the real-name information authorization screen. |

#### Development Procedure

#### Real-Name Information Verification

1. **Initiate real-name information pre-verification (server development).**
  To ensure the security and reliability of API requests, you need to obtain an app-level credential, construct [PayDevAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paydevauth) as the request header of the open API, and then initiate the request. The sample code for [PayDevAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paydevauth) is as follows:
  ```
  @Data
  public class PayDevAuth {
      // App ID
      private String clientId;
      // App-level token
      private String accessToken;
      private String traceId;
      private Long time;
      // Your encryption public key ID, which is used for encrypting sensitive fields in Huawei's API responses.
      private String developerEncKeyId;
      // Huawei encryption public key ID, which is used for encrypting sensitive fields in your API requests.
      private String petalpayEncKeyId;
      // Your signature verification public key ID, which is used by Huawei for signature verification on the request packets signed by you.
      private String developerSignKeyId;
      // Huawei signature verification public key ID, which is used by you for signature verification on the response packets signed by Huawei.
      private String petalpaySignKeyId;
      private String headerSign;
      private String bodySign;
  }
  ```
  The sample code for constructing a request header is as follows:
  ```
  // Obtain an access token.
  private String getaccessToken(String clientId, String clientSecret) {
      HashMap<String, String> params = new HashMap<>();
      params.put("grant_type", "client_credentials");
      params.put("client_id", clientId);
      params.put("client_secret", clientSecret);
      Map<String, String> headers = new HashMap<>();
      headers.put("Content-Type", "application/x-www-form-urlencoded");
      // restfulClient is an HTTP request client object. You need to implement the processing logic of related objects and methods by yourself.
      ResponseEntity<Map> atRspResponseEntity = restfulClient.postForEntity(
          "https://oauth-login.cloud.huawei.com/oauth2/v3/token", params, null, headers, Map.class);
       return (String) atRspResponseEntity.getBody().get("access_token");
  }
  
  // Construct the PayDevAuth request header.
  private String buildPayMercAuth(HashMap<String, String> body) {
      // Sort and concatenate the body.
      String bodyStr = SignStringUtil.signString(body);
      // Construct the PayDevAuth request header.
      PayDevAuth payDevAuth = new PayDevAuth();
      payDevAuth.setTraceId("tid" + System.currentTimeMillis());
      payDevAuth.setTime(System.currentTimeMillis());
      // Obtain an access token.
      payDevAuth.setAccessToken(getAccessToken("clientId", "clientSecret"));
      // Obtain the signature priKey.
      String priKey = "";
      // Request body signature
      String bodySign = Sm2Utils.sign(Objects.requireNonNull(priKey, "The signing private key can't null"), bodyStr);
      payDevAuth.setBodySign(bodySign);
      // Request header signature
      String headerStr = ToStringUtil.signString(payDevAuth);
      String headerSign = Sm2Utils.sign(priKey, headerStr);
      payDevAuth.setHeaderSign(headerSign);
      return JsonUtils.obj2Json(payDevAuth);
  }
  ```
  Call the [real-name information pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-preverify) API to obtain the pre-verification ID and return the ID to the client to launch the real-name information verification screen. The sample code is as follows:
  In the face-based identity verification scenario, the **credentialIdNo** and **realName** input parameters must be encrypted using [SM2 encryption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-preparations#sample-code-for-sm2-encryption).
  ```
  public String getPreVerifyId(String clientId, String clientSecret, String credentialIdNo, String realName, String openId)
      throws NoSuchAlgorithmException {
      HashMap<String, String> body = new HashMap<>();
      body.put("credentialType", "01");
      // Face-based identity verification scenario
      body.put("credentialIdNo", getHashStr(credentialIdNo));
      body.put("realName", getHashStr(realName));
      body.put("openId", openId);
      HashMap<String, String> header = new HashMap<>();
      header.put("Content-Type", "application/json;charset=UTF-8");
      header.put("payDevAuth", buildPayMercAuth(body));
      // restfulClient is an HTTP request client object. You need to implement the postForEntity request method by yourself.
      ResponseEntity<Map> responseEntity = restfulClient.postForEntity(
          "https://petalpay-developer.cloud.huawei.com.cn/api/v1/realname/verification/preverify", null, body, header, Map.class);
      return (String) responseEntity.getBody().get("preVerifyId");
  }
  
  public String getHashStr(String input) throws NoSuchAlgorithmException {
      byte[] encodedhash = MessageDigest.getInstance("SHA-512")
          .digest(input.getBytes(java.nio.charset.StandardCharsets.UTF_8));
      StringBuilder hexString = new StringBuilder();
      for (byte b : encodedhash) {
          String hex = Integer.toHexString(0xff & b);
          if (hex.length() == 1) {
              hexString.append('0');
          }
          hexString.append(hex);
      }
      return hexString.toString();
  }
  ```
2. **Initiate real-name information verification (on-device development).**
  Your client uses the pre-verification ID returned by the backend service as a parameter to call the [startRealNameVerification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startrealnameverification) API to launch the real-name information verification screen. If the API returns a result using the **.then()** method, the API request is successful. If the API returns a result using the **.catch()** method, the API request fails. If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment). The sample code is as follows:
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { realNameService } from '@kit.PaymentKit';
  import { common } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct Index {
    context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    requestStartVerifyRealNameInfoPromise() {
      // Use the actual pre-verification ID (preVerifyId) of the developer.
      let preVerifyId = '';
      realNameService.startRealNameVerification(this.context, preVerifyId)
        .then((verifyResultId: string) => {
          // Real-name information verification is successful.
          console.info(`succeeded in verifying, verifyResultId: ${verifyResultId}`);
        })
        .catch((error: BusinessError) => {
          // Real-name information verification failed.
          console.error(`failed to verify, error.code: ${error.code}, error.message: ${error.message}`);
        });
    }
  
    build() {
      Column() {
        Button('requestStartVerifyRealNameInfoPromise')
          .type(ButtonType.Capsule)
          .width('50%')
          .margin(20)
          .onClick(() => {
            this.requestStartVerifyRealNameInfoPromise();
          })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
3. **Query the real-name information verification result (server development).**
  Call the [API for querying the real-name information verification result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-result) to obtain the real-name information verification result and return the result to the client.

#### Real-Name Information Authorization

1. **Initiate real-name information authorization (on-device development).**
  Your client calls the [startRealNameAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startrealnameauth) API to launch the real-name information authorization screen. If the API returns a result using the **.then()** method, the API request is successful. If the API returns a result using the **.catch()** method, the API request fails. If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment). The sample code is as follows:
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { realNameService } from '@kit.PaymentKit';
  import { common } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct Index {
    context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    requestStartRealNameAuthPromise() {
      realNameService.startRealNameAuth(this.context)
        .then((realNameAuthId: string) => {
          // Authorization is successful.
          console.info(`succeeded in authorizing, realNameAuthId: ${realNameAuthId}`);
        })
        .catch((error: BusinessError) => {
          // The authorization fails.
          console.error(`failed to authorise, error.code: ${error.code}, error.message: ${error.message}`);
        });
    }
  
    build() {
      Column() {
        Button('requestStartRealNameAuthPromise')
          .type(ButtonType.Capsule)
          .width('50%')
          .margin(20)
          .onClick(() => {
            this.requestStartRealNameAuthPromise();
          })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
2. **Query the real-name information authorization result (server development).**
  Call the [API for querying the real-name information authorization result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-result) to obtain the real-name information, use the SM2 private key certificate paired with **publicKeyId** to decrypt the real-name information, and return the decrypted information to the client based on service requirements.
