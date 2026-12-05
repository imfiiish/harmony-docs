---
title: "获取HarmonyOS应用或元服务报表的指标数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-obtain-measures-data-0000002467612601
fileName: agc-help-report-api-obtain-measures-data-0000002467612601
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考"
updated: "2026-10-09 13:46:46"
---
# 获取HarmonyOS应用或元服务报表的指标数据

#### 功能介绍

获取HarmonyOS应用下载安装、用户分析、留存分析报表或者元服务分发分析报表的指标数据。

如果接口调用者是普通开发者，则接口调用者的角色：账号持有者、国内管理员、App管理员、国内运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/report/harmony-report/v1/harmony/analyticsReport/*{appId}* |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID。 |
| Authorization | M | String | 认证信息。 格式：Authorization: Bearer *${access_token}* |
| appId | M | String(32) | 应用ID。 获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |

请参见[API客户端方式获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)获取**客户端ID**和**access_token**。

#### Body

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| measures | M | List<String> | 指标集合，多个使用,号分隔。 取值范围及具体含义请参见[measures指标说明](#ZH-CN_TOPIC_0000002718928636__p917714401315)。 |
| startTime | M | String | 查询开始时间。 UTC时间格式：yyyy-MM-ddTHH:mm:ss，例如“2015-01-01T00:00:00”。 **startTime**和**endTime**之间不超过180天。 |
| endTime | M | String | 查询结束时间。 UTC时间格式：yyyy-MM-ddTHH:mm:ss，例如“2015-01-01T23:59:59”。 **startTime**和**endTime**之间不超过180天。 |
| frequency | O | String | 基于日期维度查询，取值范围： day：按天查询 week：按周查询 month：按月查询 |
| chainStartTime | M | String | 对比上周期数据的周期开始时间。 UTC时间格式：yyyy-MM-ddTHH:mm:ss，例如“2015-01-01T00:00:00”。 |
| chainEndTime | M | String | 对比上周期数据的周期结束时间。 UTC时间格式：yyyy-MM-ddTHH:mm:ss，例如“2015-01-01T23:59:59”。 |
| order | O | String | 排序字段（目前仅支持day）及排序方式（升序，降序）。当需要按某个指标排序时，直接将指标名传入即可。 取值范围： day：按日期升序 day desc：按日期降序 |
| group | O | String | 分组字段，多个使用,号分隔。 取值范围： country_code：按国家码分组 province：按省份分组 city：按城市分组 app_version：按应用版本分组 device_prod_sprdname：按设备型号的名称分组 |
| filterCondition | O | List<String> | 过滤器，取值范围： countryId：按国家过滤 appVersion：按应用版本过滤 deviceName：按机型过滤 如果不传，默认无过滤器。 |
| filterConditionValue | O | List<String> | 过滤器对应的值。 如果过滤器为countryId，此参数的取值为国家码的字符串数组，例如“CN, AL, AD, AT”。具体国家码列表参考[国家码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-countrycode-0000002236201362)。传入“all”表示查询全球，“all”不区分大小写。 如果过滤器为appVersion，此参数的取值为应用版本，多个版本以英文逗号分隔，如：“1.0.0,2.0.0”。“all”表示查询所有应用版本，“all”不区分大小写。 如果过滤器为deviceName，此参数的取值为设备型号的名称，如： “Mate30Pro-5G版”、“P40-lite”、“P30-Pro”、“P40-lite-5G”、“nova7-SE”、“nova7_SE_5G乐活版”、“nova6-5G版”、“mate20”。 |
| limit | O | Integer(32) | 限制返回的条数。 默认为空，不限制返回条数。然而受平台限制，数据可能返回不全。 |

**measures指标说明**

| 指标所在报表 | 指标取值 | 指标说明 |
| --- | --- | --- |
| 元服务分发分析报表 | clickCnt | 卡片启动次数 |
| clickDeviceCnt | 卡片启动设备数 |  |
| startCnt | 整体启动次数 |  |
| startDeviceCnt | 整体启动设备数 |  |
| addCnt | 加桌次数 |  |
| addDeviceCnt | 加桌设备数 |  |
| deleteCnt | 移除桌面次数 |  |
| deleteDeviceCnt | 移除桌面设备数 |  |
| HarmonyOS应用下载安装报表 | effectiveExposure | 有效曝光次数 |
| iconExposureClickCnt | 点击次数 |  |
| effectiveExposureClickRate | 有效曝光点击率 |  |
| detailPageConversion | 详情页访问次数 |  |
| downCnt | 总下载成功次数 |  |
| newDownload | 新下载成功次数 |  |
| updateDownload | 更新下载成功次数 |  |
| detailPageConversionRate | 详情页转化率 |  |
| installSuccessCnt | 安装成功次数 |  |
| newInstallSuccessCnt | 新安装成功次数 |  |
| installSuccessRate | 新安装成功次数 |  |
| uninstallCnt | 卸载次数 |  |
| HarmonyOS应用/元服务用户分析报表 | sumUser | 累计用户数 |
| newUser | 新增用户数 |  |
| newSumRatio | 新增用户数占比（累计用户数） |  |
| activeUser | 活跃用户数 |  |
| activeUserRatio | 活跃率 |  |
| newActiveRatio | 新增用户数占比（活跃用户） |  |
| lossUser | 流失用户数 |  |
| lossUserRatio | 流失率 |  |
| installedDeviceCnt | 存量安装设备数 |  |
| sumDevice | 累计设备数 |  |
| newDevice | 新增设备数 |  |
| newSumDeviceRatio | 新增设备数占比（累计设备数） |  |
| activeDevice | 活跃设备数 |  |
| activeDeviceRatio | 活跃率 |  |
| newActiveDeviceRatio | 新增设备数占比（活跃设备） |  |
| lossDevice | 流失设备数 |  |
| lossDeviceRatio | 流失率 |  |
| HarmonyOS应用/元服务用户留存分析报表 | newUserOneDayRetain | 新增用户数1天留存 |
| newUserOneDayRetainRate | 新增用户数1天留存率 |  |
| newUserTwoDayRetain | 新增用户数2天留存 |  |
| newUserTwoDayRetainRate | 新增用户数2天留存率 |  |
| newUserThreeDayRetain | 新增用户数3天留存 |  |
| newUserThreeDayRetainRate | 新增用户数3天留存率 |  |
| newUserFourDayRetain | 新增用户数4天留存 |  |
| newUserFourDayRetainRate | 新增用户数4天留存率 |  |
| newUserFiveDayRetain | 新增用户数5天留存 |  |
| newUserFiveDayRetainRate | 新增用户数5天留存率 |  |
| newUserSixDayRetain | 新增用户数6天留存 |  |
| newUserSixDayRetainRate | 新增用户数6天留存率 |  |
| newUserSevenDayRetain | 新增用户数7天留存 |  |
| newUserSevenDayRetainRate | 新增用户数7天留存率 |  |
| newUserFourteenDayRetain | 新增用户数14天留存 |  |
| newUserFourteenDayRetainRate | 新增用户数14天留存率 |  |
| newUserThirtyDayRetain | 新增用户数30天留存 |  |
| newUserThirtyDayRetainRate | 新增用户数30天留存率 |  |
| newDeviceOneDayRetain | 新增设备数1天留存 |  |
| newDeviceOneDayRetainRate | 新增设备数1天留存率 |  |
| newDeviceTwoDayRetain | 新增设备数2天留存 |  |
| newDeviceTwoDayRetainRate | 新增设备数2天留存率 |  |
| newDeviceThreeDayRetain | 新增设备数3天留存 |  |
| newDeviceThreeDayRetainRate | 新增设备数3天留存率 |  |
| newDeviceFourDayRetain | 新增设备数4天留存 |  |
| newDeviceFourDayRetainRate | 新增设备数4天留存率 |  |
| newDeviceFiveDayRetain | 新增设备数5天留存 |  |
| newDeviceFiveDayRetainRate | 新增设备数5天留存率 |  |
| newDeviceSixDayRetain | 新增设备数6天留存 |  |
| newDeviceSixDayRetainRate | 新增设备数6天留存率 |  |
| newDeviceSevenDayRetain | 新增设备数7天留存 |  |
| newDeviceSevenDayRetainRate | 新增设备数7天留存率 |  |
| newDeviceFourteenDayRetain | 新增设备数14天留存 |  |
| newDeviceFourteenDayRetainRate | 新增设备数14天留存率 |  |
| newDeviceThirtyDayRetain | 新增设备数30天留存 |  |
| newDeviceThirtyDayRetainRate | 新增设备数30天留存率 |  |
| activeUserOneDayRetain | 活跃用户数1天留存 |  |
| activeUserOneDayRetainRate | 活跃用户数1天留存率 |  |
| activeUserTwoDayRetain | 活跃用户数2天留存 |  |
| activeUserTwoDayRetainRate | 活跃用户数2天留存率 |  |
| activeUserThreeDayRetain | 活跃用户数3天留存 |  |
| activeUserThreeDayRetainRate | 活跃用户数3天留存率 |  |
| activeUserFourDayRetain | 活跃用户数4天留存 |  |
| activeUserFourDayRetainRate | 活跃用户数4天留存率 |  |
| activeUserFiveDayRetain | 活跃用户数5天留存 |  |
| activeUserFiveDayRetainRate | 活跃用户数5天留存率 |  |
| activeUserSixDayRetain | 活跃用户数6天留存 |  |
| activeUserSixDayRetainRate | 活跃用户数6天留存率 |  |
| activeUserSevenDayRetain | 活跃用户数7天留存 |  |
| activeUserSevenDayRetainRate | 活跃用户数7天留存率 |  |
| activeUserFourteenDayRetain | 活跃用户数14天留存 |  |
| activeUserFourteenDayRetainRate | 活跃用户数14天留存率 |  |
| activeUserThirtyDayRetain | 活跃用户数30天留存 |  |
| activeUserThirtyDayRetainRate | 活跃用户数30天留存率 |  |
| activeDeviceOneDayRetain | 活跃设备数1天留存 |  |
| activeDeviceOneDayRetainRate | 活跃设备数1天留存率 |  |
| activeDeviceTwoDayRetain | 活跃设备数2天留存 |  |
| activeDeviceTwoDayRetainRate | 活跃设备数2天留存率 |  |
| activeDeviceThreeDayRetain | 活跃设备数3天留存 |  |
| activeDeviceThreeDayRetainRate | 活跃设备数3天留存率 |  |
| activeDeviceFourDayRetain | 活跃设备数4天留存 |  |
| activeDeviceFourDayRetainRate | 活跃设备数4天留存率 |  |
| activeDeviceFiveDayRetain | 活跃设备数5天留存 |  |
| activeDeviceFiveDayRetainRate | 活跃设备数5天留存率 |  |
| activeDeviceSixDayRetain | 活跃设备数6天留存 |  |
| activeDeviceSixDayRetainRate | 活跃设备数6天留存率 |  |
| activeDeviceSevenDayRetain | 活跃设备数7天留存 |  |
| activeDeviceSevenDayRetainRate | 活跃设备数7天留存率 |  |
| activeDeviceFourteenDayRetain | 活跃设备数14天留存 |  |
| activeDeviceFourteenDayRetainRate | 活跃设备数14天留存率 |  |
| activeDeviceThirtyDayRetain | 活跃设备数30天留存 |  |
| activeDeviceThirtyDayRetainRate | 活跃设备数30天留存率 |  |

#### 请求示例

```
POST /api/report/harmony-report/v1/harmony/analyticsReport/1*****71
Host: connect-api.cloud.huawei.com
client_id: 41*****7168
Authorization: Bearer ******
{
  "measures": [
    "clickCnt"
  ],
  "startTime": "2025-08-29T00:00:00",
  "endTime": "2025-08-29T23:59:59",
  "frequency": "day",
  "chainStartTime": "2025-08-28T00:00:00",
  "chainEndTime": "2025-08-28T23:59:59",
  "order": "day",
  "group": "app_version",
  "filterCondition": [
    "countryId"
  ],
  "filterConditionValue": [
    "all"
  ],
  "limit": 50000
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | List<[ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-connectret-0000002273219845)> | 包含返回码及描述信息的结果。 |
| results | O | List<[analyticsReportData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-analyticsreportdata-0000002434328984)> | 指标数据基于各个分组字段的查询结果。 |
| size | O | Integer(32) | results查询结果的数组长度。 |
| total | O | List<[analyticsReportData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-analyticsreportdata-0000002434328984)> | 指标数据基于日期维度的查询汇总结果。 |

#### 响应示例

```
{
    "ret": [
        {
            "code": 0,
            "msg": "success"
        }
    ],
    "results": [
        {
            "group": {
                "app_version": "3.0.0"
            },
            "detail": [
                {
                    "value": "1",
                    "dateTime": "2025-08-29T00:00:00+08:00",
                    "timestamp": "1756396800000"
                }
            ],
            "total": "1",
            "measure": "clickCnt",
            "chainTotal": "0"
        },
        {
            "group": {
                "app_version": "5.0.0"
            },
            "detail": [],
            "total": "0",
            "measure": "clickCnt",
            "chainTotal": "1",
            "chainChange": "-1.0"
        }
    ],
    "size": 2,
    "total": [
        {
            "group": {
                "frequency": "day"
            },
            "detail": [
                {
                    "value": "1",
                    "dateTime": "2025-08-29T00:00:00+08:00",
                    "timestamp": "1756396800000"
                }
            ],
            "total": "1",
            "measure": "clickCnt",
            "chainTotal": "1",
            "chainChange": "0.0"
        }
    ]
}
```
