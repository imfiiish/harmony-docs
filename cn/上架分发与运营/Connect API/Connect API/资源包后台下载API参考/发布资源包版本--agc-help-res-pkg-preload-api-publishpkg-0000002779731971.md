---
title: "发布资源包版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-publishpkg-0000002779731971
fileName: agc-help-res-pkg-preload-api-publishpkg-0000002779731971
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:28"
---
# 发布资源包版本

#### 功能介绍

发布资源包下载任务。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTP POST |
| 接口方向 | 开发者服务器 ->华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/games-background-assets-service/v1/open-gw/dev/{devId}/package-version/publish |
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

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| appId | M | String | 游戏APP ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| versionId | M | Long | 资源包版本ID。 |

#### 请求示例

```
POST games-background-assets-service/v1/open/dev/1******7/package-versions/publish?appId=6******67&versionId=1 HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002764134732__zh-cn_topic_0000002362394637_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |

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
      "msg": "success"
    }
}
```

#### 调用示例

```
public static JSONObject publishPkgVersion(String domain, String clientId, String token, String appId, Integer versionId) {
    HttpPost put = new HttpPost(
        domain + "/api/games-background-assets-service/v1/open-gw/dev/11/package-version/publish?appId=" + appId + "&versionId=" + versionId);
    put.setHeader("Authorization", "Bearer " + token);
    put.setHeader("client_id", clientId);
    put.setHeader("requestId", "1");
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
