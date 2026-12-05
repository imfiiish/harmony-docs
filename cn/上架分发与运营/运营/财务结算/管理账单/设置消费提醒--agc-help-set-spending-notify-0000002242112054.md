---
title: "设置消费提醒"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-set-spending-notify-0000002242112054
fileName: agc-help-set-spending-notify-0000002242112054
lang: cn
section: "上架分发与运营 > 运营 > 财务结算 > 管理账单"
updated: "2026-10-09 13:46:43"
---
# 设置消费提醒

HarmonyOS 开发者中心支持您为应用服务相关的消费设置提醒，以便在您每月的消费金额达到设定的阈值时给您发送邮件提醒，避免支出超过预算。

最多支持设置100条消费提醒。

#### 前提条件

- 您已注册华为开发者账号并实名认证。
- 您已开通付费服务。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“财务结算 > 费用 > 账单”，进入“消费明细账单”页签，点击右上角“消费提醒”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/DV4wew38TLmu4QA6CqqPSw/zh-cn_image_0000002759425515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=638C56CBFEEE6312B014A61DB90C25C2440547A3D42E4ADCA0B8444F26B22725)

1. 进入“消费提醒”页面，点击“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/t7AAooxYQVWhnoqOJ39HLQ/zh-cn_image_0000002729784188.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5D802C6E251CB4F4D2864B2DEDBC204CF6E8B2224CC704005A94E4F954E262B)
2. 设置消费提醒参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/MnwJtlykSRSrV1pFuqLzvg/zh-cn_image_0000002759463793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A76B69671B21923625B9179C8B91B4EE158FD807B3B8A88FBD1F0189BE55AB07)
  | 参数 | 说明 |
  | --- | --- |
  | 提醒名称 | 输入消费提醒的名称。 |
  | 提醒阈值 | 当您的消费金额达到设置的阈值后，系统将给您发送提醒。例如，币种为人民币，阈值100表示消费超过100元后会发送提醒。 仅支持正整数。 |
  | 应用项目 | 可选项。 您可以选择对某个项目或所有项目设置消费提醒。如果选择“全部”，则“应用产品”和“应用服务”不可选。 |
  | 应用产品 | 可选项。 如果“应用项目”选择“全选”，则此选项不可选。如果“应用项目”选择某指定项目：在此处选择该项目下指定的产品，系统将针对该产品发送提醒。在此处选择“全选”，系统将针对该项目的所有产品发送提醒，“应用服务”不可选。 |
  | 应用服务 | 可选项。 如果“应用产品”选择“全选”，则此选项不可选。如果“应用产品”选择某指定产品：在此处选择该产品下指定的服务，系统将针对该服务发送提醒。在此处选择“全选”，系统将针对该产品的所有服务消费发送提醒。 |
  | 是否包含优惠券 | 可选项。 设置的提醒阈值是否包含优惠券消费金额。 |
3. 点击“确认”，消费提醒创建成功，并展示在列表页。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/Ne-LituVTnuUFhbGm03Khg/zh-cn_image_0000002759423709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A31A3A2EF4D8B4399F1C7CDBB7385BDE838BB31E5C7293099C15F63A52EF5E56)
