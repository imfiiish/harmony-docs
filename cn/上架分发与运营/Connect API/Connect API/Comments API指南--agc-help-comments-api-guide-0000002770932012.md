---
title: "Comments API指南"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comments-api-guide-0000002770932012
fileName: agc-help-comments-api-guide-0000002770932012
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-10-28 09:18:26"
---
# Comments API指南

您可以通过Comments API获取HarmonyOS 开发者中心中的评论数据，然后利用自己或者第三方（如braze）的评论分析系统作出评论数据的精细化分析。还可以通过Comments API完成评论的回复。

#### 前提条件

Comments API只支持API客户端方式访问，在访问前需获取服务端授权，包括创建API客户端和获取访问的Access Token，具体参见[获取服务端授权](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661)。

#### 查询与回复评论

您还可以参考[互动评论操作指南](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-interaction-comments-app-0000002629889462)进入HarmonyOS 开发者中心的互动评论界面查看评论内容和回复内容，核对接口实现是否正确。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/4We9mbLxQdygFO06YxDc6g/zh-cn_image_0000002775582452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AA36D740A18ACCDDD93AEF9DC96DA9CCF1D74132DAF903291745E4D2E448EF9)

| No. | 接口 | 说明 |
| --- | --- | --- |
| 1 | [查询评论列表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-getreviews-0000002750049650) | 根据您所需要的筛选条件获取评论列表查询应用下的评论列表信息，当前支持多种筛选条件：应用ID（必填）、原始评论内容、评论时间段（必填）、国家（必填）、评分、机型、APK版本、审核状态、答复状态、语言等。 |
| 2 | [查询单个评论详情](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-getreviewinfo-0000002749889768) | 根据评论的ID查询评论和回复的详情信息。 |
| 3 | [回复评论和回复](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-reviewreply-0000002779448837) | 回复用户的评论（开发者对同一个评论只能回复一次），回复用户的回复（支持多次回复和回复内容的修改），回复后HarmonyOS 开发者中心和应用市场客户端均会展示。 回复后您的昵称自动取应用名称，并有开发者标识。 对于已审核通过的用户评论，您的回复内容会直接显示在应用市场客户端，所有用户可见。对于尚未审核通过的用户评论，您虽然可以进行评论回复，但回复内容仅对该用户可见，用户评论审核通过后，所有用户才可见。 |

#### 查询应用评分

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/iJ6WDzffSMqhOdPDU4JsXQ/zh-cn_image_0000002805061829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DEE1C6CF8B99B83B2885F360ABA171336D2B8CE21ED95016DC19CFEDB8AECA8)

| No. | 接口 | 说明 |
| --- | --- | --- |
| 1 | [查询应用评分](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-comapi-app-rating-list-0000002779488687) | 根据您所需要的筛选条件获取对应应用的综合评分列表和应用评分列表，当前支持多种筛选条件：应用ID（必填）、开始时间（必填）、结束时间（必填）、国家码（必填）、评分、应用版本、排序方式等。 |
