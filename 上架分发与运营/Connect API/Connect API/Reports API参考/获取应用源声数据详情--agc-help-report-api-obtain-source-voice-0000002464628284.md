---
title: "获取应用源声数据详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-obtain-source-voice-0000002464628284
fileName: agc-help-report-api-obtain-source-voice-0000002464628284
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-10-09 13:46:46"
---
# 获取应用源声数据详情

#### 功能介绍

获取HarmonyOS应用/元服务源声数据的详细内容。

如果接口调用者是普通开发者，则接口调用者的角色：账号持有者、国内管理员、App管理员、国内运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/report/harmony-report/v1/harmony/voc-report/*{appId}* |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID。 |
| Authorization | M | String | 认证信息。 格式：Authorization: Bearer *${access_token}* |
| appId | M | String(32) | 应用ID。 获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

请参见[API客户端方式获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)获取**客户端ID**和**access_token**。

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| startTime | M | String | 查询开始时间。 UTC时间。 格式：*YYYYMMDD* **startTime**和**endTime**之间不超过180天。 |
| endTime | M | String | 查询结束时间。 UTC时间。 格式：*YYYYMMDD* **startTime**和**endTime**之间不超过180天。 |
| pageNum | O | Integer | 查询页数。 默认不需要分页。 |
| pageSize | O | Integer | 查询返回的条数。 默认值：500 |

#### 请求示例

```
GET /api/report/harmony-report/v1/harmony/voc-report/1*****71?startTime=20251009&endTime=20251015
Host: connect-api.cloud.huawei.com
client_id: 41*****7168
Authorization: Bearer ******
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-connectret-0000002273219845) | 包含返回码及描述信息的结果。 |
| detail | O | List<[vocReportData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-vocreportdata-0000002497658249)> | 应用源声数据详细。 |
| pageNum | O | Integer(32) | 查询出的页数。 |
| pageSize | O | Integer(32) | 查询返回的条数。 |
| total | O | Integer(32) | 查询时间范围内应用源声数据的总条数。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "detail": [
    {
      "date": "20251009",
      "appVersion": "1.0.0",
      "osVersion": "5.0.1.100",
      "source": "应用市场评论",
      "prodName": "MATE 60",
      "secondType": "应用BUG",
      "typeDesc": "登录异常",
      "brief": "问题源声详细内容"
    }
  ],
  "pageSize": 500,
  "total": 1
}
```
