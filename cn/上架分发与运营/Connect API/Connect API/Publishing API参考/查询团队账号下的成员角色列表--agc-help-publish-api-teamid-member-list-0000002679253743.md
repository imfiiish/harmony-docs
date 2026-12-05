---
title: "查询团队账号下的成员角色列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-teamid-member-list-0000002679253743
fileName: agc-help-publish-api-teamid-member-list-0000002679253743
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考"
updated: "2026-10-09 13:46:46"
---
# 查询团队账号下的成员角色列表

#### 功能介绍

此接口用于查询团队账号下的成员角色列表和团队主账号的开发者信息。

接口调用者的角色：账号持有者、管理员、APP管理员、运营、开发、客服、财务。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/publish/v3/members-role-list |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

本接口支持使用Service Account方式和API客户端方式，二者区别请参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

**Service Account****方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${JWT}*”。JWT为[通过Service Account方式获取授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212)中获取的鉴权令牌。 |

**API客户端方式：**

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp)。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer *${access_token}*”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| fromPage | M | Integer | 起始页。 最小值：1，表示从第1页开始查询。 |
| pageSize | M | Integer | 每页查询的条数。 取值范围：[1,50] |
| languageCode | M | String(20) | 语言码。 取值范围： zh_cn：中文en_us：英文ru_ru：俄语 |

#### 请求样例

```
GET /api/publish/v3/members-role-list?fromPage=1&pageSize=10&languageCode=zh_cn HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41*****7168
Authorization: Bearer ******
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [ConnectRet](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-connectret-0000002271160589) | 包含返回码及描述信息的结果。 |
| members | O | List<[MemberRoleList](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-memberrolelist-0000002679449001)> | 团队成员的角色列表信息。 |
| developerInfo | O | [DeveloperInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-developerinfo-0000002649369326) | 团队主账号的开发者信息。 |
| totalCount | O | Integer | 返回的总条数。 |

#### 响应示例

```
{
  "ret": {
    "code": 0,
    "msg": "success"
  },
  "members": [
    {
      "uid": "30***********37",
      "huaweiAccountName": "x*******.com",
      "memberNickName": "string",
      "memberState": 3,
      "roles": [
        {
          "name": [
            {
              "lang": "zh_cn",
              "value": "APP管理员"
            }
          ],
          "createTime": "2026-07-21 11:55:28",
          "updateTime": "2026-07-21 11:55:28"
        }
      ]
    }
  ],
  "developerInfo": {
    "hwAccount": "18*******75",
    "teamId": "40**********87",
    "realName": "string",
    "realNameEn": "string"
  },
  "totalCount": 1
}
```
