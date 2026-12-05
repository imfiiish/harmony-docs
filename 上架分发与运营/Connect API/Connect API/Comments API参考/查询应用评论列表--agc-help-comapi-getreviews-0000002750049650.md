---
title: "查询应用评论列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-getreviews-0000002750049650
fileName: agc-help-comapi-getreviews-0000002750049650
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Comments API参考"
updated: "2026-10-28 09:18:26"
---
# 查询应用评论列表

#### 功能介绍

开发者查询对应鸿蒙应用下的评论列表。

#### 使用约束

- 接口调用者已进行过应用推广引擎平台账户登录操作。
- 接口调用者的角色：账号持有者以及经账号持有者授权了“管理评论”或“查看评论”的团队成员角色。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器->应用市场服务端 |
| 接口URL | https://{domain}/api/marketing-api/v2/reviews/manage/dev/reviews?appId={appId}&beginTime={beginTime}&endTime={endTime}&countries={countries} 中国站点的domain：connect-api.cloud.huawei.com 注意： 调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口时使用的域名必须与本接口域名保持一致，例如本接口使用“connect-api-dre.cloud.huawei.com”，则调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口必须使用“https://connect-api-dre.cloud.huawei.com/api/oauth2/v1/token”。 |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Query

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| content | O | String | 评论内容的关键词，支持模糊匹配。 |
| beginTime | M | Long | 开始时间的时间戳，从1970/01/01 08:00:00开始计算的毫秒数。 |
| endTime | M | Long | 结束时间的时间戳，从1970/01/01 08:00:00开始计算的毫秒数。 说明： beginTime和endTime之间不能超过6个月的跨度。 |
| countries | M | String | 国家码（例如：CN），多个国家码使用英文逗号分隔，但一次只能查询同一站点内的国家。取值请参考[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。 |
| ratings | O | String | 评分（1~5），该参数不设置时默认查询所有评分的评论内容，否则请设置具体评分，查询多个评分的评论内容时使用英文逗号分隔。 例如： 如果传递参数“5”，则查询所有评分为5的评论。 如果传递参数“4,5”，则查询所有评分为4和5的评论。 |
| appVersions | O | String | 应用版本（例：a.b.c），为应用市场中应用显示的版本号。 该参数不设置时，默认查询所有版本的评论内容，否则请设置具体版本，查询多个版本的评论内容时使用英文逗号分隔。 |
| devReplyStates | O | String | 答复状态，该参数不设置时默认查询所有答复状态的评论内容。 0：未答复，用户提交评论后的状态。1：已答复，开发者已针对该评论发表了答复。6：用户追加回复开发者，用户针对开发者的答复内容进行了追加回复。3：答复内容被回复，开发者针对用户追加的回复进行了答复。 可以查询多个答复状态的评论数据，多个答复状态之间使用英文逗号分隔。 |
| langs | O | String | 语言（例：zh），采用ISO-639-1标准。 该参数不设置时默认查询所有语言类型的评论内容，否则请设置具体语言，查询多个语言的评论内容时使用英文逗号分隔。 |
| sort | O | Integer | 排序方式，默认值：0。 0：BYTIME，按时间降序排序。1：BYSCOREDESC，按分数降序排序。2：BYSCOREASC，按分数升序排序。 |
| page | O | Integer | 请求查询的页码，默认1。 例如，查询时page配置为2，limit配置为20，表示返回时每页显示20条评论数据，当前查询第2页。 |
| limit | O | Integer | 每页请求数目，最大100条每页，默认20条。 |

#### Header

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### 请求示例

```
GET https://connect-api.cloud.huawei.com/api/marketing-api/v2/reviews/manage/dev/reviews?appid=100051813&beginTime=1730578852123&endTime=1730578952123&countries=CN 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer ***
```

#### 响应参数

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| rtnCode | M | Integer | 返回码。 |
| rtnDesc | M | String | 返回码描述信息。 |
| data | M | [ReviewInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-replyinfo-0000002779488689) | 评论列表详情。 |
| hasNext | M | Long | 是否有下一页，取值范围： 0：否1：是 |
| total | M | Long | 总记录数。 |

#### 响应示例

```
{   
  "rtnCode": 0, 
  "rtnDesc": "success", 
  "data": [ 
    { 
      "content": "Comment content......", 
      "reviewId": "1234567891011121314", 
      "appVersion": "3.0.0", 
      "phoneType": "Mate70 Pro", 
      "rating": 3, 
      "likes": 0, 
      "replies": 0, 
      "dateline": 1730578912345, 
      "auditState": 3, 
      "devReplyContent": "ReplyContent......", 
      "countryCode": "CN" 
    } 
  ], 
  "hasNext": 0, 
  "total": 1 
}
```

#### 调用示例

```
public static QueryReviewsRspData queryReviewList(String appId, String content, Long beginTime, Long endTime, String countries, String ratings, String appVersions, String devReplyStates, String langs, Integer sort, Integer page, Integer limit) { 
    // 这里只填了必要的参数，其他参数请自行补充 
    String url = domain + "/api/marketing-api/v2/reviews/manage/dev/reviews"; 
    HttpGet get = new HttpGet(url + "?appId=" + appId + "&beginTime=" + beginTime + "&endTime=" + endTime 
        + "&limit=" + limit + "&page=" + page); 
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
            QueryReviewsRspData resp = JSON.parseObject(result, QueryReviewsRspData.class); 
            return resp; 
        } 
    } catch (Exception e) { 
        log.info("getAppReviews fail", e); 
    } 
    return new QueryReviewsRspData(); 
}
```
