---
title: "Querying the Device List"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-query-device-0000002236201306
fileName: agc-help-provision-api-query-device-0000002236201306
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference"
updated: "2026-04-03 06:34:15"
---
# Querying the Device List

#### Function

This API is used to query information about devices.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS GET |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/device/list |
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

#### Query

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| deviceName | No | String(256) | Device name. Fuzzy search is supported. |
| fromRecCount | No | Integer(32) | Start page number. Minimum value: **1** Default value: **1** |
| maxReqCount | No | Integer(32) | Number of records returned on each page. Value range: 1 to 100 Default value: **20** |
| order | No | Integer(32) | Result sorting mode. The options are as follows: **1**: by creation time in descending order**2**: by device name in ascending order |

#### Request Example

```
GET /api/publish/v2/device/list?deviceName=testDevice HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-connectret-0000002271000693) | Result code and description. |
| totalCount | Yes | Integer(32) | Total number of records. |
| deviceList | No | List<[DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-deviceinfo-0000002271000697)> | Device details. |

#### Response Example

```
{
    "ret": {
        "code": 0,
        "msg": "success"
    },
    "deviceList": [
        {
            "id": "14***************80",
            "deviceName": "testDevice"
            "udid": "111111111222****************************************333333444444",
            "deviceType": 1,
            "createTime": "2024-06-14 11:55:28.676",
        }
    ],
    "totalCount": 1
}
```

#### Call Example

Java sample code:

```
public static JSONObject getDeviceList(String domain, String clientId, String token, String deviceName) {
     HttpGet get = new HttpGet(domain + "/publish/v2/device/list?deviceName=" + deviceName);

     get.setHeader("Authorization", "Bearer " + token);
     get.setHeader("client_id", clientId);
     try {
         CloseableHttpClient httpClient = HttpClients.createDefault();
         CloseableHttpResponse httpResponse = httpClient.execute(get);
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
