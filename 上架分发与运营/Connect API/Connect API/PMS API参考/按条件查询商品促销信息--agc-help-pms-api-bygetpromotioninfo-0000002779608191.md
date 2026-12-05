---
title: "按条件查询商品促销信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-bygetpromotioninfo-0000002779608191
fileName: agc-help-pms-api-bygetpromotioninfo-0000002779608191
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:29"
---
# 按条件查询商品促销信息

#### 功能介绍

此接口用于商品促销查询，支持多条件过滤。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/promotion/list |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Header

API Client和OAuth Client区别参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**API Client方式**

| 参数 | 必选(M)/可选(O) | 类型 | 描述 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

**OAuth Client方式**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| oauth2Token | M | String | 认证信息，传入[获取用户授权码](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agcapi-getstarted-0000001111845114#section949717114392)中获取的Access Token。 |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

#### Body

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| requestId | M | String(64) | 请求序列，开发者自定义唯一标识符。 |
| productNo | O | String | 查询指定的商品的促销信息。 |
| promotionId | O | String | 预留字段，暂不启用。 |
| strategy | O | String | 策略类型： trial：免费（仅自动续期型商品支持） introductory：按周期扣费（仅自动续期型商品支持） pay-up-front：提前支付（仅自动续期型商品支持） single-promotion：单商品优惠（仅消耗型，非消耗型，非续期型商品支持） |
| pageNum | O | Integer | 请求查询的起始页码，默认值：1。 |
| pageSize | O | Integer | 每页请求数目，默认每页20条，最大不能超过300。 |
| orderBy | O | String | 按名称升序或者降序排序。配置JSON对象，key为属性名，value为排序规则。 key取值范围为： createTime：创建时间 updateTime：更新时间 status：促销进行状态 startDate：开始促销时间 endDate：结束促销时间 value取值desc降序或者asc升序 例如：按createTime升序，updateTime降序, 则配置为{"createTime": "asc","updateTime": "desc"} |
| filterBy | O | String | 支持按促销状态和时间过滤。配置JSON对象，key为属性名，value为过滤的值。 key值范围如下： status：促销状态取值范围为 0：正在进行中的促销 1：未开始的促销 2：已结束的促销 例如：单选{"status":"0"}和多选{"status":["0", "1"]} startDate：促销开始时间范围 例如：{"startDate":{"1621843475000":"1631435475000"}} endDate：促销结束时间范围 例如：{"endDate":{"1621843475000":"1631435475000"}} date：该时间范围内开始的促销、结束的促销和进行中的促销活动 例如：{"date":{"1621843475000":"1631435475000"}} key值可以包含上面的所有取值进行组合过滤，比如同时使用status和startDate过滤可以用下面的JSON： {"status":[ "0","1"],"startDate":{"1021843475000":"1631435475000"}} |
| promotionType | O | Integer | 促销类型，默认值：0。 0：新用户促销 1：自定义人群促销 4：退订挽留促销 |
| offerId | O | String | 优惠促销标识符，用于区分不同优惠促销，该ID当前商品下唯一，最大长度64个字符，需满足[0-9a-zA-Z]，仅在促销类型为自定义人群促销时支持。 |

#### 请求示例

以API Client为例：

```
POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/promotion/list
Content-Type: application/json
client_id: ***
Authorization: Bearer ***
appId: 1000001

{
	"requestId": "123411111111",
	"productNo": "testforpms715U157",
	"strategy": "introductory",
	"pageNum": 1,
	"pageSize": 10,
        "promotionType": 1,
        "offerId": "123131ds"
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| totalNumber | M | Integer | 查询出的商品促销总个数。 |
| productPromotions | O | List<[ProductPromotions](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productpromotions-0000002779728349)> | 商品促销信息列表。 |

#### 响应示例

```
{ 
    "error": { 
        "errorCode": 0, 
        "errorMsg": null 
    }, 
    "productPromotions": [{ 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9554", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0 
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9556", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0 
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9558", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0 
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9551", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0 
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9553", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0  
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9555", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0  
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9557", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0  
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9550", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0  
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9559", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 0  
    }, { 
        "createId": "wwh_xn", 
        "createTime": "2019-12-06 16:28:56", 
        "defaultLocale": "zh-CN", 
        "defaultTier": "TIER104", 
        "endDate": 1975269862000, 
        "numberOfUnits": null, 
        "periodUnit": null, 
        "productId": "9C1B4C23702341ACA3F51A9FA1B36BF0", 
        "promotionDesc": "default desc", 
        "promotionId": "26B62881C5204E7285EFE6E8A7CF9552", 
        "promotionTitle": "postman创建13535", 
        "startDate": 1975010662000, 
        "status": 1, 
        "promotionStatus": "active", 
        "strategy": "introductory", 
        "updateId": null, 
        "updateTime": null, 
        "promotionCountryCount": 0, 
        "promotionType": 4,
        "betweenOffersNumOfUnits": 5,
        "betweenOffersPeriodUnit": "M"  
    }], 
    "totalNumber": 10 
}
```

#### 调用示例

```
“Java”
public static ProductPromotionQueryResp getProductPromotions(String domain, String clientId, String authorization, 
    String appId, ProductPromotionQueryReq request) { 
    ProductPromotionQueryResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product/promotion/list";  
        HttpPost post = new HttpPost(url);  
        post.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        post.setHeader(new BasicHeader("client_id", clientId));  
        post.setHeader(new BasicHeader("appId", appId)); // 使用appId

        StringEntity entity = new StringEntity(JSON.toJSONString(request),  
            ContentType.create("application/json", "UTF-8"));  
        post.setEntity(entity);  

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(post);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);  
            if (StringUtils.isNotEmpty(result)) { 
                resp = JSON.parseObject(result, ProductPromotionQueryResp.class);  
            }  
        }  
        post.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return resp;  
}
```
