---
title: "真机测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/debug-and-preview-for-devicea2a-0000002765319431
fileName: debug-and-preview-for-devicea2a-0000002765319431
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 端A2A模式Agent"
updated: "2026-11-02 09:08:50"
---
# 真机测试

完成配置后先点击页面右上角“保存”，“保存”只更新草稿，端Agent模式不支持云侧调试，要在手机上看到最新配置还需要发布真机测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/E6RookeaSKegAt4sozHqIw/zh-cn_image_0000002803646689.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF6896CABEC94263C725573A09D0E063AC4768728056D008A0C48F2FA9B273F6)

**配置真机测试用户组**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/0bj1Nc3PTymXXo5T0k9xng/zh-cn_image_0000002774327264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=D86E7624B3A0207D6700C0A4DE01223B7A8698EDC96D37F2E06BF1746D70CFE4)

**发起第一次对话**

在测试真机的小艺对话列表中找到刚发布的Agent，真机测试的Agent会带有“开发中”的标志。第一次可只验证一问一答，确保小艺和APP消息已经互通。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/GQFpPY1bQZ-qFj2mxL0AfQ/zh-cn_image_0000002803993581.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=4362A66C2088106AFAD63B8D188F834E07C5D9B189ABCA7D365F370CF58C9EEC)

**错误调试，如果对话中信息无响应，同时查看DevEco Studio HiLog**

手机端不显示详细接入错误，可能对话发出后无任何响应，因此对话失败时，请同时打开DevEco Studio Log/[HiLog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog)，选择测试真机和APP进程，并按接入层TAG过滤。

正常情况能够看到[onConnect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-agent-agentextensionability#onconnect)、[onAuth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-agent-agentextensionability#onauth)、[onData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-agent-agentextensionability#ondata)和sendData success。出现onData说明消息已经进入APP；出现sendData success说明APP已经回包。

如对话正常，则会显示开发者预设的信息，如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/uuOuA3MyRwmiggflkWB-UA/zh-cn_image_0000002774833762.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA5F8DBAF1A7FB211F0209C81E594C54109624885B86B2309B104FC0AE148839)
