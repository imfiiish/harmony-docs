---
title: "Obtaining Chunk Upload URLs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490
fileName: agc-help-upload-api-obbfile-uploadurl-0000002236041490
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2026-04-03 06:34:14"
---
# Obtaining Chunk Upload URLs

#### Function

This API is used to obtain the upload URLs of all chunks after [chunk information initialization](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677).

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/upload/multipart/parts |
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
| objectId | Yes | String | Object ID. The value must be the same as that of **objectId** generated during [chunk information initialization](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677). |
| nspUploadId | Yes | String | Upload ID. The value must be the same as that of **nspUploadId** generated during [chunk information initialization](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677). |

#### Body

The request body carries chunk details in JSON format. The following table describes the parameters.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| additionalProp*X* | Yes | [FilePartInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartinfo-0000002237498540) | Chunk details. The *X* variable indicates the chunk ID, with the number at the end of the ID starting from 1, for example, **additionalProp1** and **additionalProp2**. |

#### Request Example

```
POST /api/publish/v2/upload/multipart/parts?objectId=*******&nspUploadId=***** HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
    "additionalProp1": {
        "sha256": "",
        "length": 5242880
    },
    "additionalProp2": {
        "sha256": "",
        "length": 3519290
    }
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-connectret-0000002273607369) | Result code and description. |
| uploadInfoMap | Yes | HashMap<String, [FilePartUploadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartuploadinfo-0000002237338748)> | Map object that contains the chunk URLs. The key represents the chunk number, for example, **additionalProp1** and **additionalProp2**.The value is an instance of the [FilePartUploadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartuploadinfo-0000002237338748) entity class and contains the chunk upload URL. |

#### Response Example

```
{
    "ret": {
        "code": 0,
        "msg": "success"
     },
    "uploadInfoMap": {
            "additionalProp1": {
                    "url": "https://xxx.xxx.com/CN/20200728/1595904761905-6f2cca88-73fe-403e-9fc0-a49648aac596.jpg?partNumber=1&uploadId=000001739*****CEBAEC4E5A",
                   "method": "PUT",
                   "partObjectId": "",
                   "headers": {
                            "Authorization": "AWS4-HMAC-SHA256 Credential=I06FNCS*********ZC/20200728/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-content-sha256;x-amz-date, Signature=51015****************224b1281931781",
                           "x-amz-content-sha256": "UNSIGNED-PAYLOAD",
                           "x-amz-date": "202****022Z",
                           "Host": "agc-fhs-dev-test.obs.cn-north-4.****.com",
                           "Content-Type": "application/octet-stream"
                     }
               },
            "additionalProp2": {
                 ....
              } 
      }  
}
```
