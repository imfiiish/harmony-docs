---
title: "HarmonyOS 开发者中心工作流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-workflow-0000002235741064
fileName: agc-help-workflow-0000002235741064
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备"
updated: "2026-10-09 13:44:35"
---
# HarmonyOS 开发者中心工作流程

在HarmonyOS 开发者中心，您不仅可以完成账号管理、团队搭建、开发准备、财务结算等基础运维事务，亦可进行应用构建、版本分发、质量监控、变现增长、数据洞察等应用/元服务全生命周期核心工作。

典型工作流程如下：

#### 应用开发准备

无论您的应用是HarmonyOS应用、元服务、还是HarmonyOS游戏，首先需完成必要的准备工作。

#### 注册华为账号并实名认证

在管理应用前，您需要[注册华为开发者账号并实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-verification-0000002722787594)，后续就可以使用此账号登录HarmonyOS 开发者中心。

#### （可选）配置团队账号

如果您有一个团队一起开发应用，作为账号持有者，您可以在“团队账号”页面为团队添加成员账号并赋予对应权限，以共同处理事务。详细内容请参见[管理团队账号](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-manageaccount-0000002306610129)。

#### （可选）开通商户服务

如果您的应用会与华为应用市场进行收益分成（付费应用或接入华为应用内支付），您需要[开通商户服务](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-merchant-service-0000002752616107)。

#### 创建应用

在HarmonyOS 开发者中心，如需为用户提供功能和服务的软件实体，则需要从[创建一个应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)开始。创建应用会生成唯一的 APP ID，以确保应用在华为应用市场中的唯一性和可识别性。

#### （可选）开启华为开放能力

华为为您的应用提供了众多开放能力（如：华为账号、推送服务），您可以选择接入，从而增加应用的能力。

在接入这些开放能力前，您需要前往在HarmonyOS 开发者中心开启对应能力，具体请参考[管理接入的华为开放能力](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-open-capability-0000002465058093)，或者参考对应开放能力的官网指导。

#### （可选）申请ACL权限

ACL权限即允许普通应用使用ACL方式跨级别申请的system_basic权限，又名受限开放权限。

若应用需使用ACL权限，您需要在HarmonyOS 开发者中心申请权限，平台会根据应用使用场景审核是否可以使用对应的权限，具体请参考[管理ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138)。

#### 准备签名文件

- 准备调试签名文件
  在调试阶段，如果您使用多台调试设备或者会在断网情况下调试，您需要在HarmonyOS 开发者中心[注册调试设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-device-0000002283189937)、[申请调试证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-cert-0000002283256797)、[申请调试Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)后，再前往DevEco Studio手动配置签名信息。
- 准备发布签名文件
  在发布阶段，您需要使用[发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-cert-0000002283336729)和[发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)重新手动签名后，才能编译构建正式发布包。
- 准备其他类型的签名文件
  若您的应用为指定设备发布、In-house发布等特殊发布类型，您也需在HarmonyOS 开发者中心申请对应的签名文件。
  不同业务场景下需申请的证书类型与Profile类型，请分别参见[管理证书、指纹-概述](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-overview-0000002283343885)与[管理Profile-概述](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-profile-overview-0000002283260125)。

#### 开发应用

使用DevEco Studio完成HarmonyOS应用/元服务开发，具体请参考[了解并下载 DevEco Studio](https://developer.huawei.com/consumer/cn/deveco-studio/)。

#### （可选）接入开放能力

HarmonyOS SDK是面向HarmonyOS应用和元服务开发的开放能力合集，提供了包括应用框架、应用服务、系统、媒体、AI、图形在内的六大领域丰富完备的开放能力，助您构建焕然一新的HarmonyOS应用和元服务，带来创新易用的全场景体验。

您可以在HarmonyOS 开发者中心管理您的开放能力，具体操作请参见[对应开放能力文档](https://developer.huawei.com/consumer/cn/sdk/)。

#### 测试应用

HarmonyOS 开发者中心为您提供了一系列辅助测试服务，帮助您在应用发布前发现并修复缺陷，确保应用的质量和用户体验。您可以根据实际需求，选择相应的测试方案。

- 云调试：使用丰富、高效的云端设备，直观了解应用在不同机型上的运行表现。
- 云测试：在热门机型上自动进行兼容性测试、稳定性测试、性能测试、功耗测试和UX测试。您可以基于应用上架华为应用市场的标准进行上架测试，也可以根据自己关注的内容，自定义测试项目。
- 指定设备发布：将构建好的应用上传至自己的服务器或者第三方云上，团队成员可以下载到授权设备上进行测试。
- 邀请测试：邀请特定用户群组来测试您的应用。
- 公开测试：面向全网公开招募部分用户测试您的应用。

#### 发布应用

准备好发布包后，您便可以将应用提交发布审核，审核通过后应用将分发给用户使用。在提交审核前，您需要提前了解整体发布流程与审核规则，并准备好发布所需的材料，之后依次完成各项应用发布操作。具体请参见[对应应用类型的发布指导](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-0000002271695230)。

提交审核后，您可以在版本信息界面查看审核进度和结果。如果等待多日仍未完成审核，您可以进行催审；如果提交审核后，发布计划有变，您还可以撤销审核。具体请参见[催促/加急/撤销审核](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-push-0000002312626049)。

#### 维护应用

应用发布后，您可以进行[应用维护](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-update-0000002271413697)操作，包括：更新应用信息、升级版本、回退版本、分阶段发布、下架、删除、转移等。

#### 监测应用性能与异常

应用上架之后，您可以通过[APMS](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)、[云监控](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-cloudmonitor-introduction-0000002236332572)服务监测现网应用异常和性能问题，从而快速识别、定位和解决问题。

#### 组织应用运营活动

HarmonyOS 开发者中心集合了[应用运营](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-users-operation-0000002338612342)相关服务，覆盖用户拉新、促活、留存、召回、增长、触达等，以助您推广应用和提升用户满意度。

#### 查看应用分析报表

应用分析是管理应用不可缺少的步骤。HarmonyOS 开发者中心为您提供了多维度的分析能力，从应用市场分发数据洞察、应用安装后活跃/留存/商业化表现以及应用的用户画像、质量等全方位助您分析应用数据，具体请参见[分析报表数据](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-anaiyze-app-0000002271371749)。
