---
title: "修改资源包版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-modifypkg-0000002750012924
fileName: agc-help-res-pkg-preload-api-modifypkg-0000002750012924
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:28"
---
# 修改资源包版本

#### 功能介绍

- 若isDraft传参为0，提交资源包后台下载任务。提交后，资源包任务为“预上线”状态。
- 若isDraft传参为1，修改资源包下载任务信息。修改后，资源包任务为“草稿”状态。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS PUT |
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
| modifyPackageVersionReq | M | [GWOpModifyPackageVersionReq](#ZH-CN_TOPIC_0000002793453609__zh-cn_topic_0000002328236372_li167456115133) | 修改资源包版本请求体。 |

- GWOpModifyPackageVersionReq
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | isDraft | M | Int(32) | 是否草稿： 0：提交。提交之后进入预发布状态。1：草稿。草稿状态支持重新编辑。 |
  | resourceVersion | O | [GWOpPackageVersionEntity](#ZH-CN_TOPIC_0000002793453609__zh-cn_topic_0000002328236372_li384415309133) | 修改的资源包版本信息。 |
  - GWOpPackageVersionEntity
    | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
    | --- | --- | --- | --- |
    | versionId | M | Long | 资源包版本ID。 |
    | packageName | O | String | 游戏包名。最大长度255个字符。 |
    | appId | M | String | 游戏APP ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
    | version | O | Int | 版本号。 |
    | startTime | O | Long | 开始下载时间。 |
    | endTime | O | Long | 结束下载时间。 |

#### 请求示例

```
PUT games-background-assets-service/v1/open/dev/1******7/package-versions HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
   "isDraft": 0,
    "resourceVersion": {
      "versionId": 0,
      "packageName": "com.abc.test",
      "appId": "12345678",
      "version": 999999999,
      "startTime": 1752595200000,
      "endTime": 1752699999999,
    }
  }
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002793453609__zh-cn_topic_0000002328236372_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |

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
public static JSONObject modifyPkgVersion(String domain, String clientId, String token) {
        HttpPut put = new HttpPut(domain + "/api/games-background-assets-service/v1/open-gw/dev/11/package-versions");
        put.setHeader("Authorization", "Bearer " + token);
        put.setHeader("client_id", clientId);
        put.setHeader("requestId", "1");
        JSONObject resourceVersion = new JSONObject();
        resourceVersion.put("packageName", "com.abc.test");
        resourceVersion.put("appId", "12345678");
        resourceVersion.put("version", 999999999);
        resourceVersion.put("startTime", 1752595200000L);
        resourceVersion.put("endTime", 1752699999999L);
        JSONObject modifyRequest = new JSONObject();
        modifyRequest.put("isDraft", 1);
        modifyRequest.put("resourceVersion", resourceVersion);
        StringEntity entity = new StringEntity(modifyRequest.toString(), Charset.forName("UTF-8"));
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
