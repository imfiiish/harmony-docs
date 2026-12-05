---
title: "Account Disassociation Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-unbindplayer-notification
fileName: gameservice-unbindplayer-notification
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > REST APIs"
updated: "2026-12-02 11:55:04"
---
# Account Disassociation Notification

#### Function

This API is used by the Huawei game server to send a key event notification to your server to remind you of account disassociation.

#### Scenario

After you [configure a callback address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-address) in AppGallery Connect, the Huawei game server will notify you of account disassociation after a player deregisters a HUAWEI ID. If your server returns a non-success response, the Huawei game server will periodically send a notification of this key event. It is recommended that your server returns a success response immediately after receiving the notification to avoid notification accumulation.

To ensure the reliability of the resending mechanism, the number of notifications resent is likely to be more than what have been mentioned.

#### Constraints

- You are advised not to enable IP address restriction on your server. Otherwise, a change in Huawei game server's egress IP address may cause a service interruption.
- You need to configure the callback address in AppGallery Connect in advance. The address must support HTTPS and be secured with a valid commercial certificate.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Huawei game server -> Your server
- **Performance specification**: TPS > 50
- **Maximum response time**: < 1s
- **API URL**: callback address configured in AppGallery Connect.
- **Data format**:
  - Request: Content-Type: application/json
  - Response: Content-Type: application/json

#### Request Parameters

**Body parameters**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| appIds | No | List<String> | List of app IDs to be disassociated from games. - If the association is at the developer level, the value is the app that initiates the association. - If the association is at the game level, the value is the associated app. |
| teamPlayerId | Yes | String | **teamPlayerId** from Huawei. The value can contain a maximum of 256 characters. |
| sign | Yes | String | When sending a request, Huawei server signs all body parameters except **sign** using the SHA256WithRSA/PSS algorithm and returns the signed character string in the **sign** parameter. You need to obtain the public key for signature verification and use the public key to perform signature verification on the signature string based on the encryption algorithm. For details about the signature verification method, please refer to [Signature Verification Mechanism](#signature-verification-mechanism). **Note**: This parameter is sent after UTF-8 URL encoding. If the **getParameter()** method of the Java request is used, URL encoding is not necessary. |

#### Request Example

```
POST {API URL} HTTP/1.1
Host: xxx
Content-Type: application/json
{
    "appIds": ["109***688", "691***237"],
    "teamPlayerId": "E5B*****************E9B",
    "sign": "J0Eslg0p***tKR37AB"
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| result | Yes | int | Code returned by the server. **0**: Success. **1**: Signature verification failure. This is usually caused by inconsistent signatures. **2**: Timeout. The server processing timed out. **3**: Service information error. The input service parameters do not comply with the specifications. **94**: System error. An internal error occurred on the server. **95**: I/O error. The network or disk I/O is abnormal. **96**: Incorrect URL. The callback URL is incorrectly configured. **97**: Incorrect response. The response format is incorrect. **98**: Incorrect parameter. A request parameter is missing or the format is incorrect. **99**: Other errors. An unclassified exception occurs. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=UTF-8
{
    "result": 0
}
```

#### Signature Verification Mechanism

1. Obtain the signature string in the request, that is, the **sign** parameter.
2. Sort the parameters except **sign** in the request body in ascending order according to the ASCII codes of the initial letters of their names. If the initial letters of two parameters are the same, their second letters will be used for sorting, and so on.
3. After the sorting is complete, perform URL encoding on all numeric values involved in signing and use ampersands (&) to concatenate the parameters to a string, for example, a=xxxxxx&b=xxxxxxx&c=xxxxxx. Signature verification is required for the string.
4. Use the game public key to perform signature verification on the string which requires signature verification based on the RSA algorithm (SHA256WithRSA/PSS) and verify the consistency between the signed string and the signature string in the **sign** parameter.
  For details about how to obtain the public key of a game, please refer to [Obtaining the Game Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-key).
  The Java sample code is as follows:
  ```
  // Packages of basic types such as List and Map are provided by the JDK. You can customize other types of packages and import them.
  // Assemble body parameters. The parameter values here are only examples.
  List<String> appIds =  Arrays.asList("109***688","691***237");
  Map<String, String> paramsMap = new HashMap<>();
  paramsMap.put("appIds", StringUtils.join(appIds, ","));
  paramsMap.put("teamPlayerId", "E5B***E9B");
  
  // Sort the parameters in alphabetical order.
  Map<String, String> tempMap = new TreeMap<>(paramsMap);
  // Concatenate parameters.
  StringBuffer base = new StringBuffer();
  for (Map.Entry<String, String> entry : tempMap.entrySet()) {
   String key = entry.getKey();
   String value = entry.getValue();
   base.append(key).append('=').append(null == value ? "" : URLEncoder.encode(value, "UTF-8")).append('&');
  }
  String signStr = "";
  if (base.length() > 0) {
   signStr = base.deleteCharAt(base.length() - 1).toString();
  }
  
  // Obtain the public key for signature verification. The implementation method is determined by yourself. The following is only an example.
  String publicKey = "xxx";
  String sign = "sign";
  
  // Signature verification.
  byte[] keyBytes = Base64.decodeBase64(publicKey);
  X509EncodedKeySpec pkcs8KeySpec = new X509EncodedKeySpec(keyBytes);
  KeyFactory keyFactory = KeyFactory.getInstance("RSA");
  PublicKey publicK = keyFactory.generatePublic(pkcs8KeySpec);
  Signature signature = Signature.getInstance("SHA256WithRSA/PSS", new BouncyCastleProvider());
  signature.initVerify(publicK);
  signature.update(signStr.getBytes("UTF-8"));
  signature.verify(Base64.decodeBase64(sign));
  ```
