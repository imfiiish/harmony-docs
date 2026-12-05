---
title: "批量更新商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-batchupdateproduct-0000002779728337
fileName: agc-help-pms-api-batchupdateproduct-0000002779728337
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:29"
---
# 批量更新商品

#### 功能介绍

此接口用于批量更新商品定义信息，展示语言，商品价格，促销活动信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS PUT |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/batchImportProducts |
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
| requestId | M | String | 请求序列ID，开发者自定义唯一标识符。 |
| products | M | List<[ProductImportInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productimportinfo-0000002779608197)> | 商品列表信息。 |

#### 请求示例

以API Client为例：

```
PUT https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/batchImportProducts 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer *** 
appId: 1000001 
 
{ 
    "requestId": "string", 
    "products": [{ 
        "productNo": "4862300", 
        "status": "active", 
        "productName": "消耗性001", 
        "productDesc": "消耗性简介01", 
        "purchaseType": "auto_subscription", 
        "force": 0, 
        "defaultLocale": "zh_CN", 
        "defaultPriceInfo": { 
            "country": "CN", 
            "price": "55", 
            "currency": "CNY" 
        }, 
        "languages": [{ 
            "locale": "en_GB", 
            "productName": "消耗性01en_GB", 
            "productDesc": "消耗性简介01en_GB" 
        }], 
        "reviewResourceId": "22AA702C947A42A7AF059779D18E872A",
        "reviewPath": "我的-会员中心-黄金会员",
        "reviewNote": "新建商品",
        "taxIncluded": 1,
        "salesCountry": [
            "LK","TW","TJ","TH","TR","TM","AE","UZ","VN","YE","MN","MM","NP","OM","PK","PS","PH",
            "QA","SA","SG","KZ","KW","KG","LA","LB","MO","MY","MV","CN","CY","GE","HK","ID","IQ",
            "IL","JP","JO","AM","AZ","BH","BD","BN","KH","SL","ZA","TZ","TG","TN","UG","ZM","ZW",
            "MR","MU","YT","MA","MZ","NA","NE","NG","RE","RW","ST","SN","GM","GH","GN","GW","KE",
            "LS","LR","LY","MG","MW","ML","KM","CG","CD","CI","DJ","EG","GQ","ER","SZ","ET","GA",
            "DZ","AO","BJ","BW","BF","CM","CV","CF","TD","PA","PY","PE","PR","LC","TT","UY","VE",
            "GD","GP","GT","GY","HT","HN","JM","MX","NI","CA","KY","CL","CO","CR","DO","EC","SV",
            "GF","AI","AR","AW","BS","BO","BR","VG","SK","SI","ES","SE","CH","UA","GB","VA","MC",
            "ME","NL","MK","NO","PL","PT","RO","RU","SM","RS","MT","MD","LI","LT","LU","IT","LV",
            "HU","IS","IE","FI","FR","DE","GI","GR","GL","BG","HR","CZ","DK","EE","FO","AL","AD",
            "AT","BY","BE","BA","AU","CK","FJ","PF", "NR","NZ","PG","SB","TO"
        ],
        "autoAddSaleCountry": 1,
        "prices": [{ 
            "country": "CN", 
            "price": "120" 
        }], 
        "promotion": { 
            "promotionId": "B04888F868440D288337A095B4862300", 
            "promotionTitle": "prom01", 
            "startDate": 3164748860000, 
            "endDate": 3164748869889, 
            "strategy": "introductory", 
            "price": 50, 
            "languages": [{ 
                "locale": "en_GB", 
                "title": "mei guo ming cheng", 
                "desc": "mei guo desc" 
            }], 
            "promotionPrice": [{ 
                "price": 20, 
                "country": "CN" 
            }] 
        } 
    }, { 
        "productNo": "4862301", 
        "status": "active", 
        "productName": "消耗性002", 
        "productDesc": "消耗性简介02", 
        "purchaseType": "auto_subscription", 
        "force": 0, 
        "defaultLocale": "zh_CN", 
        "defaultPriceInfo": { 
            "country": "CN", 
            "price": "60", 
            "currency": "CNY" 
        }, 
        "languages": [{ 
            "locale": "en_GB", 
            "productName": "消耗性02en_GB", 
            "productDesc": "消耗性简介02en_GB" 
        }], 
        "reviewResourceId": "22AA702C947A42A7AF059779D18E872B",
        "reviewPath": "我的-会员中心-白金会员",
        "reviewNote": "新建商品",
        "taxIncluded": 1,
        "salesCountry": [
            "LK","TW","TJ","TH","TR","TM","AE","UZ","VN","YE","MN","MM","NP","OM","PK","PS","PH",
            "QA","SA","SG","KZ","KW","KG","LA","LB","MO","MY","MV","CN","CY","GE","HK","ID","IQ",
            "IL","JP","JO","AM","AZ","BH","BD","BN","KH","SL","ZA","TZ","TG","TN","UG","ZM","ZW",
            "MR","MU","YT","MA","MZ","NA","NE","NG","RE","RW","ST","SN","GM","GH","GN","GW","KE",
            "LS","LR","LY","MG","MW","ML","KM","CG","CD","CI","DJ","EG","GQ","ER","SZ","ET","GA",
            "DZ","AO","BJ","BW","BF","CM","CV","CF","TD","PA","PY","PE","PR","LC","TT","UY","VE",
            "GD","GP","GT","GY","HT","HN","JM","MX","NI","CA","KY","CL","CO","CR","DO","EC","SV",
            "GF","AI","AR","AW","BS","BO","BR","VG","SK","SI","ES","SE","CH","UA","GB","VA","MC",
            "ME","NL","MK","NO","PL","PT","RO","RU","SM","RS","MT","MD","LI","LT","LU","IT","LV",
            "HU","IS","IE","FI","FR","DE","GI","GR","GL","BG","HR","CZ","DK","EE","FO","AL","AD",
            "AT","BY","BE","BA","AU","CK","FJ","PF", "NR","NZ","PG","SB","TO"
        ],
        "autoAddSaleCountry": 1,
        "prices": [{ 
            "country": "CN", 
            "price": "200" 
        }], 
        "promotion": { 
            "promotionId": "B04888F868440D288337A095B4862301", 
            "promotionTitle": "prom02", 
            "startDate": 3164748860000, 
            "endDate": 3164748869889, 
            "strategy": "introductory", 
            "price": 50, 
            "languages": [{ 
                "locale": "en-US", 
                "title": "mei guo ming cheng", 
                "desc": "mei guo desc" 
            }], 
            "promotionPrice": [{ 
                "price": 20, 
                "country": "CN" 
            }] 
        } 
    }] 
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| failedNumber | O | Integer | 批量更新商品中的失败个数。 |
| successNumber | O | Integer | 批量更新商品中的成功个数。 |
| resultInfo | O | List<[ProductImportErrorInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productimporterrorinfo-0000002779728347)> | 失败原因说明。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": "success"
	},
	"failedNumber": 0,
	"resultInfo": [],
	"successNumber": 2
}
```

#### 调用示例

```
“Java”
public static ProductBatchUpdateResp batchUpdateProductInfo(String domain, String clientId, String authorization, 
    String appId, ProductBatchUpdateReq req) { 
    ProductBatchUpdateResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product/batchImportProducts";  
        HttpPut put = new HttpPut(url);  
        put.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        put.setHeader(new BasicHeader("client_id", clientId));  
        put.setHeader(new BasicHeader("appId", appId)); // 使用appId

        StringEntity entity = new StringEntity(JSON.toJSONString(req),  
            ContentType.create("application/json", "UTF-8"));  
        put.setEntity(entity);  

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(put);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);  
            resp = JSON.parseObject(result, ProductBatchUpdateResp.class);  
        }  
        put.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return resp;  
}
```
