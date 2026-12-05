---
title: "Requesting a Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-apply-provision-0000002271000689
fileName: agc-help-provision-api-apply-provision-0000002271000689
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference"
updated: "2026-04-03 06:34:15"
---
# Requesting a Profile

#### Function

This API is used to request a release profile for a specific device, an in-house releasee profile, a debug profile, or a release profile.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v3/provision |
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
| provisionName | Yes | String(256) | Profile name. |
| provisionType | Yes | Integer(32) | Profile type. The options are as follows: **1**: debug**2**: release**3**: in-house release**6**: app release on a specific device |
| certId | Yes | String(32) | Certificate ID. |
| appId | Yes | String(20) | App ID. |
| deviceIdList | No | List<String(32)> | List of debugging or testing device IDs. You can obtain the IDs by calling the API for [querying the device list](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-query-device-0000002236201306). The array can contain no more than 4000 elements. |
| aclPermissionList | No | List<String(256)> | List of restricted ACL permissions. The array can contain no more than 1000 elements. NOTE: This parameter is available only to apps for which **restricted ACL permissions** have been approved. |

#### Request Example

```
POST /api/publish/v3/provision HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
  "provisionName": "testProvision",
  "provisionType": 1,
  "certId": "34******28",
  "appId": "69****117",
  "deviceIdList": [
    "14****208"
  ],
  "aclPermissionList": [
    ""
  ]
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-connectret-0000002271000693) | Result code and description. |
| provisionInfo | No | [ProvisionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-provisioninfo-0000002236041514) | Profile information. |

#### Response Example

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "provisionInfo": {
    "id": "14***************04",
    "provisionName": "testProvision",
    "provisionType": 1,
    "certName": "0614-debug",
    "deviceList": [
      {
        "id": "14***************80",
        "deviceName": "de******me",
        "udid": "111111111222****************************************333333444444",
        "deviceType": 1,
        "createTime": "2024-06-14 11:55:28.676"
      }
    ],
    "aclPermissionList": [
      ""
    ],
    "aclPermissionAuditState": 0,
    "provisionDownloadUrl": "https://****/CN/2024061412/1718367940748-6ef9436f-6cd0-4b65-a1df-62174c795b40.p7b?X-Amz-Algorithm=****",
    "updateTime": 1718363106749,
    "expireTime": 1844598288000,
    "appId": "69****117"
  }
}
```

#### Call Example

Java sample code:

```
public static JSONObject createProvision(String domain, String clientId, String token, String provisionName,
     Integer provisionType, String certId, String appId, List<String> deviceIdList) {
     HttpPost post = new HttpPost(domain + "/publish/v3/provision");
     post.setHeader("Authorization", "Bearer " + token);
     post.setHeader("client_id", clientId);

     JSONObject keyString = new JSONObject();
     keyString.put("provisionName", provisionName);
     keyString.put("provisionType", provisionType);
     keyString.put("certId", certId);
     keyString.put("appId", appId);
     keyString.put("deviceIdList", deviceIdList);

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
