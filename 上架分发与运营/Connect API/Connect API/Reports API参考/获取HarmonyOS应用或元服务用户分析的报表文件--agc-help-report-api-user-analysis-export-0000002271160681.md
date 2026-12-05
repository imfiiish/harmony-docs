---
title: "获取HarmonyOS应用或元服务用户分析的报表文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-user-analysis-export-0000002271160681
fileName: agc-help-report-api-user-analysis-export-0000002271160681
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-10-09 13:46:46"
---
# 获取HarmonyOS应用或元服务用户分析的报表文件

#### 功能介绍

获取HarmonyOS应用或元服务用户分析报表数据的CSV或者Excel文件地址。

如果接口调用者是普通开发者，则接口调用者的角色：账号持有者、国内管理员、App管理员、国内运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/report/harmony-report/v1/harmony/userAnalysisExport/*{appId}* |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212)中获取的鉴权令牌。 |
| appId | M | String(32) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |
| appId | M | String(32) | 应用ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| startTime | M | String | 查询开始时间。 UTC时间。 格式：*YYYYMMDD* **startTime**和**endTime**之间不超过180天。 |
| endTime | M | String | 查询结束时间。 UTC时间。 格式：*YYYYMMDD* **startTime**和**endTime**之间不超过180天。 |
| timeType | O | String | 基于时间类型查询，取值范围： day：按天查询 week：按周查询 month：按月查询 |
| userDimension | M | String | 基于账号或设备维度查询，取值范围： account：账号 device：设备 |
| language | M | String | 查询语言。 报表title会根据不同语言来展现。 只支持简体中文（zh-CN）, 美式英文（en-US），俄文（ru-RU）。 |
| filterCondition | O | List<String> | 过滤器，取值范围： countryId：按国家过滤 appVersion：按应用版本过滤 province：按省份过滤 city：按城市过滤 deviceName：按机型过滤 如果不传，默认无过滤器。 支持**countryId**、**appVersion**、**province**、**city**和**deviceName**同时使用，URL示例：&filterCondition=countryId&filterCondition=appVersion&filterCondition=province&filterCondition=city&filterCondition=deviceName |
| filterConditionValue | O | List<String> | 过滤器对应的值。 如果过滤器为countryId，此参数的取值为国家码的字符串数组，例如“CN, AL, AD, AT”。具体国家码列表参考[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。传入“all”表示查询全球，“all”不区分大小写。 如果过滤器为appVersion，此参数的取值为应用版本，多个版本以英文逗号分隔，如：“1.0.0,2.0.0”。“all”表示查询所有应用版本，“all”不区分大小写。 如果过滤器为province，此参数的取值为省份，例如“上海市, 江苏省, 浙江省”。 如果过滤器为city，此参数的取值为城市，例如“上海市, 南京市, 杭州市”。 如果过滤器为deviceName，此参数的取值为设备型号的名称，如： “Mate30Pro-5G版”、“P40-lite”、“P30-Pro”、“P40-lite-5G”、“nova7-SE”、“nova7_SE_5G乐活版”、“nova6-5G版”、“mate20”。 如果传入多个过滤器，使用多个filterConditionValue表示，顺序必须与filterCondition中过滤器的顺序一致。URL示例： &filterConditionValue=CN&filterConditionValue=1.0.0&filterConditionValue=江苏省&filterConditionValue=南京市&filterConditionValue=mate20 |
| groupBy | O | String | 数据统计的分组信息，支持按如下依据分组。取值范围： date：按日期分组 countryId：按国家分组 appVersion：按应用版本分组 deviceName：按机型分组 默认值：date。 |
| exportType | O | String | 导出文件类型。 取值范围： CSV：导出CSV文件格式 EXCEL：导出Excel文件格式 默认值：CSV。 |

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| fileURL | M | String | 导出CSV或Excel文件的路径。 报表文件中字段语言由**language**参数指定，首个字段为**groupBy**参数中指定的数据统计分组类型。 文件中包含的字段说明请参见[HarmonyOS应用或元服务用户分析的报表数据说明](#ZH-CN_TOPIC_0000002718928894__zh-cn_topic_0000002037846253_zh-cn_topic_0000001058592408_p15988194114418)。 |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-connectret-0000002273219845) | 包含返回码及描述信息的结果。 |

**HarmonyOS应用或元服务用户分析的报表数据说明**

| 指标类别 | 字段名 | 字段含义 |
| --- | --- | --- |
| 通用 | 日期 | 数据统计日期。 |
| 通用 | 应用版本 | 数据统计按应用版本进行分组。 |
| 通用 | 国家/地区 | 数据统计按国家或地区进行分组。 |
| 通用 | 机型 | 数据统计按机型进行分组。 |
| 账号维度 | 累计用户数 | 截止当日累计用户数。每个用户只会被记录一次，以当次的访问版本为准。 |
| 账号维度 | 新增用户数 | 访问应用或元服务的去重新增用户数。每个用户只会被记录一次，以初次的访问版本为准。 |
| 账号维度 | 新增用户数占比（累计用户数） | 统计日新用户数/统计日累计用户数。 |
| 账号维度 | 活跃用户数 | 统计日当日，访问应用或元服务的去重用户数。 |
| 账号维度 | 活跃率 | 统计日活跃用户数/统计日累计用户数。 |
| 账号维度 | 新增用户数占比（活跃用户） | 统计日新增用户数/统计日活跃用户数。 |
| 账号维度 | 流失用户数 | 统计日当日，过去3个月内未使用过应用或元服务，但过去一年内使用过应用或元服务的用户。 |
| 账号维度 | 流失率 | 统计日流失用户数/统计日累计用户数。 |
| 设备维度 | 累计设备数 | 从统计起始时间到当前时间点，所有访问应用或元服务的去重设备数。 |
| 设备维度 | 新增设备数 | 统计日当日，访问应用或元服务的去重新增设备数。 |
| 设备维度 | 新增设备数占比（累计设备数） | 统计日新设备数/统计日累计设备数。 |
| 设备维度 | 活跃设备数 | 统计日当日，访问应用或元服务的去重设备数。 |
| 设备维度 | 活跃率 | 统计日活跃设备数/统计日累计设备数。 |
| 设备维度 | 新增设备数占比（活跃设备） | 统计日新增设备数/统计日活跃设备数。 |
| 设备维度 | 流失设备数 | 统计日当日，过去3个月内未使用过应用或元服务，但过去一年内使用过应用或元服务的设备。 |
| 设备维度 | 流失率 | 统计日流失设备数/统计日累计设备数。 |
