---
title: "查询应用评分列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-app-rating-list-0000002779488687
fileName: agc-help-comapi-app-rating-list-0000002779488687
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Comments API参考"
updated: "2026-10-28 09:18:28"
---
# 查询应用评分列表

#### 功能介绍

开发者查询对应鸿蒙应用下的评分列表。

#### 使用约束

- 接口调用者已进行过应用推广引擎平台账户登录操作。
- 接口调用者的角色：账号持有者以及经账号持有者授权了“管理评论”或“查看评论”的团队成员角色。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器->应用市场服务端 |
| 接口URL | https://{domain}/api/marketing-api/v2/reviews/manage/dev/ratings?appId={appId}&beginTime={beginTime}&endTime={endTime}&countries={countries} 中国站点的domain：connect-api.cloud.huawei.com 注意： 调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口时使用的域名必须与本接口域名保持一致，例如本接口使用“connect-api-dre.cloud.huawei.com”，则调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)接口必须使用“https://connect-api-dre.cloud.huawei.com/api/oauth2/v1/token”。 |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Query

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| beginTime | M | Long | 开始时间的时间戳，从1970/01/01 08:00:00开始计算的毫秒数。 |
| endTime | M | Long | 结束时间的时间戳，从1970/01/01 08:00:00开始计算的毫秒数。 说明： beginTime和endTime之间不能超过6个月的跨度。 |
| countries | M | String | 国家码（例如：CN），多个国家码使用英文逗号分隔，但一次只能查询同一站点内的国家。取值请参考[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。 |
| ratings | O | String | 评分（1~5），该参数不设置时默认查询所有评分的评论内容，否则请设置具体评分，查询多个评分的评论内容时使用英文逗号分隔。 例如： 如果传递参数“5”，则查询所有评分为5的评论。 如果传递参数“4,5”，则查询所有评分为4和5的评论。 |
| appVersions | O | String | 应用版本（例：a.b.c），为应用市场中应用显示的版本号。 该参数不设置时，默认查询所有版本的评论内容，否则请设置具体版本，查询多个版本的评论内容时使用英文逗号分隔。 |
| sort | O | Integer | 排序方式，默认值：0。 0：BYTIME，按时间降序排序。1：BYSCOREDESC，按分数降序排序。2：BYSCOREASC，按分数升序排序。 |
| page | O | Integer | 请求查询的页码，默认1。 例如，查询时page配置为2，limit配置为20，表示返回时每页显示20条评论数据，当前查询第2页。 |
| limit | O | Integer | 每页请求数目，最大100条。每页默认50条。 |

#### Header

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### 请求示例

```
GET https://connect-api.cloud.huawei.com/api/marketing-api/v2/reviews/manage/dev/ratings?appid=100051813&beginTime=1730578852123&endTime=1730578952123&countries=CN 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer ***
```

#### 响应参数

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| rtnCode | M | Integer | 返回码。 |
| rtnDesc | M | String | 返回码描述信息。 |
| score | M | [RatingStat](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-ratingstat-0000002779448839) | 综合评分列表。按国家区分的汇总结果，包括应用的综合评分、应用总评分数量和各评分等级的数量。 |
| appRatings | M | [AppRating](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-apprating-0000002749889770) | 应用评分列表。评分的详细信息，包含评论ID、应用版本号、手机型号、评分、评分发表时间和ISO国家码。 |
| hasNext | M | Long | 是否有下一页，取值范围： 0：否1：是 |
| total | M | Long | 总记录数。 |

#### 响应示例

```
{ 
  "rtnCode": 0, 
  "rtnDesc": "success", 
  "score": [ 
    { 
      "countryCode": "CN", 
      "averageScore": 3.4, 
      "totalRatings": 5, 
      "oneStarTimes": 1, 
      "twoStarTimes": 1,  
      "threeStarTimes": 0, 
      "fourStarTimes": 1,   
      "fiveStarTimes": 2 
    } 
  ], 
  "appRatings": [ 
    { 
      "reviewId": "1234567891011121314", 
      "appVersion": "3.0.0", 
      "phoneType": "Mate70 Pro", 
      "rating": 4, 
      "dateline": 1730578912345, 
      "countryCode": "CN" 
    } 
  ], 
  "hasNext": 0, 
  "total": 1 
}
```

#### 调用示例

```
public static GetAppRatingRspData getAppRatings(String appId, Long beginTime, Long endTime, String countries, 
String ratings, String appVersions, Integer sort, Integer page, Integer limit) { 
    // 这里只填了必要的参数，其他参数请自行补充 
    String url = domain + "/api/marketing-api/v2/reviews/manage/dev/ratings"; 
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
            GetAppRatingRspData resp = JSON.parseObject(result, GetAppRatingRspData.class); 
            return resp; 
        } 
    } catch (Exception e) { 
        log.info("getAppRatings fail", e); 
    } 
    return new GetAppRatingRspData(); 
}
```
