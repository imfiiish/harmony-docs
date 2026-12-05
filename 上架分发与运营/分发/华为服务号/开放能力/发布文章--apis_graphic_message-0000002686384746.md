---
title: "发布文章"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/apis_graphic_message-0000002686384746
fileName: apis_graphic_message-0000002686384746
lang: cn
section: "上架分发与运营 > 分发 > 华为服务号 > 开放能力"
updated: "2026-11-11 01:50:34"
---
# 发布文章

服务号对外提供文章管理和发布的API接口，供第三方开发者调用，即可通过API方式实现[发布文章](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/article-0000002508827071)。

1）功能介绍

发布文章，需要预先申请文章ID，图片通过“文章资源上传”接口上传，然后再调用文章创建接口， 最后调文章审核提交。

2）约束与限制

开发者需要在对应服务号管理页面，配置开发者设置信息。

上传文章资源时，文件大小和格式需符合平台规定。

新创建的文章需要先调用文章ID申请API获取ID。

发布文章需要使用已知的文章ID进行发送，且每个开发者创建/发布文章数量受平台规则约束，具体可参考[认证后服务号权益](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/certified_service-0000002668317330#section537633512380)。

3）API列表

开发者可通过本服务实现：

文章ID申请（API名称：applyMaterialId）

文章资源上传（API名称：uploadMaterialResource）

文章创建（API名称：createPubMsg）

文章审核提交（API名称：submitPubMaterial）

也可使用[API Explorer](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/ups/243650030995958587)通过API名称搜索查询

#### 1、文章ID申请

接口原型

**承载协议：** HTTPS GET

**接口方向：** 开发者服务器 -> HarmonyOS 开发者中心网关

**接口URL：** https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/applyId

**数据格式：** Content-Type: application/json

**说明**

**接口URL中的[projectId]**：项目ID，获取方式见[接入前提](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/apis-0000002508827075#section1513755284912)。

**Request Header**

| **参数** | **取值描述** | **样例** |
| --- | --- | --- |
| Authorization | 鉴权方式： **JWT****方式** 详情参见[基于服务账号生成鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)。 **说明：** · 调用服务通知API接口必须使用**PS256**算法。 · 建议JWT令牌过期时间设置为3600秒，有效期内可以复用。 - Bearer后面拼接空格，再拼接获取的鉴权信息。 | Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** |

**Request Query**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| pubId | 是 | String | 服务号ID。长度范围[1, 64]。 **说明：** 登录服务号管理页面，在列表获取对应的服务号ID |

**请求示例**

```
// Request URL
GET "https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/applyId?pubId=your_pub_id"
 
// Request Header
Content-Type: application/json
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
```

**响应参数**

**Response Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| errorCode | 是 | Integer | 响应码，0表示成功。 |
| errorDesc | 是 | String | 响应码描述。 |
| materialIdInfo | 是 | Object | 素材ID信息对象，详见下文MaterialIdInfo类 |

**MaterialIdInfo**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| materialId | 是 | String | 文章ID，长度范围[1, 64]。用于后续新建服务号文章时传入。 |
| pubId | 否 | String | 服务号ID。长度范围[1, 64]。 |

**响应示例**

```
响应成功示例：
{
"errorCode": 0,
"errorDesc": "Success",
"materialIdInfo": {
"materialId": "M123456789",
"pubId": "your_pub_id"
}
}
响应失败示例：
{
"errorCode": 100001,
"errorDesc": "Invalid pubId"
}
```

**HTTP****响应码**

展开

| **HTTP****响应码** | **描述** | **解决方法** |
| --- | --- | --- |
| 200 | 成功。 | - |
| 400 | 参数错误。 | 请检查业务响应码并根据业务响应码进一步排查问题。 |
| 401 | 鉴权失败。 | 请检查HTTP头中Authorization参数。 |
| 404 | 找不到服务。 | 请检查请求URL是否正确。 |
| 500 | 服务内部错误。 | 请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 502 | 请求连接异常，常见于网络状况不稳定。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 503 | 流量控制。 | · 平均分配发送速度。 · 平均分布推送时间段，不要集中发送。 **说明：** 单日单项目最多10万次，流控100tps。 |
| 504 | 网关超时。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |

#### 2、文章资源上传

接口原型

**承载协议：** HTTPS POST

**接口方向：** 开发者服务器 -> HarmonyOS 开发者中心网关

**接口URL：** https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/resource/upload

**数据格式：** Content-Type: multipart/form-data

**说明**

**接口URL中的[projectId]** ：项目ID，获取方式见[接入前提](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/apis-0000002508827075#section1513755284912)。

**Request Header**

| **参数** | **取值描述** | **样例** |
| --- | --- | --- |
| Authorization | 鉴权方式： **JWT****方式** 详情参见[基于服务账号生成鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)。 **说明：** · 调用服务通知API接口必须使用**PS256**算法。 · 建议JWT令牌过期时间设置为3600秒，有效期内可以复用。 - Bearer后面拼接空格，再拼接获取的鉴权信息。 | Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** |

**Request Query**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| file | 是 | form-data | 文件类型，目前支持png,jpg,jpeg,gif，文件大小不超过2M |

**Request Query**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| pubId | 是 | String | 服务号ID。长度范围[1, 64]。 |
| materialId | 是 | String | 文章ID，长度范围[1, 64]。 通过文章ID申请接口获取的文章ID，注意需要与pubId对应。 |
| resourceType | 否 | Integer | 资源类型枚举值。0：文章内容资源，1：文章封面。 |

**请求示例**

```
// Request URL
POST "https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/resource/upload"
 
// Request Header
Content-Type: multipart/form-data
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****

// Request Query
pubId=your_pub_id
materialId=M123456789
resourceType=1

// Request form-data
file=<文件二进制内容>
```

**响应参数**

**Response Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| errorCode | 是 | String | 响应码。 |
| errorDesc | 是 | String | 响应码描述。 |
| resourceInfo | 是 | ResourceInfo | 请求标识。 |

**ResourceInfo**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| materialId | 是 | String | 文章ID，长度范围[1, 64]。用于后续新建服务号文章时传入。 |
| pubId | 是 | String | 服务号ID。长度范围[1, 64]。 |
| resourceId | 是 | String | 资源ID。 |
| fileId | 是 | String | 文件ID。 |
| accessUrl | 是 | String | 资源访问URL。后续创建服务号文章时对应文件字段传入该url。 |

**响应示例**

```
响应成功示例：
{
"errorCode": 0,
"errorDesc": "Success",
"resourceInfo": {
"pubId": "your_pub_id",
"materialId": "M123456789",
"resourceId": "R987654321",
"fileId": "F111222333",
"accessUrl": "https://resource.example.com/path/to/file"
}
}
响应失败示例：
{
"errorCode": 200002,
"errorDesc": "File format not supported"
}
```

**HTTP****响应码**

展开

| **HTTP****响应码** | **描述** | **解决方法** |
| --- | --- | --- |
| 200 | 成功。 | - |
| 400 | 参数错误。 | 请检查业务响应码并根据业务响应码进一步排查问题。 |
| 401 | 鉴权失败。 | 请检查HTTP头中Authorization参数。 |
| 404 | 找不到服务。 | 请检查请求URL是否正确。 |
| 500 | 服务内部错误。 | 请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 502 | 请求连接异常，常见于网络状况不稳定。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 503 | 流量控制。 | · 平均分配发送速度。 · 平均分布推送时间段，不要集中发送。 **说明：** 单日单项目最多10万次，流控100tps。 |
| 504 | 网关超时。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |

#### 3、文章审核提交

接口原型

**承载协议：** HTTPS POST

**接口方向：** 开发者服务器 -> HarmonyOS 开发者中心网关

**接口URL：** https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/submit

**数据格式：** Content-Type: application/json

**说明**

**接口URL中的[projectId]** ：项目ID，获取方式见[接入前提](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/apis-0000002508827075#section1513755284912)。

**Request Header**

| **参数** | **取值描述** | **样例** |
| --- | --- | --- |
| Authorization | 鉴权方式： **JWT****方式** 详情参见[基于服务账号生成鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)。 **说明：** · 调用服务通知API接口必须使用**PS256**算法。 · 建议JWT令牌过期时间设置为3600秒，有效期内可以复用。 - Bearer后面拼接空格，再拼接获取的鉴权信息。 | Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** |

**Request Query**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| pubId | 是 | String | 服务号ID。长度范围[1, 64]。 **说明：** 登录服务号管理页面，在列表获取对应的服务号ID |

**Request Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| materialId | 是 | String | 文章ID，长度范围[1, 64]。申请时获取的文章ID，需要与pubId对应。 |
| type | 是 | Integer | 文章类型，0：站内文章，1：站外文章 |
| title | 是 | String | 标题，长度范围[1, 64]。 |
| summary | 否 | String | 摘要，长度范围[1, 120]。 |
| author | 否 | String | 作者，长度范围[1, 16]。 |
| imgUrl | 是 | String | 封面图片URL，长度范围[1, 1024]。 取文件资源上传接口返回的accessUrl字段，图片比例21:9 |
| subImgUrl | 是 | String | 子封面图片URL，长度范围[1, 1024]。 取文件资源上传接口返回的accessUrl字段，图片比例1:1 |
| exploreImgUrl | 否 | String | 探索流封面图片URL，长度范围[1, 1024]，用于在探索流进行卡片展示。 取文件资源上传接口返回的accessUrl字段，图片比例3:4 |
| platformRecommend | 否 | Integer | 平台推荐标识，0：关闭，1：开启，当开启时，该文章内容有可能被推荐至负一屏探索页面，或其他推荐场景 |
| contentType | 否 | Integer | 内容分类，对内容进行分类，便于后续推荐，具体参考附录枚举。 |
| body | 否 | String | 文章内容的正文，带html标签形式的富文本内容。注意：部分标签可能不支持，img标签中的图片URL也需要通过文件上传接口获取才能正常导入。 |
| creationSource | 否 | Integer | 创作来源，0：默认，1：AI生成 为了让用户更全面地理解你的创作背景，如果内容中有借助AI生成的部分（含文字/图片/视频） |

```
请求示例
// Request URL
POST "https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/material/submit"
 
// Request Header
Content-Type: application/json
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
 
// Request Query
pubId=your_pub_id
 
// Request Body
{
"materialId": "M123456789",
"type": 0,
"title": "Test Material Title",
"summary": "This is a test material summary",
"author": "Test Author",
"imgUrl": "https://example.com/cover.jpg",
"subImgUrl": "https://example.com/sub_cover.jpg",
"body": "<html>Material content here</html>"
}
```

**响应参数**

**Response Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| errorCode | 是 | String | 响应码。 |
| errorDesc | 是 | String | 响应码描述。 |

**响应示例**

```
响应成功示例：
{
"errorCode": 0,
"errorDesc": "Success"
}
响应失败示例：
{
"errorCode": 300001,
"errorDesc": "Material not found"
}
```

**HTTP****响应码**

展开

| **HTTP****响应码** | **描述** | **解决方法** |
| --- | --- | --- |
| 200 | 成功。 | - |
| 400 | 参数错误。 | 请检查业务响应码并根据业务响应码进一步排查问题。 |
| 401 | 鉴权失败。 | 请检查HTTP头中Authorization参数。 |
| 404 | 找不到服务。 | 请检查请求URL是否正确。 |
| 500 | 服务内部错误。 | 请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 502 | 请求连接异常，常见于网络状况不稳定。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 503 | 流量控制。 | · 平均分配发送速度。 · 平均分布推送时间段，不要集中发送。 **说明：** 单日单项目最多10万次，流控100tps。 |
| 504 | 网关超时。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |

#### 4、新建文章发布

接口原型

**承载协议：** HTTPS POST

**接口方向：** 开发者服务器 -> HarmonyOS 开发者中心网关

**接口URL：** https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/msg/create

**数据格式：** Content-Type: application/json

**说明**

**接口URL中的[projectId]** ：项目ID，获取方式见[接入前提](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/apis-0000002508827075#section1513755284912)。

**Request Header**

| **参数** | **取值描述** | **样例** |
| --- | --- | --- |
| Authorization | 鉴权方式： **JWT****方式** 详情参见[基于服务账号生成鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)。 **说明：** · 调用服务通知API接口必须使用**PS256**算法。 · 建议JWT令牌过期时间设置为3600秒，有效期内可以复用。 - Bearer后面拼接空格，再拼接获取的鉴权信息。 | Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** |

**Request Query**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| pubId | 是 | String | 服务号ID。长度范围[1, 64]。 **说明：** 登录服务号管理页面，在列表获取对应的服务号ID |

**Request Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| materialId | 是 | String | 文章ID，长度范围[1, 64]。申请时获取的文章ID，需要与pubId对应。 |
| subMaterials | 否 | List<String> | 子文章ID列表，最多5个，每个长度范围[1, 64]。发布文章为组合文章场景下使用。 |
| delay | 是 | String | 是否延时发送。0：立即发送，1：延时发送。 |
| effectiveTime | 否 | String | 延时发送时间，时间戳格式（13位时间戳），仅当delay=1时有效。 |

**请求示例**

```
// Request URL
POST "https://connect-api.cloud.huawei.com/api/business-touch/v1/pub/msg/create"
 
// Request Header
Content-Type: application/json
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
 
// Request Query
pubId=your_pub_id
 
// Request Body
{
"materialId": "M123456789",
"subMaterials": ["M111111111", "M222222222"],
"delay": 0,
"effectiveTime": ""
}
```

**响应参数**

**Response Body**

| **参数** | **是否必选** | **参数类型** | **描述** |
| --- | --- | --- | --- |
| errorCode | 是 | String | 响应码。 |
| errorDesc | 是 | String | 响应码描述。 |

**响应示例**

```
响应成功示例：
{
"errorCode": 0,
"errorDesc": "Success"
}
响应失败示例：
{
"errorCode": 300001,
"errorDesc": "Material not found"
}
```

**HTTP****响应码**

展开

| **HTTP****响应码** | **描述** | **解决方法** |
| --- | --- | --- |
| 200 | 成功。 | - |
| 400 | 参数错误。 | 请检查业务响应码并根据业务响应码进一步排查问题。 |
| 401 | 鉴权失败。 | 请检查HTTP头中Authorization参数。 |
| 404 | 找不到服务。 | 请检查请求URL是否正确。 |
| 500 | 服务内部错误。 | 请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 502 | 请求连接异常，常见于网络状况不稳定。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
| 503 | 流量控制。 | · 平均分配发送速度。 · 平均分布推送时间段，不要集中发送。 **说明：** 单日单项目最多10万次，流控100tps。 |
| 504 | 网关超时。 | 建议稍后重试，或通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题。 |
