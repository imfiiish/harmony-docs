---
title: "上传符号表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-upload-symbol-table-0000002753159688
fileName: agc-help-report-api-upload-symbol-table-0000002753159688
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-11-10 10:00:02"
---
# 上传符号表

#### 功能介绍

提供了与APMS界面相同符号表上传接口，可以在打包结束后主动调用。

操作流程如下：

1. 开发者调用 POST /apm/openapi/v2/mapping/upload-url，传入 appVersion、fileName、fileSize。
  - 服务端校验文件大小（≤5GB）、格式（so/map/json/zip）、当天上传次数（≤5次）
  - 返回分段上传信息（每段含 headers、method=PUT、url、part_object_id）
2. 开发者按分段信息逐段 PUT 上传文件到 OBS（直传OBS，预签名URL有效期30分钟）。
3. 开发者调用 POST /apm/openapi/v2/mapping/upload-notify，传入 x-object-id、x-app-version、x-file-name、x-upload-id、
  x-upload-request-sha256、x-upload-parts-headers 及分段结果Map（part_object_id、etag、x-google-generation）
  - 服务端校验OBS对象存在，合并分段，写入MySQL映射记录
  - 若为zip文件，提交异步解压任务
  - 返回 recordId
4. 符号表入库后，崩溃堆栈查询时自动进行反混淆。

#### 接口一：获取符号表上传地址

#### 接口原型

|  |  |
| --- | --- |
| **承载协议** | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/apm/apm/openapi/v2/mapping/upload-url/ |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

本接口支持仅支持API客户端方式，请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Header**

| **名称** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| x-app-id | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| x-package-name | M | String | 应用包名 |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| productId | M | String | 项目ID |

**Body**

```
{
    "appVersion": "1.0.0",
    "fileName": "libapp.so",
    "fileSize": 1048576,
    "fileSha256": "dcf5e7055b8bfe76a56267fd4008ea5d657562317aa1fdce592e522092cf493f",
    "versionCode": "10000"    
}
```

| **字段** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| appVersion | M | String | 应用版本 |
| fileName | M | String | 文件名，后缀仅支持so/map/json/zip |
| fileSize | M | Long | 文件大小（字节），最大5GB |
| fileSha256 | M | String | 文件sha256编码 |
| versionCode | O | String | 构建标识符 |

当文件大小小于5M时直传，大于5M时需要按照分片上传逻辑分别上传。

#### 响应参数

- 分片上传结果
  ```
  {
      "data": {
          "1": {
              "headers": {
                  "Authorization": "AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-content-sha256;x-amz-date, Signature=f6fbc73970da1acde54ec90997f137e5a2c9657e472be881d3f90e1c8bbae333",
                  "x-amz-content-sha256": "UNSIGNED-PAYLOAD",
                  "x-amz-date": "20260916T080450Z",
                  "Host": "nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn",
                  "Content-Type": "application/octet-stream"
              },
              "method": "PUT",
              "partSize": 5242880,
              "url": "https://nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn/outer/6917599194797811797/1.0.1671/41bb90196fab412aaccf696d77622738/libentry.so?partNumber=1&uploadId=000001A0A93E0EF7E0C62DD343197F4A"
          },
          "2": {
              "headers": {
                  "Authorization": "AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-content-sha256;x-amz-date, Signature=3ed4edcc59ca38b7320b050b69469b62f179e87e652c5afc73fc61947017a25a",
                  "x-amz-content-sha256": "UNSIGNED-PAYLOAD",
                  "x-amz-date": "20260916T080450Z",
                  "Host": "nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn",
                  "Content-Type": "application/octet-stream"
              },
              "method": "PUT",
              "partSize": 5242880,
              "url": "https://nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn/outer/6917599194797811797/1.0.1671/41bb90196fab412aaccf696d77622738/libentry.so?partNumber=2&uploadId=000001A0A93E0EF7E0C62DD343197F4A"
          },
          "3": {
              "headers": {
                  "Authorization": "AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-content-sha256;x-amz-date, Signature=9275b8ac3bceb9bab29c8a5ea28322e4dd37fb6367da0df5858a94fe883055d5",
                  "x-amz-content-sha256": "UNSIGNED-PAYLOAD",
                  "x-amz-date": "20260916T080450Z",
                  "Host": "nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn",
                  "Content-Type": "application/octet-stream"
              },
              "method": "PUT",
              "partSize": 2052224,
              "url": "https://nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn/outer/6917599194797811797/1.0.1671/41bb90196fab412aaccf696d77622738/libentry.so?partNumber=3&uploadId=000001A0A93E0EF7E0C62DD343197F4A"
          }
      },
      "message": "success",
      "objectId": "outer/6917599194797811797/1.0.1671/41bb90196fab412aaccf696d77622738/libentry.so",
      "reason": "success",
      "uploadId": "000001A0A93E0EF7E0C62DD343197F4A",
      "uploadPartsHeaders": "etag;x-goog-generation"
  }
  ```

- 直传结果
  ```
  {
      "data": {
          "1": {
              "headers": {
                  "Authorization": "AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-client-request-id;x-amz-content-sha256;x-amz-date, Signature=fbed034d99309182259f288bc62792351ba67bb296105ff5c48b34a064be370b",
                  "x-amz-content-sha256": "22fc7ae309a1f062446d3854659ef26f48a3bf17512dd5e76b55e8637c3bdacb",
                  "x-amz-client-request-id": "f94c488faa364c3d8a349158436bc2fb",
                  "x-amz-date": "20260916T080807Z",
                  "connection": "close",
                  "Host": "nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn",
                  "user-agent": "okhttp/4.12.0",
                  "Content-Type": "application/octet-stream"
              },
              "method": "PUT",
              "partObjectId": "",
              "url": "https://nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn/outer/6917599194797811797/1.0.1294/951fe6a349564c0fb5d225d1d995f441/libfire.so"
          }
      },
      "message": "success",
      "objectId": "outer/6917599194797811797/1.0.1294/951fe6a349564c0fb5d225d1d995f441/libfire.so",
      "reason": "success",
      "uploadId": "no multipart upload",
      "uploadPartsHeaders": ""
  }
  ```

| **字段** | **类型** | **说明** |
| --- | --- | --- |
| reason | String | 结果码，默认"success" |
| message | String | 结果消息 |
| data | Map | 分段上传信息，key为分段编号（从"1"开始） |
| data[].headers | Map | OBS请求头，包含Authorization、x-amz-content-sha256、x-amz-date、content-type、Host、Content-MD5 |
| data[].method | String | HTTP方法，固定为PUT |
| data[].url | String | OBS分段上传预签名URL |
| data[].part_object_id | String | 分段对象ID |

#### 错误码

| **HTTP 状态码** | 原因 | **触发条件** |
| --- | --- | --- |
| 400 | invalid_param | 必填字段缺失/文件大小超过5GB/文件格式不支持（非so/map/json/zip）/缺少x-app-id或x-package-name请求头 |
| 401 | unauthorized | AkSk认证签名错误/请求时间戳超过10分钟 |
| 429 | rate_limited | 当天上传超过5次/OLC限流触发 |
| 500 | internal_error | OBS服务异常 |

错误响应样例：

```
{
    "reason": "invalid_param",
    "message": "请求参数校验失败"
}
```

#### 接口二：上传文件至OBS

根据接口一响应中data字段返回的上传信息，将符号表文件上传至华为云OBS。

#### 上传逻辑说明

接口一根据文件大小返回的分段数量不同：

- 单分段直传（文件 ≤ 5MB）：data中仅包含1个分段（key为"1"），uploadId为"no multipart upload"。直接将完整文件内容作为请求体上传。
- 多分段上传（文件 > 5MB）：data中包含多个分段（key从"1"开始递增），每个分段携带独立的url、headers和partSize。用户需根据partSize主动将文件拆分为对应大小的流，逐片上传至各自对应的url。

#### 请求方式

遍历接口一响应的data map，对每个分段执行一次独立的HTTP请求：

| **项目** | **说明** |
| --- | --- |
| 方法 | 接口一响应中data[].method的值，通常为PUT |
| URL | 接口一响应中data[].url，OBS预签名地址 |
| 请求头 | 接口一响应中data[].headers，包含OBS鉴权信息（Authorization、x-amz-date等），必须原样使用，不可修改 |
| 请求体 | 单分段：完整文件二进制内容；多分段：按data[].partSize拆分后的对应分片二进制内容 |

#### 直传示例

当接口一返回uploadId: "no multipart upload"时，data中仅有1个分段，将完整文件内容PUT到对应URL：

```
PUT /outer/6917599194797811797/1.0.1294/951fe6****************d995f441/libfire.so HTTP/1.1
Host: nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn
Authorization: AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, SignedHeaders=content-length;content-type;host;x-amz-client-request-id;x-amz-content-sha256;x-amz-date, Signature=fbed034d99**************************************5c48b34a064be370b
x-amz-content-sha256: 22fc7ae309a1f062446********************12dd5e76b55e8637c3bdacb
x-amz-date: 20260916T080807Z
Content-Type: application/octet-stream
Content-Length: <文件实际字节数>
```

#### 多分段上传示例

当接口一返回多个分段时，用户需将文件按partSize拆分为多个流，按分段编号顺序逐片上传。以下为第1个分片的请求示例：

<第1个分片的二进制流，大小为partSize=5242880字节>

```
PUT /outer/.../libentry.so?partNumber=1&uploadId=000001A*******************3197F4A HTTP/1.1
Host: nsp-apms-deobfuscate-test.obs.cn-north-4.myhuaweicloud.cn
Authorization: AWS4-HMAC-SHA256 Credential=HPUAAAMITO1PTXEXUCEW/20260916/cn-north-4/s3/aws4_request, ...
x-amz-content-sha256: UNSIGNED-PAYLOAD
x-amz-date: 20260916T080450Z
Content-Type: application/octet-stream
Content-Length: 5242880
```

- 所有分段必须按编号顺序依次上传，不可并发。
- 每个分片的Content-Length应与接口一返回的partSize一致（最后一个分片可能较小）。
- 分片上传完成后，需记录每个分片响应头中的ETag值，接口三（上传完成通知）需要使用。

#### 接口三：符号表上传完成通知

#### 接口原型

| **承载协议** | **HTTPS POST** |
| --- | --- |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/apm/apm/openapi/v2/mapping/upload-notify/ |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

**Header**

| **名称** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| authorization | M | String | AkSk签名认证头 |
| x-app-id | M | String | 应用ID |
| x-package-name | M | String | 应用包名 |
| client_id | M | String | 客户端ID |
| productId | M | String | 项目ID |
| x-object-id | M | String | 上传URL返回的对象唯一标识 |
| x-app-version | M | String | 应用版本 |
| x-file-name | M | String | 文件名 |
| x-upload-date | M | String | 上传日期 |
| x-upload-request-sha256 | M | String | 上传请求的SHA256校验值 |
| x-upload-id | M | String | 上传任务ID 分片上传时，使用[获取符号表上传地址](#section576212511432)内返回的uploadid；非分片上传时，则默认为"no multipart upload" |
| x-upload-parts-headers | M | String | 分段上传的请求头信息 |
| x-version-code | O | String | 版本号 |

**Body**

请求体为分段上传结果Map，key为分段编号（与上传URL响应一致）：

```
{
    "parts": {
        "1": {
            "part_object_id": "",
            "etag": "705c14387720b1c4e59713f324062beb",
            "x-google-generation": ""
        },
        "2": {
            "part_object_id": "",
            "etag": "9ec8217a385fbe298b7b3310596d73b5",
            "x-google-generation": ""
        }
    }
}
```

| **字段** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| [分段编号] | M | Map | 分段上传结果，key为分段编号（与上传URL响应一致） |
| [].part_object_id | M | String | 分段对象ID |
| [].etag | M | String | 分段上传后的ETag值 |
| [].x-google-generation | M | String | 分段上传后的Generation值 |

#### 响应参数

```
{
    "reason": "success",
    "message": "success",
    "data": {
        "recordId": "rec-123456789"
    }
}
```

| **字段** | **类型** | **说明** |
| --- | --- | --- |
| reason | String | 结果码，默认"success" |
| message | String | 结果消息 |
| data.recordId | String | 映射文件记录ID |

#### 错误码

| **HTTP 状态码** | 原因 | **触发条件** |
| --- | --- | --- |
| 400 | invalid_param | 必填请求头缺失 |
| 400 | file_not_found | 上传通知时OBS对象不存在 |
| 401 | unauthorized | AkSk认证签名错误/请求时间戳超过10分钟 |
| 429 | rate_limited | OLC限流触发 |
| 500 | internal_error | OBS合并异常/数据库写入异常 |

错误响应样例：

```
{
    "reason": "invalid_param",
    "message": "请求参数校验失败"
}
```
