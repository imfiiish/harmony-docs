---
title: "新增资源包版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-addpkg-0000002779731969
fileName: agc-help-res-pkg-preload-api-addpkg-0000002779731969
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:26"
---
# 新增资源包版本

#### 功能介绍

创建“使用华为CDN”方式的资源包后台下载任务。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 ->华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/games-background-assets-service/v1/open-gw/dev/{devId}/package-versions |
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
| addPackageVersionReq | M | [GWOpAddPackageVersionReq](#ZH-CN_TOPIC_0000002793453563__zh-cn_topic_0000002328396224_li44600132913) | 新增资源包版本请求体。 |

- GWOpAddPackageVersionReq
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | resourceVersion | O | [GWOpPackageVersion](#ZH-CN_TOPIC_0000002793453563__zh-cn_topic_0000002328396224_li473116351793) | 资源包版本信息。 |
  - GWOpPackageVersion
    | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
    | --- | --- | --- | --- |
    | packageName | O | String | 游戏包名。最大长度255个字符。 |
    | appId | M | String | 游戏APP ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
    | version | M | Int | 资源包版本号。要求是不超过9位的整数，且必须大于已创建任务的版本号。 |
    | startTime | M | Long | 资源包下载日期的开始时间。 |
    | endTime | M | Long | 资源包下载日期的结束时间。 |

#### 请求示例

```
POST games-background-assets-service/v1/open/dev/1******7/package-versions HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
    "resourceVersion": {
      "packageName": "com.abc.test",
      "appId": "12345678",
      "version": 99,       
      "startTime": 1752595200000,
      "endTime": 1752699999999,      
    }
  }
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002793453563__zh-cn_topic_0000002328396224_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |
| data | O | [GWOpPackageVersionRspData](#ZH-CN_TOPIC_0000002793453563__zh-cn_topic_0000002328396224_li136119818127) | 响应数据。 |

- GbasRet
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | code | O | Int | 返回码，请参见[错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-errorcode-0000002779731973)。 |
  | msg | O | String | 返回码描述信息。 |
- GWOpPackageVersionRspData
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | versionId | O | Long | 资源包版本ID。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "data": {
    "versionId": 0
  }
}
```

#### 调用示例

```
public static JSONObject addPkgVersion(String domain, String clientId, String token) {
    HttpPost put = new HttpPost(
        domain + "/api/games-background-assets-service/v1/open-gw/dev/11/package-versions");
    put.setHeader("Authorization", "Bearer " + token);
    put.setHeader("client_id", clientId);
    put.setHeader("requestId", "1");
    JSONObject resourceVersion = new JSONObject();
    resourceVersion.put("packageName", "com.abc.test");
    resourceVersion.put("appId", "12345678");
    resourceVersion.put("version", 99);
    resourceVersion.put("startTime", 1752595200000);
    resourceVersion.put("endTime", 1752699999999);
    StringEntity entity = new StringEntity(resourceVersion.toString(), Charset.forName("UTF-8"));
    entity.setContentEncoding("UTF-8");
    entity.setContentType("application/json");
    put.setEntity(entity);
    try {
        CloseableHttpClient httpClient = HttpClients.createDefault();
        CloseableHttpResponse httpResponse = httpClient.execute(put);
        int statusCode = httpResponse.getStatusLine().getStatusCode();
        if (statusCode == HttpStatus.SC_OK) {
            BufferedReader br = new BufferedReader(
                new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8));
            String result = br.readLine();
            JSONObject object = JSON.parseObject(result);
            return object;
        }
    } catch (Exception e) {
        System.out.println(e);
    } finally {
        put.releaseConnection();
    }
    return null;
}
```
