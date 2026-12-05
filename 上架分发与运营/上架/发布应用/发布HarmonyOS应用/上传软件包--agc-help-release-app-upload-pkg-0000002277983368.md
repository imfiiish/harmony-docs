---
title: "上传软件包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368
fileName: agc-help-release-app-upload-pkg-0000002277983368
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布HarmonyOS应用"
updated: "2026-10-09 13:45:26"
---
# 上传软件包

您需要先上传待发布的正式版本，以便在发布时能选择到对应的版本。上传时，HarmonyOS 开发者中心会对上传的包进行合法性检测，同时还提供了上架自检功能来助您提高应用审核通过率。

#### 提交软件包

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的应用。
3. 左侧导航选择“应用上架 > 软件包管理”，点击页面右上角的“上传”。
4. 在“上传包”窗口，先选择“使用场景”，然后点击“+”上传软件包。
  若上传的软件包只用于测试发布，可以选择“仅测试”。若软件包需要在全网正式发布，请选择“测试和正式上架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/jYKjUfUdQq6Lr77YSFhaOQ/zh-cn_image_0000002748610143.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DD9D92FC85009CAA44EAC784CFA720CA785BD44046F284E9B243B26C3962D62)

上传完成后，软件包管理页面会生成一条记录，展示软件包基本信息。

- 文件名：软件包文件名。
- 包名：应用包名，对应包内的bundleName字段。
- 版本（版本号）：版本名称与版本号，分别对应包内的versionNumber和versionCode字段。
- 构建版本：构建版本号，用于区分同一主版本下的不同测试子版本，对应包内的buildVersion字段。如包内无buildVersion字段，则显示“--”。
- 设备类型：支持的设备类型，对应包内的deviceTypes字段。
- 使用场景：传包时选择的使用场景。
- 上传时间：上传包的时间。
- 合法性：合法性检测结果，具体请参见合法性检测。
- 上架自检：上架自检结果，具体请参见上架自检。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/66iId4j6Qr2HEMu3ybE6Dw/zh-cn_image_0000002748610153.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B46133890D2426678F5F3A1D4016F4DB67241807AD25FEE8F985A72E8B24D1)

#### 合法性检测

HarmonyOS 开发者中心会对每个上传的包进行合法性检测，检测不通过的软件包不允许发布。您可以在软件包记录中查看合法性检测结果。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的应用。
3. 左侧导航选择“应用上架 > 软件包管理”，查看软件包对应的“合法性”栏。
  - 已达标：表示软件包完全满足鸿蒙生态规范要求，可以提交上架。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/1MbQxNdVSlaWco98-4qjQA/zh-cn_image_0000002748530077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=61B5FC3B607D86A4EBD5DCABF5176F7CC5CB9238EAC7EE2072B01BF4AF332CBE)
    点击“报告”，可查看检测结果详情。如下图示例，已达标的软件包各个检查项结果均为“通过”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/uuteZt52RsiUHcX6jIvs2A/zh-cn_image_0000002719090170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=34BE5B3BB6DC420B7FE1D47FF69204C2FC937B6D40FDD2E20502F07227BFA6CC)
  - 待优化：表示软件包允许提交上架，但仍存在一些问题可能导致后续被审核驳回，或者影响应用体验，建议进一步优化软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/x9bF31pJTXmKugKjJVgckw/zh-cn_image_0000002718930248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E2FB27F27B43D14513D7D91E8C0BB14FFFB870258AB830366D6A0DA2E485F93)
    点击“报告”，可查看检测结果详情。如下图示例，“结果”列显示“告警”的检查项即为可优化项，“修改意见”列提供了解决措施。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/p6EaqB2_R-6BIl7xtyhreA/zh-cn_image_0000002748610151.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AAAD252A07B120F25312A59293BFCE92657EC0660B974997F768CDEA12A7124)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/wYcWRqPGTuWo2yvD4hmqxg/zh-cn_image_0000002719090160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=78BE06E60BF8E28645423727BB1FEB1A415C8903D883CF44D4E417D42D905344)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/87zxixW6RpWCD7kFKhIYFg/zh-cn_image_0000002719090152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D334BC76FEA3C6975A5E00039EA7D76BF3CE9118B3537CC5A5ECE3605497336B)
    以上图鸿蒙生态规则检测项为例，按“修改意见”列提示，点击“详情”链接，打开错误详情报告页，根据建议修改即可。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/UyW_hCgiT3--ykbaaF4oHA/zh-cn_image_0000002718930234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF0AFF106D84C59AA43B2007F3EE4C84BA250151E83ED62F127C796ED5BC6A61)
  - 不通过：表示软件包不满足上架基本要求，不允许上架。
    - 若“不通过”后显示错误码，如下图“993”，可点击错误码链接查看相关FAQ，根据FAQ提供的原因与建议进行修改。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/LloPCKf6ShWSPvKpuGJpVQ/zh-cn_image_0000002719090164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=78452BA664896AC430F90B719A42E7534FE6EAFBC1B4EC6283C42EBF4B6ACB12)
    - 若“不通过”后显示“报告”，可点击“报告”打开检测结果详情页。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/3rHmLpp4QTGDueAweInw7w/zh-cn_image_0000002718930244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=53915C1F07A3D064E3B70051573E40990FA2EE21574C2B6E2D659DDE326A1D57)
      如下图示例，“结果”列显示“不通过”的检查项即为必改问题，请根据“修改意见”列修改包。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/-nSGd3YLS6W4ZD3CY4wuDA/zh-cn_image_0000002748610155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF783C58040087E32465A4018BAC56E1DD5DB4E9FBAE123FFC1E9148D6074EEC)

#### （推荐）上架自检

为提高应用审核通过率，建议您使用上架自检功能。该功能使用热门移动终端设备，按照华为应用市场上架标准对应用进行兼容性、稳定性、性能、功耗、UX、隐私等测试，可帮助您提前发现和解决问题。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的应用。
3. 左侧导航选择“应用上架 > 软件包管理”，点击软件包“操作”列“启动自检”。
  每个应用同时只能进行2个上架自检任务（包含状态为“终止中”和“检测中”的任务）。自检启动后，可随时点击“终止自检”结束任务。若您在启动自检后删除了软件包，自检任务将继续执行，需等待自检任务结束才可以执行新的自检任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/78CHr91vRgu4WYMYb_v00Q/zh-cn_image_0000002748530057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=431F1EBB908710C2E896AD90BE9BF6C82E9F57E5A553DEE764D0C0C8CDC35138)
4. 在“上架自检”栏查看检测进度与结果。检测完成后，HarmonyOS 开发者中心将发送邮件通知您，您可以点击邮件中的“软件包管理”链接前往“软件包管理”页面查看检测结果。
  - 检测中：表示正在检测软件包。检测时长可能受终端设备数量和排队情况影响，请耐心等待。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/mu-WnHnLSHOAGIUbGMpWmA/zh-cn_image_0000002719090168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB4A54BE86C37C41627202959B84CEC6A2D0556F7870C00DDBEA53EDEF5F7E5F)
  - 通过：表示检测通过，可以提交上架。点击“报告”可查看详细的检测报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/u4soqKIrShyCJDkOevPlGA/zh-cn_image_0000002719090176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=9125276FD792472D73BEEEE4EEE0150A2C70A2FA41DB250151680112DAB8995F)
  - 待优化：表示检测未通过。点击“报告”可查看详细的异常信息与日志等。若合法性检测通过、但上架自检未通过，不影响应用提交上架申请，但存在被审核驳回的风险，推荐您基于报告定位和修改问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/C15-ljfLQ4W4jFjtrlltHw/zh-cn_image_0000002748610135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3664FF26A674B067DA599393238AF55A17C248648F2FD064405533A828DC908)
  - 系统异常：表示系统发生错误。点击“报告”可查看详细原因。如不展示“报告”，请点击“启动自检”重试。若还有疑问，请联系客服。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/dLNCScOjTxyUknFjQOb_zQ/zh-cn_image_0000002748610149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A84F994876FC29E1940D4C3B5C52C01B51CD0F0BF4636FADFD7FD96ED3BB967)
  - 终止中：表示正在终止上架自检任务，请稍作等待。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/L3CBVWOoTLeTxFgfzPwV8Q/zh-cn_image_0000002719090172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FEACC5C9B968384DD0BFD21AC148BABE43AD876FCDDE1749AD2A1A1283FD82B)
  - 已终止：表示上架自检任务已终止，已终止任务无法恢复启动。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/ifxC720ETsS2n6vkHQo8qw/zh-cn_image_0000002748610139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=97B6B7B2A0A85E3D20A22529A6D5719006D8609387ABEE1237F5D2300618D82A)
