---
title: "获取泄漏指标"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-leak-0000002782758665
fileName: agc-help-report-api-leak-0000002782758665
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-10-22 03:34:06"
---
# 获取泄漏指标

#### 功能介绍

按应用包名+版本+时间范围查询资源泄露指标（泄露次数、启动次数、泄露率），返回时间序列数据。

#### 接口原型

|  |  |
| --- | --- |
| **承载协议** | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/apm/apm/openapi/v2/app/leak/series/query/ |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

本接口支持仅支持API客户端方式，请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

#### Header

| **名称** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| x-app-id | M | String | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| x-package-name | M | String | 应用包名 |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| productId | M | String | 项目ID |

#### Body

```
{
    "startTime": 1747939200000,
    "endTime": 1748025600000,
    "granularity": "day",
    "filters": {
        "appVersions": [
            "1.0.0"
        ],
        "osVersions": [
            "HarmonyOS 5.0"
        ],
        "deviceNames": [
            "Mate60 Pro"
        ],
        "faultTypes": [
            "MEMORY_LEAK",
            "THREAD_LEAK",
            "FD_LEAK"
        ]
    }
}
```

| **字段** | 必选(M)/可选(O) | **类型** | **说明** |
| --- | --- | --- | --- |
| startTime | M | Long | 查询起始时间，毫秒时间戳 |
| endTime | M | Long | 查询结束时间，毫秒时间戳 |
| granularity | M | String | 粒度 ["day", "hour"], 按天/小时展示指标 |
| filters | M | [LeakFilters](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-leakfilters-0000002784850563) | 维度过滤条件 |

#### 响应参数

```
{
    "reason": "OK",
    "message": "success",
    "data": {
        "series": [
            {
                "series": "2026-05-22T00:00:00",
                "count": 20,
                "startCount": 10000,
                "countRate": 0.002
            },
            {
                "series": "2026-05-22T01:00:00",
                "count": 15,
                "startCount": 9500,
                "countRate": 0.0016
            }
        ]
    }
}
```

| **字段** | **类型** | **说明** |
| --- | --- | --- |
| reason | String | 结果码，默认"OK" |
| message | String | 结果消息 |
| data.series | SeriesItem[] | 时间序列数据列表 |
| data.series[].series | String | 时间点，格式 yyyy-MM-ddTHH:mm:ss |
| data.series[].count | Long | 泄露次数 |
| data.series[].startCount | Long | 启动次数 |
| data.series[].countRate | Double | 泄露率（count/startCount） |

#### 错误码

| **HTTP 状态码** | **原因** | **触发条件** |
| --- | --- | --- |
| 400 | invalid_param | 缺少必填请求参数/startTime或endTime为空/缺少x-app-id或x-package-name请求头 |
| 401 | unauthorized | AkSk认证签名错误/请求时间戳超过10分钟 |
| 429 | rate_limited | OLC限流触发 |
| 500 | internal_error | ClickHouse查询异常 |

错误响应样例：

```
{
    "reason": "invalid_param",
    "message": "请求参数校验失败"
}
```
