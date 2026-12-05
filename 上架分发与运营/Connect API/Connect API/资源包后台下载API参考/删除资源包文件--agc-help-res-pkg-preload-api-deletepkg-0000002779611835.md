---
title: "删除资源包文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-deletepkg-0000002779611835
fileName: agc-help-res-pkg-preload-api-deletepkg-0000002779611835
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:28"
---
# 删除资源包文件

#### 功能介绍

删除资源包任务文件，要求该资源包任务为下线状态。

若资源包任务为“预上线”或“已发布”状态，开发者可以调用[修改资源包版本](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-modifypkg-0000002750012924)接口（isDraft传为1），将任务状态变更为“草稿”态。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS DELETE |
| 接口方向 | 开发者服务器 ->华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/games-background-assets-service/v1/open-gw/dev/{devId}/package-files |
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
| fileIds | O | String | 资源包文件ID列表，使用英文逗号分隔。取值范围：[1,500]。 |

#### 请求示例

```
DELETE /api/games-background-assets-service/v1/open-gw/dev/12***3344/package-files/?appId=69***47 HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41*****7168
Authorization: Bearer ******
requestId: *****
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002763975212__zh-cn_topic_0000002328396228_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |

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
public static JSONObject deletePackageFiles(String domain, String client_id, String token, String appId, String requestId) {
    HttpDelete httpReq = new HttpDelete(domain + "/api/games-background-assets-service/v1/open-gw/dev/12***3344/package-files/?appId=" + appId);
    httpReq.setHeader("client_id", client_id);
    httpReq.setHeader("Authorization", "Bearer " + token);
    httpReq.setHeader("requestId", requestId);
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
