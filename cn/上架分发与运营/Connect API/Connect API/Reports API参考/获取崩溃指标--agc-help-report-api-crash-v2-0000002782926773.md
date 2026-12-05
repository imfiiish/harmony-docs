---
title: "获取崩溃指标"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-crash-v2-0000002782926773
fileName: agc-help-report-api-crash-v2-0000002782926773
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-10-22 03:34:06"
---
# 获取崩溃指标

#### 功能介绍

功能同[获取Crash指标](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-crash-0000002343738625)接口，新增接口返回格式与原接口不同，为指标趋势，推荐使用该接口。

按应用包名+版本+时间范围查询崩溃指标（崩溃次数、启动次数、崩溃率），返回时间序列数据。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/apm/apm/openapi/v2/app/crash/series/query/ |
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

#### 请求体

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
        "fingerprints": [
            "fp_001"
        ],
        "crashType": [
            "CPP_CRASH",
            "JS_ERROR"
        ]
    }
}
```

| **字段** | 必选(M)/可选(O) | **类型** | **参数说明** |
| --- | --- | --- | --- |
| startTime | M | Long | 查询起始时间，毫秒时间戳 |
| endTime | M | Long | 查询结束时间，毫秒时间戳 |
| granularity | M | String | 粒度 ["day", "hour"], 按天/小时展示指标 |
| filters | M | [CrashFilters](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-crashfilters-0000002755131820) | 维度过滤条件 |

#### 响应参数

```
{
    "reason": "OK",
    "message": "success",
    "data": {
        "series": [
            {
                "series": "2026-05-22T00:00:00",
                "count": 123,
                "startCount": 10000,
                "countRate": 0.0123
            },
            {
                "series": "2026-05-22T01:00:00",
                "count": 100,
                "startCount": 9500,
                "countRate": 0.0105
            }
        ]
    }
}
```

响应体 (200):

| **字段** | **类型** | **说明** |
| --- | --- | --- |
| reason | String | 结果码，默认"OK" |
| message | String | 结果消息 |
| data.series | [SeriesItem[]](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-seriesitem-0000002784770751) | 时间序列数据列表 |

#### 错误码

| **HTTP 状态码** | 错误原因 | **触发条件** |
| --- | --- | --- |
| 400 | invalid_param | 缺少必填请求参数/startTime或endTime为空/缺少x-app-id或x-package-name请求头/crashType非法值 |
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
