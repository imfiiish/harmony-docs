---
title: "资源包文件上传确认"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-pkguploadconfirm-0000002750172796
fileName: agc-help-res-pkg-preload-api-pkguploadconfirm-0000002750172796
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:27"
---
# 资源包文件上传确认

#### 功能介绍

确认资源包文件已上传。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTP POST |
| 接口方向 | 开发者服务器 ->华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/games-background-assets-service/v1/open-gw/dev/{devId}/package-file/confirm |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Header

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)，其中“角色”支持勾选“APP管理员”、“管理员”、“运营”。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| requestId | M | String | 请求ID，最大长度128个字符，必须唯一。开发者自定义，用于鉴别是否是重复请求。 |

#### Path

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| devId | M | Long | 开发者ID。 |

#### Body

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| fileConfirmReq | M | [GWUploadFileConfirmReq](#ZH-CN_TOPIC_0000002764135098__zh-cn_topic_0000002362394641_li9381123216197) | 文件确认请求体。 |

- GWUploadFileConfirmReq
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | appId | O | String | 游戏APP ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
  | fileId | O | Long | 文件ID。 |
  | uploadResult | M | Int(32) | 上传结果： 0：成功1：失败 |
  | versionId | M | Long | 资源包版本ID。 |
  | hotUpdateVersion | O | String | 资源包子版本号。最长128个字符。 |
  | filePartConfirmInfos | O | List<[GWFilePartConfirmInfo](#ZH-CN_TOPIC_0000002764135098__zh-cn_topic_0000002362394641_li660113537197)> | 文件分片确认信息。 |
  - GWFilePartConfirmInfo
    | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
    | --- | --- | --- | --- |
    | partNo | O | String | 分段序号。最大长度1024个字符。 |
    | partObjectId | O | String | 分段对象，大文件创建接口响应获取。最大长度2048个字符。 |
    | etag | O | String | 分段Etag，上传至OBS响应的header中获取。最大长度2048个字符。 |
    | xGoogleGeneration | O | String | 分段x_google_gengration，上传至OBS响应的header中获取。最大长度2048个字符。 |

#### 请求示例

```
POST /api/games-background-assets-service/v1/open-gw/dev/12***3344/package-file/confirm HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41*****7168
Authorization: Bearer ******
requestId: *****
{
    "appId": "12345678",
    "fileId": 17***736,
    "uploadResult": 0,
    "versionId": 0, 
    "hotUpdateVersion": "2.4.1",
    "filePartConfirmInfos": [
      {
        "partNo": "20",
        "partObjectId": "string",
        "etag": "string",
        "xGoogleGeneration": "string"
      }
    ]
  }
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002764135098__zh-cn_topic_0000002362394641_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |

- GbasRet
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | code | O | Int | 返回码，请参见[错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-errorcode-0000002779731973)。 |
  | msg | O | String | 返回码描述信息。 |

#### 响应示例

```
{
    "ret": {
      "code": 0,
      "msg": "string"
    }
  }
```

#### 调用示例

```
public static JSONObject uploadFileConfirm(String domain, String client_id, String token, String requestId) {
    HttpPost httpReq = new HttpPost(domain + "/api/games-background-assets-service/v1/open-gw/dev/12***3344/package-file/confirm");
    httpReq.setHeader("client_id", client_id);
    httpReq.setHeader("Authorization", "Bearer " + token);
    httpReq.setHeader("requestId", requestId);
    JSONObject keyString = new JSONObject();
    //Request Body
    keyString.put("appId", "12345678");
    keyString.put("fileId", 17***736);
    keyString.put("uploadResult", 0);
    keyString.put("versionId", 0);
    keyString.put("hotUpdateVersion", "2.4.1");
    GWFilePartConfirmInfo gWFilePartConfirmInfo = new GWFilePartConfirmInfo();
    gWFilePartConfirmInfo.setPartNo("100");
    gWFilePartConfirmInfo.setPartObjectId("***");
    gWFilePartConfirmInfo.setEtag("***");
    gWFilePartConfirmInfo.setXGoogleGeneration("***");
    List<GWFilePartConfirmInfo> filePartConfirmInfos = new ArrayList<>();
    filePartConfirmInfos.add(gWFilePartConfirmInfo);
    keyString.put("filePartConfirmInfos", filePartConfirmInfos);
    StringEntity entity = new StringEntity(keyString.toString(), Charset.forName("UTF-8"));
    entity.setContentEncoding("UTF-8");
    entity.setContentType("application/json");
    httpReq.setEntity(entity);
    try {
        CloseableHttpClient httpClient = HttpClients.createDefault();
        CloseableHttpResponse httpResponse = httpClient.execute(httpReq);
        int statusCode = httpResponse.getStatusLine().getStatusCode();
        if (statusCode == HttpStatus.SC_OK) {
            BufferedReader br = new BufferedReader(new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8));
            String result = br.readLine();
            JSONObject object = JSON.parseObject(result);
            return object;
        }
    } catch (Exception e) {
        e.printStackTrace();
    }
    return null;
}
```
