---
title: "批量创建商品"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-batchaddproduct-0000002779728333
fileName: agc-help-pms-api-batchaddproduct-0000002779728333
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:28"
---
# 批量创建商品

#### 功能介绍

此接口用于批量创建商品定义信息，展示语言，商品价格，促销活动信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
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
| requestId | M | String | 请求序列，开发者自定义唯一标识符。 |
| products | M | List<[ProductImportInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productimportinfo-0000002779608197)> | 商品列表信息。 |

#### 请求示例

以API Client为例：

```
POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/batchImportProducts 
Content-Type: application/json 
client_id: *** 
Authorization: Bearer *** 
appId: 1000001 
 
{ 
    "requestId": "string", 
    "products": [{ 
        "productNo": "1001000002", 
        "status": "drafts", 
        "productName": "消耗型001", 
        "productDesc": "消耗型简介01", 
        "purchaseType": "consumable", 
        "defaultLocale": "zh_CN", 
        "defaultPriceInfo": { 
            "country": "CN", 
            "price": "100", 
            "currency": "CNY" 
        }, 
        "languages": [{ 
            "locale": "en_GB", 
            "productName": "消耗型01en_GB", 
            "productDesc": "消耗型简介01en_GB" 
        }], 
        "prices": [{ 
            "country": "CN", 
            "price": "200" 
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
      
    }, { 
        "productNo": "1011000002", 
        "status": "drafts", 
        "productName": "消耗型002", 
        "productDesc": "消耗型简介02", 
        "purchaseType": "consumable", 
        "defaultLocale": "zh_CN", 
        "defaultPriceInfo": { 
            "country": "CN", 
            "price": "100", 
            "currency": "CNY" 
        }, 
        "languages": [{ 
            "locale": "en_GB", 
            "productName": "消耗型02en_GB", 
            "productDesc": "消耗型简介02en_GB" 
        }], 
        "prices": [{ 
            "country": "CN", 
            "price": "200" 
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
         
    }] 
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| failedNumber | M | Integer | 批量创建商品中的失败个数。 |
| successNumber | M | Integer | 批量创建商品中的成功个数。 |
| resultInfo | M | List<[ProductImportErrorInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productimporterrorinfo-0000002779728347)> | 失败原因说明。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": "Batch operate products success."
	},
	"failedNumber": 0,
	"resultInfo": [],
	"successNumber": 2
}
```

#### 调用示例

```
“Java”
import org.apache.http.HttpResponse;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.entity.StringEntity;
import org.apache.http.impl.client.CloseableHttpClient;
import org.apache.http.impl.client.HttpClients;
import org.apache.http.util.EntityUtils;
import org.apache.http.HttpStatus;
import org.apache.http.Consts;
import org.apache.http.client.config.RequestConfig;
import org.apache.http.message.BasicHeader;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.IOException;

public static ProductBatchImportResp batchImportProducts(String domain, String clientId, String authorization, 
    String appId, ProductBatchImportReq req) { 
    ProductBatchImportResp resp = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/product/batchImportProducts";  
        HttpPost post = new HttpPost(url);  
        post.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        post.setHeader(new BasicHeader("client_id", clientId));  
        post.setHeader(new BasicHeader("appId", appId)); 

        StringEntity entity = new StringEntity(JSON.toJSONString(req),  
            ContentType.create("application/json", "UTF-8"));  
        post.setEntity(entity);  

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(post);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);
            resp = JSON.parseObject(result, ProductBatchImportResp.class);  
        }  
        post.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return resp;  
}
```
