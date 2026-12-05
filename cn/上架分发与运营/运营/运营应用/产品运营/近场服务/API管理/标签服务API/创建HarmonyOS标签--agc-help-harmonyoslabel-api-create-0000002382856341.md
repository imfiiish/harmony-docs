---
title: "创建HarmonyOS标签"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-create-0000002382856341
fileName: agc-help-harmonyoslabel-api-create-0000002382856341
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > API管理 > 标签服务API"
updated: "2026-10-09 13:46:28"
---
# 创建HarmonyOS标签

#### 功能介绍

此接口用于为HarmonyOS应用或元服务创建HarmonyOS标签。

#### 使用约束

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/shs/v1/hmcode |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，二者区别请参见[获取服务端API授权](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-authorize-0000002553919617)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-authorize-0000002553919617#section104621343151212)中获取的鉴权令牌。 |
| appId | M | Integer(64) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| productId | M | String | 项目ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-authorize-0000002553919617#section14162113625516)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section12242154616187)中获取的access_token。 |
| appId | M | Integer(64) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| productId | M | String | 项目ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

#### Body

请求Body中使用JSON格式携带HarmonyOS标签内容，参数如下表所示。

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| codeName | M | String | HarmonyOS标签名称，即应用域名名称或者元服务链接名称。 |
| linkingUrl | M | String | 如果是应用，则为域名链接+路径+参数，示例：https://domain/path1/path2?key1=value1&key2=value2 如果是元服务，则为链接，示例：https://atomicservicetest.lfdlatest01cn.hwcloudtest.cn/u1po |
| customParameters | O | String | 自定义参数，示例：key1=value1&key2=value2 |
| servicePath | O | String | 服务路径，示例：/path1/path2 必须以“/”开头，结尾不允许有“/”。 |
| codeType | M | Integer | HarmonyOS标签类型。 取值范围： 1：碰扫合一 2：碰一碰 3：扫一扫 |
| airtouchConfig | O | [AirtouchConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-airtouchconfig-0000002349016176) | AirTouch配置信息。 说明： codeType取值为1（碰扫合一）或者2（碰一碰）时，此参数必填。 |

#### 请求示例

```
POST /api/shs/v1/hmcode HTTP/1.1  
Host: connect-api.cloud.huawei.com  
client_id: 41*******7168  
Authorization: Bearer ******* 
appId: ********** 
productid: *******
{
    "codeName": "小冰糖",
    "linkingUrl": "https://linking.xiaobingtang.cn",
    "customParameters": "key1=value1&Key2=value2",
    "servicePath": "/path1/path2",
    "codeType": "3"
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-harmonyoslabel-api-connectret-0000002382896625) | 包含返回码及描述信息的结果。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  }
}
```

#### 调用示例

```
public static void createHmCode(String domain,String clientId, String token, String appId, String productId){
    HttpPost post = new HttpPost(domain + "/api/shs/v1/hmcode");
    post.setHeader("Authorization", "Bearer " + token);
    post.setHeader("client_id", clientId);
    post.setHeader("appId", appId);
    post.setHeader("productId", productId);
    JSONObject keyString = new JSONObject();
    keyString.put("codeName", "小冰糖");
    keyString.put("linkingUrl", "https://linking.xiaobingtang.cn");
    keyString.put("customParameters", "key1=value1&Key2=value2");
    keyString.put("servicePath", "/path1/path2");
    keyString.put("codeType", 3);
    StringEntity entity = new StringEntity(keyString.toString(), Charset.forName("UTF-8"));
    entity.setContentEncoding("UTF-8");
    entity.setContentType("application/json");
    post.setEntity(entity);
	try {
		CloseableHttpClient httpClient = HttpClients.createDefault();
		CloseableHttpResponse httpResponse = httpClient.execute(post);
		int statusCode = httpResponse.getStatusLine().getStatusCode();
		if (statusCode == HttpStatus.SC_OK) {
			BufferedReader br =
				new BufferedReader(new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8));
			String result = br.readLine();
			JSONObject object = JSON.parseObject(result);
			System.out.println(object.get("ret"));
		}
	} catch (Exception e) {
		e.printStackTrace();
	}
}
```
