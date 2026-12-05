---
title: "更新商品订阅分组等级信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updateproductgrouplevel-0000002779728335
fileName: agc-help-pms-api-updateproductgrouplevel-0000002779728335
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:28"
---
# 更新商品订阅分组等级信息

#### 功能介绍

此接口用于更新商品订阅分组等级信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS PUT |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/group/level |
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
| groupId | M | String | 订阅组ID。 |
| productGroupInfoList | M | List<[ProductGroupLevelInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productgrouplevelinfo-0000002750009294)> | 订阅组等级信息列表。 |

#### 请求示例

以API Client为例：

```
PUT https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/group/level 
Content-Type: application/json   
client_id: ***   
Authorization: Bearer ***   
appId: 1000001 

{
  "requestId": "12312313",
  "groupId": "1231",
  "productGroupInfoList": [
    {
      "productId": "1231231",
      "subLevel": 1
    }
  ]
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
    "errorMsg": "string"
  }
}
```

#### 调用示例

```
“Java”
public static ProductGroupLevelUpdateResp updateGroupLevel(String domain, String clientId,  
    String authorization, String appId, ProductGroupLevelUpdateReq request) {  
    ProductPromotionUpdateResp resp = null;   
    try {   
        String url = domain + "/api/pms/product-price-service/v2/manage/product/group/level";   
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
            if (StringUtils.isNotEmpty(result)) {  
                resp = JSON.parseObject(result, ProductGroupLevelUpdateResp.class);   
            }   
        }   
        put.releaseConnection();   
        httpClient.close();   
    } catch (Exception e) {   
        e.printStackTrace(); // 打印异常信息，以便调试 
    }   
    return resp;   
}
```
