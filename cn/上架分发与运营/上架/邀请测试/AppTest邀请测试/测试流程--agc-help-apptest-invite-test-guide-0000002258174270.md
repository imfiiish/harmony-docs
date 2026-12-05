---
title: "测试流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-invite-test-guide-0000002258174270
fileName: agc-help-apptest-invite-test-guide-0000002258174270
lang: cn
section: "上架分发与运营 > 上架 > 邀请测试 > AppTest邀请测试"
updated: "2026-10-30 09:56:04"
---
# 测试流程

我们正在逐步为各个应用开放AppTest的邀请测试能力。如果您希望体验此能力，但您的应用尚未被覆盖，可以通过[在线工单系统](https://developer.huawei.com/consumer/cn/support/feedback/#/?channel=ICS0000)与我们联系。

工单“问题分类”请选择“上架与运营-应用市场-应用测试”，并在“问题描述”中提供您的开发者名称、开发者ID、应用名称、APP ID。

**相比AppGallery邀请测试，AppTest邀请测试具备以下新能力：**

- 若您同时发布了多个测试版本，AppTest支持测试版本自动升级到最新的测试版本。
- 您可以选择将当前最新在架版本的应用介绍截图展示给测试人员，视觉效果更好，提升用户测试意愿。
- 您可以使用公开链接邀请测试用户，无需拼接邀请码，使用更加方便。
- 您可以将测试版本分发给相应的内部群组，发布后立即上架，高效迭代验证您的应用新版本。
- 您可以将付费下载应用的邀请测试版本分发至AppTest客户端，以供用户测试。
- 您可以查看和管理用户提交的问题与建议，帮助您及时发现应用问题，持续改进服务质量并提升用户体验。
- 只有首个构建版本需要经过全面审核，后续的构建版本通常只需经过分钟级的基本审核。构建版本通过审核后即可开始测试。

AppTest邀请测试能力开通后，您可以将应用上架至AppTest客户端，使用公开链接、内部测试用户群组等AppTest新特性，但应用的HarmonyOS 开发者中心页面入口及基本操作不变，具体测试流程如下：

**第一步：[创建测试群组](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-create-testgroup-0000002292624417)**

您可以最多创建300个外部测试群组，100个内部测试群组，所有群组的测试用户累计去重总数不超过10000个。当测试任务开始后，邀请范围内的所有测试用户都会收到通知。如果您在邀请测试任务开始后又调整了测试用户范围，新增用户无法收到测试通知，您可以将公开链接分享给该用户，使其参与测试。

**第二步：[创建并发布测试版本](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-release-testapp-0000002292711385)**

您需要将测试版本发布至AppTest客户端。测试版本正式上架后，测试用户即可安装AppTest客户端，获取应用进行测试体验。

**第三步：[邀请用户参与测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-invite-testuser-0000002258071224)**

测试版本上架、且到达测试时间后，测试用户将收到邮件通知，可以通过点击其中的链接接受邀请，获取应用体验；未加入测试群组的用户也可以通过获取的公开链接参与测试。

**第四步：[收集用户反馈](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-test-feedback-0000002573893749)**

您可在HarmonyOS 开发者中心查看和管理用户在测试过程中反馈的体验问题，进而针对问题进行优化，持续改进服务质量并提升用户体验。

**第五步：（可选）[停止测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-stop-test-0000002258174274)**

若您发现测试版本有问题，需要提前结束测试，您可以停止测试。停止后，新用户将无法安装测试版本，已参与测试的用户仍可以继续测试，直至安装时间超过90天，90天后应用将无法启动。
