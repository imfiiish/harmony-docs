---
title: "查询单个评论详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-getreviewinfo-0000002749889768
fileName: agc-help-comapi-getreviewinfo-0000002749889768
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Comments API参考"
updated: "2026-10-28 09:18:26"
---
# 查询单个评论详情

#### 功能介绍

开发者查询对应鸿蒙应用下的单个评论详情及评论下的回复列表。

#### 使用约束

- 接口调用者已进行过应用推广引擎平台账户登录操作。
- 接口调用者的角色：账号持有者以及经账号持有者授权了“管理评论”或“查看评论”的团队成员角色。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器->应用市场服务端 |
| 接口URL | https://{domain}/api/marketing-api/v2/reviews/manage/dev/reviews/{reviewId}?appId={appId} 中国站点的domain：connect-api.cloud.huawei.com 注意： 调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口时使用的域名必须与本接口域名保持一致，例如本接口使用“connect-api-dre.cloud.huawei.com”，则调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口必须使用“https://connect-api-dre.cloud.huawei.com/api/oauth2/v1/token”。 |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Path

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| reviewId | M | String | 评论ID，可从[查询应用评论列表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-getreviews-0000002750049650)接口中获取。 |

#### Query

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| page | O | Integer | 请求查询的页码，默认1。 例如，查询时page配置为2，limit配置为20，表示返回时每页显示20条评论数据，当前查询第2页。 |
| limit | O | Integer | 每页请求数目，最大100条每页，默认20条。 |

#### Header

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### 请求示例

```
GET https://connect-api.cloud.huawei.com/api/marketing-api/v2/reviews/manage/dev/reviews/200d2d5161f942928d75c553d2bde4ec?appId=80082088208008208820&page=1&limit=100 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer ***
```

#### 响应参数

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| rtnCode | M | Integer | 返回码。 |
| rtnDesc | M | String | 返回码描述信息。 |
| review | O | [ReviewInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-reviewinfo-0000002750049654) | 评论详情。 |
| replyList | O | [ReplyInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-replyinfo-0000002779488689) | 评论下的回复列表。 |
| hasNext | O | Long | 是否有下一页，取值范围： 0：否1：是 |
| total | O | Long | 总记录数。 |

#### 响应示例

```
{ 
    "rtnCode": 0, 
    "rtnDesc": "success", 
    "review": { 
        "content": "用户评论详情......", 
        "reviewId": "123456789101112", 
        "appVersion": "1.0.1", 
        "phoneType": "HUAWEI Pura 70", 
        "rating": 4, 
        "likes": 0, 
        "replies": 4, 
        "dateline": 1752113554485, 
        "auditState": 3, 
        "devReplyContent": "开发者回复详情......", 
        "countryCode": "CN" 
    }, 
    "replyList": [ 
        { 
            "lang": "zh-Hans", 
            "appId": "80082088208008208820", 
            "reviewId": "123456789101112", 
            "devReplyContent": "回复详情1......", 
            "replyTime": 1752113555486, 
            "countryCode": "CN", 
            "toReplyId": "3012806395925626880" 
        }, 
        { 
            "lang": "zh-Hans", 
            "appId": "80082088208008208820", 
            "reviewId": "123456789101112", 
            "devReplyContent": "回复详情2......", 
            "replyTime": 1752113556487, 
            "countryCode": "CN", 
            "toReplyId": "3011640589267431424" 
        } 
    ], 
    "hasNext": 1, 
    "total": 2 
}
```

#### 调用示例

```
public static GetReviewRspData queryReviewInfo(String appId, String reviewId, Integer page, Integer limit) { 
    // 这里只填了必要的参数，其他参数请自行补充 
    String url = domain + "/api/marketing-api/v2/reviews/manage/dev/reviews/" + reviewId; 
    HttpGet get = new HttpGet(url + "?appId=" + appId + "&limit=" + limit + "&page=" + page); 
    get.setHeader("Authorization", "Bearer " + authorization); 
    get.setHeader("client_id", clientId); 
    try { 
        CloseableHttpClient httpClient = HttpClients.createDefault(); 
        CloseableHttpResponse httpResponse = httpClient.execute(get); 
        int statusCode = httpResponse.getStatusLine().getStatusCode(); 
        if (statusCode == HttpStatus.SC_OK) { 
            BufferedReader br = 
                new BufferedReader(new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8)); 
            String result = br.readLine(); 
            GetReviewRspData resp = JSON.parseObject(result, GetReviewRspData.class); 
            return resp; 
        } 
    } catch (Exception e) { 
        log.info("queryReviewInfo fail", e); 
    } 
    return new GetReviewRspData(); 
}
```
