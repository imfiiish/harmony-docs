---
title: "获取对账结算数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/reconciliation-data-0000002348239424
fileName: reconciliation-data-0000002348239424
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 数字商品及联运服务 > 数字商品 > 开发者指导文档 > 技术操作指南"
updated: "2026-10-16 01:26:20"
---
# 获取对账结算数据

#### 功能介绍

此接口用于开发者查询和获取对账结算数据。

#### 接口原型

|  |  |
| --- | --- |
| **承载协议** | HTTPS POST |
| **接口方向** | 开发者服务器->华为数字商品服务器 |
| **接口URL** | https://connect-api.cloud.huawei.com/api/apdoms/v1/open-api/finance-report/list |
| **数据格式** | 请求消息：Content-Type: application/json;charset=UTF-8 响应消息：Content-Type: application/json;charset=UTF-8 |

#### 请求参数

**Request Header**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| Content-Type | 是 | String | 取值为：application/json;charset=UTF-8 |
| Authorization | 是 | String | 认证信息，使用JWT进行鉴权，具体请参见[Authorization说明。](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/open-platform-service-account-0000001053509221) |

JWT生成服务账号鉴权令牌前提条件：

在开发者联盟创建并下载开发者级凭证。

1、点击“凭证>开发者级凭证>创建凭证”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/cvRIyDCuRUGXkKNJaaDDXQ/zh-cn_image_0000002382871757.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=025AD691042EA65D16A8CABE71DEDFE6830224764F4D464E278248DDBBD2230C)

2、创建服务账号密钥：操作类型选择“新建服务账号”，角色选择“财务”；点击“生成公钥”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/ZdljSY7vTImVGJ_STSiP8Q/zh-cn_image_0000002349191712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD582FB884B406134E13B9E581A8DF0C49E223E4F7304F754BD77014E567B4EF)

3、点击“创建并下载JSON”，完成“开发者级凭证”创建。

如果不点击生成公私钥，则下载的JSON里面没有私钥信息。私钥信息需妥善保存。

**Request Body**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| timeRange | 是 | Object | 查询的时间范围，结算周期（一般为月度或合同单独约定）需要完整地包含在此时间范围内才会返回对应的结算数据。例如时间范围为start=2025-01-22，end=2025-06-22，则返回2、3、4、5月份账期的数据。 |

**timeRange**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| start | 是 | String | 开始时间，格式为YYYY-MM-DD |
| end | 是 | String | 结束时间，格式为YYYY-MM-DD |

#### 请求示例

```
POST https://connect-api.cloud.huawei.com/api/apdoms/v1/open-api/finance-report/list
Content-Type: application/json;charset=UTF-8
Authorization：Bearer ***.***.***
Accept: application/json
{
"timeRange": {
"start": "2025-01-22",
"end": "2025-06-22"
}
}
```

#### 响应参数

**Response Header**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| Content-Type | 是 | String | 取值为：application/json;charset=UTF-8 |

**Response Body**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| rtnCode | 是 | Integer | 错误码 |
| rtnDesc | 是 | String | 错误描述 |
| financeReports | 是 | List<FinanceReportItem> | 财务报告数据 |

**FinanceReportItem**

| 参数 | 是否必选 | 参数类型 | 描述 |
| --- | --- | --- | --- |
| startDate |  | String | 账期开始时间，格式为YYYY-MM-DD |
| endDate |  | String | 账期结束时间，格式为YYYY-MM-DD |
| totalAmount |  | Number | 账期内商户实收金额，例：12345.67 |
| settleCurrency |  | String | 结算币种，例：CNY |
| reconciliationUrl |  | String | 对账明细文件下载URL |
| settlementFileUrl |  | String | 结算单文件下载URL |

#### 响应示例

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
"rtnCode": 0,
"rtnDesc": " Operation success ",
"financeReports": [
{
"startDate": " 2025-05-01",
"endDate": " 2025-05-31",
"totalAmount": 1941.6,
"settleCurrency": " CNY ",
"reconciliationUrl": " https://nsp-**********",
"settlementFileUrl": " https://nsp-**********"
}
]
}
```

#### 响应码

| 响应码 | 错误码 | 描述 |
| --- | --- | --- |
| 200 | 0 | 接口成功 |
| 200 | 1612648968 | 查询时间范围超过365天异常 |
| 200 | 1612648969 | 开始时间晚于结束时间异常 |
| 200 | -1 | 接口内部异常 |
| 403 | -- | 接口鉴权不通过 |
