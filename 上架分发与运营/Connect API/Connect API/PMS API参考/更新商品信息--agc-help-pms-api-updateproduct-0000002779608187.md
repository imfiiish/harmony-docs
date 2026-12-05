---
title: "更新商品信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updateproduct-0000002779608187
fileName: agc-help-pms-api-updateproduct-0000002779608187
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:28"
---
# 更新商品信息

#### 功能介绍

此接口用于更新商品定义信息，包含商品价格，展示语言和商品状态。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS PUT |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product |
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
| resource | M | [ProductInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productinfo-0000002750169168) | 商品信息。 |

#### 请求示例

以API Client为例：

```
PUT https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer *** 
appId: 1000001 
 
{ 
    "requestId": "8700018795", 
    "resource": { 
        "productNo": "manageproductput5", 
        "appId": "30140205131", 
        "productName": "创建商品定义信息1000002", 
        "purchaseType": "consumable", 
        "status": "inactive", 
        "defaultPrice": "1000002", 
        "currency": "CNY", 
        "country": "CN", 
        "defaultLocale": "zh-CN", 
        "productDesc": "测试商品描述1000002", 
        "languages": [{ 
            "locale": "zh_CN", 
            "productName": "创建商品定义信息1000002", 
            "productDesc": "测试商品描述1000002" 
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
            "price": "1000002" 
        }] 
    } 
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": "success"
	}
}
```

#### 调用示例

```
“Java”
public static ProductUpdateResp updateProductInfo(String domain, String clientId, String authorization, 
    String appId, ProductUpdateReq request) { 
    ProductUpdateResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product";  
        HttpPut put = new HttpPut(url);  
        put.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        put.setHeader(new BasicHeader("client_id", clientId));  
        put.setHeader(new BasicHeader("appId", appId)); // 使用appId

        StringEntity entity = new StringEntity(JSON.toJSONString(request),  
            ContentType.create("application/json", "UTF-8"));  
        put.setEntity(entity);  

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(put);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);  
            resp = JSON.parseObject(result, ProductUpdateResp.class);  
        }  
        put.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return resp;  
}
```
