---
title: "查询隐私政策协议列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-query-privacy-agreement-0000002328924925
fileName: agc-help-publish-api-query-privacy-agreement-0000002328924925
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考"
updated: "2026-10-09 13:46:51"
---
# 查询隐私政策协议列表

#### 功能介绍

此接口用于查询HarmonyOS应用/元服务的隐私政策协议信息。

接口调用者的角色：账号持有者、管理员、APP管理员、运营。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v2/agreement/list |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，二者区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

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

#### Body

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| agreementIdList | O | List<String(64)> | 隐私政策协议ID。 数组长度为1~1000。 |
| name | M | String(100) | 隐私政策协议名称。 使用模糊查询方式。 |
| status | O | Integer(32) | 隐私政策协议状态。 取值范围： 1：草稿 2：已完成 3：已删除 不传值：默认查未删除的记录 |
| type | O | Integer(32) | 协议类型。 取值范围： 1：隐私政策协议 |
| fromRecCount | O | Integer(32) | 起始页数。 默认值：1 |
| maxReqCount | O | Integer | 每页返回条数。 取值范围：[1,100] 默认值：30 |

#### 请求示例

```
POST /api/publish/v2/agreement/list HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
appId: 1******57
{
  "agreementIdList": [
    ""
  ],
  "name": "应用的隐私政策协议示例",
  "status": 1,
  "type": 1,
  "fromRecCount": 1,
  "maxReqCount": 30
}
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-connectret-0000002271160589) | 包含返回码及描述信息的结果。 |
| totalCount | O | Integer | 隐私政策协议总数量。 |
| agreements | O | List<[Agreement](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-agreement-privacy-0000002295005286)> | 隐私政策协议信息列表。 |

#### 响应示例

#### HarmonyOS应用

```
{
    "ret": {
        "code": 0,
        "msg": "success."
    },
    "totalCount": 1,
    "agreements": [
        {
            "id": "14******92",
            "templateId": "10******36",
            "templateType": 2,
            "type": 1,
            "agreementInfos": [
                {
                    "lang": "zh",
                    "baseInfo": {
                        "name": "应用的隐私政策协议示例",
                        "appName": "应用名称",
                        "companyName": "公司名称",
                        "briefDesc": "产品说明",
                        "effectiveTime": 1719216501000
                    },
                    "personalInfo": {
                        "fullServiceMode": {
                            "selectPath": "我的-设置",
                            "personalCollectType": "1",
                            "basicServiceType": "设置",
                            "extraServiceType": "支付"
                        }
                    },
                    "extInfo": {
                        "contactInfo": {
                            "phoneNum": [
                                "159****7256"
                            ]
                        },
                        "storageInfo": {
                            "storagePeriod": "-1",
                            "country": "中国境内",
                            "isCrossBorder": false
                        },
                        "childPrivacyUrl": "",
                        "versionChangeDescs": [],
                        "abstracts": "",
                        "managePersonalInfo": {
                            "infoAccess": {},
                            "infoModify": {},
                            "infoDelete": {},
                            "infoCancel": {},
                            "serviceStop": {}
                        },
                        "customInfo": {
                            "customInfos": []
                        },
                        "extFieldCustomInfo": {
                            "childPrivacyTitle": "",
                            "childPrivacyCustomInfoDesc": ""
                        }
                    }
                }
            ],
            "versionCode": 1,
            "status": 1,
            "defaultLang": "zh",
            "createTime": 1719216560000,
            "updateTime": 1746506747000
        }
    ]
}
```

#### 元服务

```
{
    "ret": {
        "code": 0,
        "msg": "success."
    },
    "totalCount": 1,
    "agreements": [
        {
            "id": "1653566465859127296",
            "templateId": "100589575050625036",
            "templateType": 1,
            "type": 1,
            "agreementInfos": [
                {
                    "lang": "zh",
                    "baseInfo": {
                        "name": "元服务的隐私政策协议示例",
                        "appName": "应用名称",
                        "companyName": "公司名称",
                        "briefDesc": "产品说明",
                        "effectiveTime": 1743392449000
                    },
                    "personalInfo": {
                        "requiredInfo": {
                            "sceneItems": [
                                {
                                    "dataItems": [
                                        {
                                            "itemId": "D0***07",
                                            "itemDesc": "地址",
                                            "sensitiveData": 0
                                        }
                                    ],
                                    "sceneId": "1001",
                                    "sceneReason": "实现应用功能",
                                    "collectModeId": "1201",
                                    "collectMode": "在后台运行时",
                                    "legalBasisId": "1101",
                                    "legalBasis": "在获取您的同意后"
                                }
                            ]
                        },
                        "adsInfo": {
                            "sceneItems": [
                                {
                                    "dataItems": [
                                        {
                                            "itemId": "D001007",
                                            "itemDesc": "地址",
                                            "sensitiveData": 0
                                        }
                                    ]
                                }
                            ],
                            "pushContent": "活动和中奖",
                            "closeSetting": "设置-广告营销"
                        }
                    },
                    "extInfo": {
                        "contactInfo": {
                            "phoneNum": [
                                "15850587336"
                            ]
                        },
                        "storageInfo": {
                            "storagePeriod": "-1",
                            "country": "中国境内",
                            "isCrossBorder": false
                        },
                        "childPrivacyUrl": "",
                        "versionChangeDescs": [],
                        "abstracts": "",
                        "managePersonalInfo": {
                            "infoAccess": {},
                            "infoModify": {},
                            "infoDelete": {},
                            "infoCancel": {},
                            "serviceStop": {}
                        },
                        "customInfo": {
                            "customInfos": []
                        },
                        "extFieldCustomInfo": {
                            "childPrivacyTitle": "",
                            "childPrivacyCustomInfoDesc": ""
                        }
                    }
                }
            ],
            "versionCode": 1,
            "status": 1,
            "defaultLang": "zh",
            "createTime": 1743392484000,
            "updateTime": 1746506972000
        }
    ]
}
```
