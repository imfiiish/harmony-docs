---
title: "查询关联APP已有商品类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getappproducttype-0000002750169164
fileName: agc-help-pms-api-getappproducttype-0000002750169164
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:29"
---
# 查询关联APP已有商品类型

#### 功能介绍

此接口用于查询关联APP已有商品类型。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/application/basic |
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
| purchaseType | M | String | 商品类型。如果查多种商品类型，使用英文逗号分隔，取值如下： consumable：消耗型 auto_subscription：自动续期型 non_consumable：非消耗型 non_renewing_subscription：非续期订阅型 |
| appId | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

#### 请求示例

以API Client为例：

```
GET https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/application/basic?purchaseType=non_consumable&appId=1000001 
Content-Type: application/json  
client_id: ***  
Authorization: Bearer ***  
appId: 1000001
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| productTypeList | O | String | 商品类型列表。 0：consumable消耗型 2：auto_subscription自动续期型 3：non_consumable非消耗型 4：non_renewing_subscription非续期订阅型 |
| packageType | O | String | 包类型，固定取值 ： android harmony |
| isCheckProductType | O | Integer | 是否关联APP，固定取值： 0：已关联 1：未关联 |

#### 响应示例

```
{
	"productTypeList": "0;2;3;4", 
        "packageType": "harmony",
	"isCheckProductType": 0
}
```

#### 调用示例

```
“Java”
public static AppInfo queryAppBasicInfoV2(String domain, String clientId, String authorization, String appId, 
    String purchaseType) { 
    AppInfo appInfo = null;  
    try {  
        String url = domain + "/api/pms/product-price-service/v2/manage/application/basic";  
        HttpGet get = new HttpGet(url + "?appId=" + appId + "&purchaseType=" + purchaseType);  
        get.setHeader(new BasicHeader("Authorization", "Bearer " + authorization));  
        get.setHeader(new BasicHeader("client_id", clientId));  
        get.setHeader(new BasicHeader("appId", appId)); // 使用appId

        CloseableHttpClient httpClient = HttpClients.createDefault();  
        HttpResponse response = httpClient.execute(get);  
        int statusCode = response.getStatusLine().getStatusCode();  
        if (statusCode == HttpStatus.SC_OK) {  
            String result = EntityUtils.toString(response.getEntity(), Consts.UTF_8);  
            if (StringUtils.isNotEmpty(result)) { 
                appInfo = JSON.parseObject(result, AppInfo.class);  
            }  
        }  
        get.releaseConnection();  
        httpClient.close();  
    } catch (Exception e) {  
        e.printStackTrace(); // 打印异常信息，以便调试
    }  
    return appInfo;  
}
```
