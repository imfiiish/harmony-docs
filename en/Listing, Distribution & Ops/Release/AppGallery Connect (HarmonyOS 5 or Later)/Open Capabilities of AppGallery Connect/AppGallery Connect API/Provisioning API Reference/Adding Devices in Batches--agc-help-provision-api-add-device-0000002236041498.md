---
title: "Adding Devices in Batches"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-add-device-0000002236041498
fileName: agc-help-provision-api-add-device-0000002236041498
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference"
updated: "2026-04-03 06:34:15"
---
# Adding Devices in Batches

#### Function

This API is used to add debugging or testing devices in batches.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/device |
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
| deviceList | Yes | List<[AddDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-adddeviceinfo-0000002236201314)> | List of debugging or testing devices to be added. The array can contain no more than 1000 elements. NOTE: You can add a device that has been deleted in the past year by entering the new device name and original UDID. |

#### Request Example

```
POST /api/publish/v2/device HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
  "deviceList": [
    {
      "deviceName": "testDevice",
      "udid": "111111111222****************************************333333444444",
      "deviceType": 1
    }
  ]
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-connectret-0000002271000693) | Result code and description. |
| successedCount | Yes | Integer(32) | Number of devices successfully added. |
| failedCount | Yes | Integer(32) | Number of devices that failed to be added. |
| failedAddDeviceDetail | No | List<[AddDeviceResult](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-adddeviceresult-0000002271160641)> | Details about devices that failed to be added. |

#### Response Example

```
{
    "ret": {
        "code": 0,
        "msg": "success"
    },
    "successedCount": 1,
    "failedCount": 0,
    "failedAddDeviceDetail": [
    ]
}
```

#### Call Example

Java sample code:

```
public static JSONObject addDevice(String domain, String clientId, String token, String deviceName, String udid,
     Integer deviceType) {
     HttpPost post = new HttpPost(domain + "/publish/v2/device");
     post.setHeader("Authorization", "Bearer " + token);
     post.setHeader("client_id", clientId);

     JSONObject keyString = new JSONObject();
     JSONArray jsonArray = new JSONArray();
     JSONObject deviceJson = new JSONObject();
     deviceJson.put("deviceName", deviceName);
     deviceJson.put("udid", udid);
     deviceJson.put("deviceType", deviceType);
     jsonArray.add(deviceJson);
     keyString.put("deviceList", jsonArray);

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
