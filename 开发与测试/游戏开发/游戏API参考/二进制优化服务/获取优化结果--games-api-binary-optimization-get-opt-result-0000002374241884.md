---
title: "获取优化结果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-get-opt-result-0000002374241884
fileName: games-api-binary-optimization-get-opt-result-0000002374241884
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 二进制优化服务"
updated: "2026-10-26 08:59:34"
---
# 获取优化结果

#### 功能介绍

调用此接口获取优化任务的结果。通过**packageName**与**Version**可以查询到最新的优化结果，若再传入**taskId**可以查询到指定结果。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口方法 | GET |
| 接口URL | https://connect-api.cloud.huawei.com/api/gpos/binary/optimization?taskId=***** |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Header

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| Content-Type | string | M | 固定取值为“application/json”。 |
| client_id | string | M | 客户端ID，即[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-agc-works-0000002342950440#section2939558155118)中生成的客户端ID。 |
| Authorization | string | M | 认证信息，格式为“Authorization: Bearer ${access_token}”，其中access_token为调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-obtain-token-0000002408001421)接口返回的access_token。 |
| projectId | string | M | 在AppGallery Connect[创建项目和应用](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-agc-works-0000002342950440#section210054711512)后的项目ID。最大长度20个字符。 |

#### Query

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| order | int | O | 优化任务的排序规则： 1：按照时间降序。 2：按照时间升序。 默认为降序。 |
| offset | int | O | 偏移数值，默认为0。 例如offset=2，表示跳过2条数据，从第3条数据开始查询。 |
| count | int | O | 优化任务在每页的显示数量。默认每页显示20个优化任务，每页最多显示200个优化任务。 |
| taskId | string | O | 优化任务ID，即调用[提交优化任务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-submit-opt-task-0000002374401760)后返回的taskId。最大长度32个字符。 |
| packageName | string | O | 游戏包名，与调用[提交优化任务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-submit-opt-task-0000002374401760)接口的入参packageName保持一致。最大长度256个字符。 |
| version | string | O | 游戏版本号，与调用[提交优化任务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-submit-opt-task-0000002374401760)接口的入参version保持一致。最大长度64个字符。 |

#### 请求示例

```
GET /api/gpos/binary/optimization?taskId=1105625425926684672
Host: connect-api.cloud.huawei.com
Content-Type: application/json
client_id: ***
Authorization: Bearer ***
projectId: ***
```

#### 响应参数

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| ret | [CommonRet](#ZH-CN_TOPIC_0000002374241884__zh-cn_topic_0000001909142597_zh-cn_topic_0000001484227272_p1170913233715) | M | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}： retcode：返回码。 description：返回码描述信息。 |
| totalCount | int | O | 优化任务总数量。 |
| offset | int | O | 分页偏移。 |
| hasNext | int | O | 当前页面是否有下一页： 0：没有下一页，“下一页”按钮置灰。 1：有下一页，“下一页”按钮高亮。 |
| data | List<[BinaryOptimizationResult](#ZH-CN_TOPIC_0000002374241884__zh-cn_topic_0000001909142597_zh-cn_topic_0000001484227272_p11445153517818)> | O | 若调用成功，将返回任务进度信息。 |

CommonRet参数说明

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| code | int | O | [返回码](#section17757520191913)。 |
| msg | string | O | 描述信息。 |

BinaryOptimizationResult参数说明

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| taskId | string | M | 优化任务ID。 |
| packageName | string | M | 游戏包名。 |
| version | string | M | 游戏版本号。 |
| status | int | M | 二进制优化任务状态： 0：未开始。 2：正在执行。 3：优化成功。 4：优化失败。 |
| note | string | O | 任务备注信息。 |
| diffFileInfo | [FileInfo](#ZH-CN_TOPIC_0000002374241884__zh-cn_topic_0000001909142597_zh-cn_topic_0000001484227272_p146251637131114) | O | 优化成功后的差异文件信息。 |
| fdataFileInfo | [FileInfo](#ZH-CN_TOPIC_0000002374241884__zh-cn_topic_0000001909142597_zh-cn_topic_0000001484227272_p146251637131114) | O | 优化成功后的fdata文件信息。提交优化任务的debug参数传入为true时返回。 |
| optimizatedSoFileInfo | [FileInfo](#ZH-CN_TOPIC_0000002374241884__zh-cn_topic_0000001909142597_zh-cn_topic_0000001484227272_p146251637131114) | O | 优化成功后的so文件信息，支持使用当前文件替换包中的so文件，替换后需要重新打包和签名。 |
| progress | int | M | 优化任务进度，取值范围[0,100]。 |
| resultMessage | string | O | 优化结果的补充信息： 优化任务失败时返回失败原因。 优化任务成功时返回Success。 |

FileInfo参数说明

| 参数 | 类型 | 必选(M)/可选(O) | 说明 |
| --- | --- | --- | --- |
| objectId | string | O | 文件的对象ID。 |
| url | string | O | 当status=3时，将生成文件下载地址，您可以直接下载文件。 说明： 若想下载文件，请在60分钟内下载。 |
| fileName | string | O | 文件名称。 |
| fileSha256 | string | O | 文件的Sha256哈希值，可进行完整性校验。 |
| fileSize | string | O | 文件大小，单位：字节。 |

#### 响应示例

```
{
    "ret": {
        "code": 0,
        "msg": "Success"
    },
    "totalCount": 1,
    "offset": 0,
    "hasNext": 1,
    "data": [
        {
            "taskId": "1207033685933580416",
            "packageName": "com.***.fzc",
            "version": "1.6",
            "status": 3,
            "progress": 100,
            "note":"备注信息",
            "diffFileInfo": {
                "objectId":"pvt_11/GameCenter_perf_900_9/e2/v3/rh966UR6QXGb1k89UCbusA/remap.debug",
                "url": "https://wisecontent-mirror-vali-hw.hwcloudtest.cn/pvt_11/GameCenter_perf_900_9/e2/v3/rh966UR6QXGb1k89UCbusA/remap.debug?HW-CC-KV=***",
                "fileName": "remap.debug",
                "fileSha256": "2b8***e9",
                "fileSize": 96646669
            },
           "fdataFileInfo": {
                "objectId":"pvt_11/GameCenter_perf_900_9/e2/v3/rh966UR6QXGb1k89UCbusA/libunity.so.fdata",
                "url": "https://wisecontent-mirror-vali-hw.hwcloudtest.cn/pvt_11/GameCenter_perf_900_9/e2/v3/rh966UR6QXGb1k89UCbusA/libunity.so.fdata?HW-CC-KV=***",
                "fileName": "libunity.so.fdata",
                "fileSha256": "123***85",
                "fileSize": 96646669
            },
            "optimizatedSoFileInfo": {
                "objectId":"pvt_11/GameCenter_perf_900_9/21/v3/6hLXB_W2RgWYHiHmQOkmyg/libunity.so", 
                "url": "https://wisecontent-mirror-vali-hw.hwcloudtest.cn/pvt_11/GameCenter_perf_900_9/21/v3/6hLXB_W2RgWYHiHmQOkmyg/libunity.so?HW-CC-KV=***",
                "fileName": "libunity.so",
                "fileSha256": "821***c5",
                "fileSize": 34329792
            },
            "resultMessage": "Success"
        }
    ]
}
```

#### 返回码

| code | msg | Description |
| --- | --- | --- |
| 0 | Success | 成功。 |
| 1005 | opt task not exist | 优化任务不存在。 |
| 3001 | invalid parameters. | 参数错误。 |
