---
title: "查询商品订阅分组信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getproductgroup-0000002779608185
fileName: agc-help-pms-api-getproductgroup-0000002779608185
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考"
updated: "2026-10-28 09:18:28"
---
# 查询商品订阅分组信息

#### 功能介绍

此接口用于查询商品订阅分组信息。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器->数字商品服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/group/list |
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
| pageNum | O | Integer | 起始页数，默认值：1。 |
| pageSize | O | Integer | 返回数据每页的条数， 默认是20。 取值范围：1~300 |
| orderBy | O | String | 按名称升序或者降序排序。配置JSON对象，key为属性名，value为排序规则。不传值时默认按照数据库中创建时间降序。 key取值范围为： name：订阅分组名称 createTime：创建时间 updateTime：更新时间 value取值desc降序或者asc升序 例如：按name降序，按createTime升序，则配置为{"name": "desc","createTime": "asc"} |

#### 请求示例

以API Client为例：

```
POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/group/list
Content-Type: application/json
client_id: ***
Authorization: Bearer ***
appId: 1000001

{
	"requestId": "12341134541111654111",
	"pageNum": 1,
	"pageSize": 10
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| error | M | [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-errorresult-0000002750169166) | 包含返回码及描述信息的JSON字符串。 |
| totalNumber | M | Integer | 查询出的商品订阅分组总个数。 |
| simpleGroups | O | List<[SimpleGroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-simplegroupinfo-0000002779728353)> | 简要分组信息列表。 |

#### 响应示例

```
{
	"error": {
		"errorCode": 0,
		"errorMsg": null
	},
	"simpleGroups": [{
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749560",
		"groupName": "product_group_0",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749568",
		"groupName": "product_group_8",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749567",
		"groupName": "product_group_7",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749566",
		"groupName": "product_group_6",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749565",
		"groupName": "product_group_5",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749564",
		"groupName": "product_group_4",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749563",
		"groupName": "product_group_3",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749562",
		"groupName": "product_group_2",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749561",
		"groupName": "product_group_1",
		"totalProductNumber": 1
	}, {
		"appId": "C0019467628",
		"effectiveProductNumber": 1,
		"groupId": "5BAA950CD1264659B548D53E90749569",
		"groupName": "product_group_9",
		"totalProductNumber": 1
	}],
	"totalNumber": 10
}
```

#### 调用示例

```
“Java”
public static ProductGroupQueryResp getProducGroups(String domain, String clientId, String authorization,
    String appId, ProductGroupQueryReq req) {
    String url = domain + "/api/pms/product-price-service/v2/manage/product/group/list";
    HttpPost post = new HttpPost(url);
    setHttpHead(clientId, authorization, appId, post);
    StringEntity entity = new StringEntity(JSON.toJSONString(req), ContentType.create("application/json", "UTF-8"));
    post.setEntity(entity);
    String result = getApiResp(post);
    if (StringUtils.isNotEmpty(result)) {
        return JSON.parseObject(result, ProductGroupQueryResp.class);
    }
    return null;
}
```
