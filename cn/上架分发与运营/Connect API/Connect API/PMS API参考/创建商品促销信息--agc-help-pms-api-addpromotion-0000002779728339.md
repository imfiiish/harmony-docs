---
title: "创建商品促销信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-addpromotion-0000002779728339
fileName: agc-help-pms-api-addpromotion-0000002779728339
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:29"
---
# 创建商品促销信息

#### 功能介绍

此接口用于创建商品促销信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/promotion |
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
| resource | M | [ProductPromotionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productpromotioninfo-0000002779608199) | 商品促销价格信息。 |

#### 请求示例

以API Client为例：

```
POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/promotion 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer *** 
appId: 1000001 
{ 
    "requestId": "123", 
    "resource": { 
        "productNo": "productNo10000004", 
        "startDate": 1975010662000, 
        "endDate": 1975269862000, 
        "status": "active", 
        "strategy": "introductory", 
        "promotionTitle": "postman创建13535", 
        "defaultLocale": "zh-CN", 
        "country": "CN", 
        "currency": "CNY", 
        "promotionType": 4, 
        "promotionDesc": "default desc", 
        "defaultPrice": "50", 
        "languages": [{ 
            "title": "qewr", 
            "locale": "en-GB", 
            "desc": "default desc" 
        }, { 
            "title": "postman创建13535", 
            "locale": "zh-CN", 
            "desc": "default desc" 
        }], 
        "prices": [{ 
            "country": "EG", 
            "price": "500" 
        }, { 
            "country": "CN", 
            "price": "50" 
        }] ,
        "betweenOffersNumOfUnits": 5,
        "betweenOffersPeriodUnit": "M"
    } 
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| promotionId | M | String | 促销唯一ID。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": "create product promotion success"
	},
	"promotionId": "11CECEC1B2F842A09E6F9F83BA1A1A5E"
}
```

#### 调用示例

```
“Java”
public static ProductPromotionCreateResp createProductPromotion(String domain, String clientId, 
    String authorization, String appId, ProductPromotionCreateReq request) { 
    ProductPromotionCreateResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product/promotion";  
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
                resp = JSON.parseObject(result, ProductPromotionCreateResp.class);  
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
