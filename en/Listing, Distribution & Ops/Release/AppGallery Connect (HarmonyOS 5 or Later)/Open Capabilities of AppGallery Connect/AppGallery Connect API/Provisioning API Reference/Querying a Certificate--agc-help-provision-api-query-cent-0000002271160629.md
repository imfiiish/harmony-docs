---
title: "Querying a Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-query-cent-0000002271160629
fileName: agc-help-provision-api-query-cent-0000002271160629
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference"
updated: "2026-04-03 06:34:14"
---
# Querying a Certificate

#### Function

This API is used to query created certificates.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v3/cert/list |
| Data Format | Request: Content-Type: application/json Response: Content-Type: application/json |

#### Request Parameters

#### Header

This API supports the Service Account, API client, and OAuth client modes. For details about their differences, please refer to [Obtaining Authorization from the Server](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661).

**Service Account mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Authorization | Yes | String | Authorization information in **Authorization: Bearer *${JWT}** format. Here *JWT* is the authentication token obtained when you [obtain authorization using the Service Account mode](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212). |

**API client mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| client_id | Yes | String | Client ID. For details about how to obtain the value, please refer to [Creating an API Client](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp). |
| Authorization | Yes | String | Authorization information in **Authorization: Bearer ${****access_token****}** format. In the format, *access_token* is obtained in [Obtaining a Token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712). |

**OAuth client mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| teamId | Yes | String(64) | ID of the team that you belong to. |
| oauth2Token | Yes | String | Authorization information. Pass the access token obtained via the API for [obtaining an access token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section949717114392). |

#### Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| certType | No | Integer(32) | Certificate type. The options are as follows: **1**: debug**2**: release**3**: in-house release**4**: binary certificate (used for signing binary programs) |
| certIds | No | List<String(32)> | Certificate ID list. Array length: 1–100 |

#### Request Example

```
POST /api/publish/v3/cert/list HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
  "certType": 1,
  "certIds": [
    "1443604834804035072"
  ]
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-connectret-0000002271000693) | Result code and description. |
| certInfo | No | List<[CertInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-certinfo-0000002236041510)> | Certificate information. |

#### Response Example

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "certList": [
    {
      "id": "14***************72",
      "certName": "test",
      "certType": 1,
      "createTime": 1844593505000,
      "expireTime": 1718363106749,
      "certDownloadUrl": "https://****de0d.cer?X-Amz-Algorithm=****"
    }
  ]
}
```

#### Call Example

Java sample code:

```
public static JSONObject getCertList(String domain, String clientId, String token, Integer certType,
     List<String> certIds) {
     HttpPost post = new HttpPost(domain + "/publish/v3/cert/list");
     post.setHeader("Authorization", "Bearer " + token);
     post.setHeader("client_id", clientId);

     JSONObject keyString = new JSONObject();
     keyString.put("certType", certType);
     keyString.put("certIds", certIds);

     StringEntity entity = new StringEntity(keyString.toString(), StandardCharsets.UTF_8);
     entity.setContentEncoding("UTF-8");
     entity.setContentType("application/json");
     post.setEntity(entity);

     try {
         CloseableHttpClient httpClient = HttpClients.createDefault();
         CloseableHttpResponse httpResponse = httpClient.execute(post);
         int statusCode = httpResponse.getStatusLine().getStatusCode();
         if (statusCode == HttpStatus.SC_OK) {
             BufferedReader br = new BufferedReader(
                 new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8));
             String result = br.readLine();
             return JSON.parseObject(result);
         }
     } catch (Exception ignored) {
     }
     return null;
 }
```
