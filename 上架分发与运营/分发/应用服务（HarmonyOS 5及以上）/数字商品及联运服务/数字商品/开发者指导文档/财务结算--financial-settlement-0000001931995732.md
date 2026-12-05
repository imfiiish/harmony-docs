---
title: "财务结算"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/financial-settlement-0000001931995732
fileName: financial-settlement-0000001931995732
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 数字商品及联运服务 > 数字商品 > 开发者指导文档"
updated: "2026-10-16 01:26:20"
---
# 财务结算

#### 概览

含有数字商品服务的应用进行财务结算时，可以通过[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)获取结算数据、核对和确认结算单。

请务必先确认结算单，再提供发票，否则无法付款。

#### 查看和下载支付报表

支持两种方式查看支付报表，在HarmonyOS 开发者中心查看、下载支付明细或调用“[应用购买记录相关支付订单查询](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-order-query)”的接口查询历史订单。

您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理”，在“账单 > 支付报表”中，查看或导出指定时间段内支付明细和优惠券明细。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/_xYboq2YQ-m9_rBBMHaitw/zh-cn_image_0000002792227773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBD974C1621D7A88E15EA9D197DDDCD7FE3B9A0CD71F805D27D85C0F1137C5F5)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/mhTG9sOxT_G-ZIQmm_ASWw/zh-cn_image_0000002762869054.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A3510C0C0BCB0FD754056CD8CCA1F5169AC1D8E5F7FAA33ABCC16D09B3234E0)

#### 账单出具时间

上一个日历月应得收入，预计在每个结算周期的第5个工作日前，通过HarmonyOS 开发者中心向您提供结算款的结算单。

只有接入数字商品服务的应用才会涉及结算。

结算周期为月度或合同单独约定。

#### 获取结算数据

您可以通过HarmonyOS 开发者中心查看结算单或通过API获取结算单。

**自助结算页面获取结算数据**

登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理”，点击“财务结算”，选择“收益结算”，进入自助结算页面查看结算单并确认。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/Sh4ZkSgpSTi9CV3cZq_mGA/zh-cn_image_0000002762893056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8B60068E5F80B0A5C7BE7D116B305F68A9E45C7EBF10964E87B0C4A34E50925)

根据已签订的合作协议，预计在每个结算周期的第5个工作日前通过HarmonyOS 开发者中心将结算款的结算单提供您。若您的数据与华为计算的结算款有差异，且差异达到结算款的3%，您可要求对账，并在收到结算单的15个日历日内发起异议。逾期未提出异议的，视为接受结算。详见[《华为开发者商户服务协议》](https://developer.huawei.com/consumer/cn/doc/start/merchantserviceagreement-0000001052848245#section07451552162120)。

**API获取结算数据**

此接口用于开发者查询和获取对账结算数据。详见：[《获取对账结算数据》](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/reconciliation-data-0000002348239424)。

#### 核对和确认结算数据

#### 核对结算单

点击“下载结算单”或者“对账明细”，核对本月结算数据。将结算单的“结算期#业务类型”备注在发票备注栏（详细见“开票信息”），必须备注。若不备注，可能影响付款及时性。备注后无需传递结算单给华为。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/OdG0PGKWQ-qXMVHEqV6h3g/zh-cn_image_0000002762733800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC91C2BDA6403C6B00347F17D3CFA1BE65EFE48967EF7284E587E01FAF56BAFE)

如果您需要进一步获取全量订单明细核对，可以调用“[应用购买记录相关支付订单查询](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-order-query)”的接口查询历史订单，或在“支付报表”查询和下载。

#### 确认结算单

如您对结算数据无异议，点击“确认结算单”提交结算申请，核对申付金额及收款银行等信息无误后，点击“提交”，提交后将无法取消。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/3wkHetujQuSQ0WQm2fu8pA/zh-cn_image_0000002655190705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F53378C250DFEC25FEF82D8974EEEAAFA35822904D86FFE7B01B5E7BF30BEFC)

#### 开具和交付发票

请参考[开具和交付发票](https://developer.huawei.com/consumer/cn/doc/start/checkoutguide-0000001053128363#section13904471600)。

如果开发者和华为走第三方主体代结算的流程，即上架主体为A公司、结算主体转为B公司，那么结算单的结算主体及发票销售方为B公司，不管是在联盟后台获取结算数据还是通过API获取结算数据。

#### 单据审核及付款

若您的付款单据被审核通过，结算页面的结算单状态会变为“付款中”（发起结算单付款）。

华为会收到合格有效的付款单据后15个自然日付款。 若遇节假日可能顺延。付款完成后，结算单状态会变为“付款成功”。

#### 完成结算

以发票签收时间起计算付款赎期，华为公司会在合同约定的付款赎期及时完成结算款项支付。
