---
title: "开发概览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-overview-0000002779245871
fileName: agc-help-res-pkg-preload-api-overview-0000002779245871
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API指南"
updated: "2026-10-28 09:18:27"
---
# 开发概览

资源包接口支持开发者使用“API”方式在HarmonyOS 开发者中心创建并发布任务。

- 资源包接口仅支持开发者创建“华为CDN”方式的游戏资源包下载任务。
- 您可以参考发布资源包下载任务前往HarmonyOS 开发者中心查看资源包后台下载任务，核对接口实现是否正确。

#### 前提条件

- 已在HarmonyOS 开发者中心创建HarmonyOS 5.0及以上游戏，具体操作请参见创建HarmonyOS应用。
- 已准备好游戏资源包文件并加密，且自行保证资源包文件的可用性，资源包文件支持的格式请参见上传至华为CDN的资源包文件支持哪些格式类型。单个下载任务中资源包的文件总数量不超过10000个，且单个文件大小不超过2048MB，总大小不超过150GB。

#### 创建资源包下载任务

重新创建资源包下载任务并发布的开发步骤如下：

#### 接口调用流程图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/XecW3PEsRtesGkWBuVv7zg/zh-cn_image_0000002770725708.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=F52A26C518568DD8D48585E1DBDB3DE78C294F847BA77AEE1682AE6C9BA234DD)

#### 开发步骤

1. 调用获取Token接口，获取AccessToken。
2. 调用新增资源包版本接口，创建资源包后台下载任务（仅有基本信息，无资源包文件）。创建后，下载任务状态为“草稿”。
3. 调用资源包文件上传申请接口，获取上传地址uploadUrl/uploadHeaders、文件fileId等信息。
4. 根据上传地址uploadUrl完成文件上传。若单个资源包文件超过5GB，需使用分段上传方式。
5. 调用资源包文件上传确认接口，建立versionId、fileId、hotUpdateVersion的关联关系。
6. 调用修改资源包版本接口（isDraft参数传0），提交资源包下载任务，下载任务状态变更为“预上线”。
7. 资源包下载任务正式发布前，要求开发者在本地测试下载功能是否符合预期，具体测试过程请参见测试下载功能。
8. 调用发布资源包版本接口，提交下载任务的审核。华为运营人员将在1~3个工作日内完成审批，请耐心等待，审核结果请前往HarmonyOS 开发者中心查看。
9. 审核通过的下载任务状态变更为“已发布”。若提前结束当前资源包下载任务，可以前往HarmonyOS 开发者中心点击“终止”结束。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/MMgSAnV_Qu6-f-nj-7bMcA/zh-cn_image_0000002800045591.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C1428CFCAB7D1166A457AD8D66B117B475FC02A9F0A2D5838456694CF539670)

#### 编辑资源包下载任务

开发者可以重新编辑“草稿”、“预上线”、“已发布”、“任务结束”状态的资源包下载任务。

重新编辑已有的资源包下载任务并发布的开发步骤如下：

#### 接口调用流程图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/MrM3pzTzRBCfZSeJeZXK4Q/zh-cn_image_0000002770885666.png?HW-CC-KV=V1&HW-CC-Date=20261205T121359Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9E06CDDCBC520988B8003A276D06282794F08FC2DF01A436452FA9A91D156EE)

#### 开发步骤

1. 调用修改资源包版本接口（isDraft参数传1），该下载任务状态变更为“草稿”。
2. 调用资源包文件上传申请接口，获取上传地址uploadUrl/uploadHeaders、文件fileId等信息。
3. 根据上传地址uploadUrl完成文件上传。若单个资源包文件超过5GB，需使用分段上传方式。
4. 调用资源包文件上传确认接口，建立versionId、fileId、hotUpdateVersion的关联关系。
5. 调用修改资源包版本接口（isDraft参数传0），提交资源包下载任务，下载任务状态变更为“预上线”。
6. 资源包下载任务正式发布前，要求开发者在本地测试下载功能是否符合预期，具体测试过程请参见测试下载功能。
7. 调用发布资源包版本接口，提交下载任务的审核。华为运营人员将在1~3个工作日内完成审批，请耐心等待，审核结果请前往HarmonyOS 开发者中心查看。
