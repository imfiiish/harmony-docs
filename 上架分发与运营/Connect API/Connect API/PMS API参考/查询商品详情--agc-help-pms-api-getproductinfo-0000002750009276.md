---
title: "查询商品详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getproductinfo-0000002750009276
fileName: agc-help-pms-api-getproductinfo-0000002750009276
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:28"
---
# 查询商品详情

#### 功能介绍

此接口用于商品详情查询，根据productNo和appId唯一查询一个商品信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product?productNo={productNo}&productId ={productId}&country={country} |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Query

| 参数 | **必选(M)/可选(O)** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| productNo | O | String | 开发者自定义商品标识，和appId唯一确定一个商品。 必须以大小写字母或数字开头，并且只能由大小写字母 (A-Z,a-z)、数字 (0-9)、下划线 (_) 和句点 (.) 组成。同一个应用内商品标识不能重复。 注意： productNo和productId必须至少传一个。 |
| productId | O | String | 注意： productNo和productId必须至少传一个。 |
| country | O | String | 将商品价格转为该国家的价格进行展示。 请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)，例如US、CN。 |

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

#### 请求示例

以API Client为例：

```
GET https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product?productNo=123252532
Content-Type: application/json
client_id: ***
Authorization: Bearer ***
appId: 1000001
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| product | M | [ProductDetailInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productdetailinfo-0000002779728345) | 商品详情信息。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": null
	},
	"product": {
		"country": "US",
		"currency": "USD",
		"defaultLocale": "th_TH",
		"defaultTier": "TIER106",
		"developerId": "wwh_xn",
		"groupId": null,
		"groupName": null,
		"id": "9C1B4C23702341ACA3F51A9FA1B36BF0",
		"isPromotion": 0,
		"languages": [],
		"prices": [],
		"localPrice": null,
		"numberOfUnits": null,
		"periodUnit": null,
		"price": null,
		"purchaseType": "consumable",
		"productDesc": "N88395Y6Z6VL70I4B6S2Z6L68DGW3",
		"productName": "TMC05WU83SF04442VX4",
		"productNo": "/manage/product",
		"resourceType": 7,
		"status": "active",
		"updateTime": "2016-09-23 10:56:24"
	}
}
```

#### 调用示例

```
“Java”
public static ProductDetailQueryResp getProductInfoDetail(String domain, String clientId, String authorization, 
    String appId, String productNo) { 
    ProductDetailQueryQueryResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product";  
        HttpGet get = new HttpGet(url + "?productNo=" + productNo);  
        get.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        get.setHeader(new BasicHeader("client_id", clientId));  
        get.setHeader(new BasicHeader("appId", appId)); // 使用appId

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(get);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);  
            resp = JSON.parseObject(result, ProductDetailQueryResp.class);  
        }  
        get.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return resp;  
}
```
