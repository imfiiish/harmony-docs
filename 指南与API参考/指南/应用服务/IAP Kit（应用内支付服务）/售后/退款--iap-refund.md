---
title: "退款"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-refund
fileName: iap-refund
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > IAP Kit（应用内支付服务） > 售后"
updated: "2026-11-30 07:07:00"
---
# 退款

当[用户申请退款](#用户申请退款)时，对于非游戏类应用，开发者可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)上审核退款订单，实现用户的退款。

- 退款只能由用户发起，具体参见[用户申请退款](#用户申请退款)。
- 对于游戏类应用，[用户申请退款](#用户申请退款)后，由华为游戏运营人员审核退款，开发者可跳过此章节。

#### 开发者审核退款订单

开发者使用退款管理功能，需要拥有至少一个具备退款权限的角色：账号持有者、管理员、App管理员、财务。具体可查看[添加成员账号](https://developer.huawei.com/consumer/cn/doc/app/team-account-guide-0000002735960448#section1674403322314)。

添加完账号后，开发者可按照以下步骤审核用户的退款订单：

1. 开发者登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，点击“应用管理”，在左上角应用卡片处选择待处理退款订单的应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/q3TVAXK2QbKlv69yk6OaMQ/zh-cn_image_0000002797992760.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=A87BF2D6CE52E1CD65BFFCD9BEED2C358A85EAED1842288707CA633D3F7A78C5)
2. 在“推广运营”页签下，点击“产品运营 > 退款管理”，查看用户提交的退款申请，处理退款订单。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/XNYWIVlIQSq1j_-hwKPgZA/zh-cn_image_0000002826632627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=10C2569411BCCB1FF70B864F7C23897782E1F306C75B7CD2F3D23078F301E4AC)
3. 审核或查询退款订单。
  **同意退款**：如果开发者同意退款，可在“退款金额”下输入可退款金额，点击“同意”。在弹窗中点击“确认”，即可完成退款。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/nziCHFdjS0innPR_GLaNcg/zh-cn_image_0000002826512685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=221593FCD4D870D322B32C6F14B63DF0BCABE12A4B520AD03E88E0F87E938A95)
  **驳回退款**：开发者不同意退款，可点击“驳回”，输入驳回原因，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/KMAJQsYKSCyKWQjlZQxJ-w/zh-cn_image_0000002798152690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFA50B77D67C3D33B4B6B079C6F0E3566E17BFA5E382373A223461A4D227B2C1)
  **退款详情页面审核退款**：开发者也可以在退款详情页面审核退款，输入退款金额后选择“同意”或“驳回”，点击提交，完成审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/o64dwB3JSWW-YdOi2c1-Hw/zh-cn_image_0000002797992762.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C6A244068D3585F74008E4A8115742812CCCA5F0478843D92FBADDE96EE62A9)
  **查询退款订单**：点击“已完成”页签，开发者可以按退款单的“申请时间”由新到旧或者由旧到新的排序，展示已处理的退款单。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/i0ude57IRQGs9bct_cfdAA/zh-cn_image_0000002826632629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=08562DAAA945B707C925F8E25F639EDB770022E8662579A4B010CEF603FC5082)
  退款订单状态如下：
  | **序号** | **退款订单状态** | **说明** |
  | --- | --- | --- |
  | 1 | 申请已拒绝 | 开发者驳回退款订单。 |
  | 2 | 申请已通过 | 开发者同意退款订单。 |
  | 3 | 退款成功 | 开发者同意退款，且华为操作退款成功。 |
  | 4 | 退款失败 | 开发者同意退款，且华为操作退款失败。 |
  | 5 | 超期未处理 | 开发者未按规定时间处理退款订单时，退款订单由华为运营进行审核。 |

#### 用户申请退款

- 生态应用订单退款最低系统版本要求为6.16.10（检查版本可参考以下路径“系统设置-华为账号-付款与账单-更多设置-关于”）。
- 退款申请后到退款完成非实时，一般从发起申请退款到完成需要7个工作日左右。

若用户购买应用内数字商品后需要申请退款，可选择某笔订单后根据页面指引，提交退款信息。开发者审核完成后，用户可收到退款金额。

用户可按照以下步骤申请订单退款：

1. 在“手机设置 > 华为账号 > 付款与账单 > 购买记录”中点击待退款的订单，跳转至详情页面，点击“对订单有疑问”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/oEDn8rj0SuWqt_qAFdeNRQ/zh-cn_image_0000002826512687.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=788BBF02F4CA3A8E555A6A377AD8110FC80EC3E5E3984E74B49F33CB2257DFE1)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/8GfJvjmnSCiyhlwXSedv3Q/zh-cn_image_0000002798152692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=40DD96DA48B352E5794C5B9019F1AD38B1BE37B8B377AE60D27DAFB24DE36178)
2. 在“对订单有疑问”页面，点击“申请退款”，选择退款原因后，提交退款申请，提交后等待应用审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/BU8qxn1fROS0ExtMGubfJg/zh-cn_image_0000002797992764.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E9FF4889A71D80FC823AC2C0A534100CEC299638338BF734A65DB59847B39FD)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/bTWIqD7kSGi5BXPErKw9rQ/zh-cn_image_0000002826632631.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEAC128B3D5948A657D94F3B566B85B2D78CE52497D66B9C42E6AD5B79CDD871)
  用户提交退款后，可点击“查看退款记录”，在“退款记录”查看所有退款订单的退款状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Ww7-MhK8SS6TPr76_Gdggg/zh-cn_image_0000002826512689.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B17DD86002926C0113C6E800C818E791BABE370F658E43B435D78E3ACEB2EC5)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/OYhWf3uBS4mdOpocmngGQQ/zh-cn_image_0000002798152694.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDCC612DB95ECDF45A0E9132926C50927B7548818D4F8B9598E89452FE11635C)

#### 应用内接入退款入口

- 仅支持非游戏类应用接入。
- 该退款入口仅支持应用本身所产生的订单的退款。

**拉起退款**

用户发起退款后，应用客户端向IAP Kit发送[createRefundRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-iap#iapcreaterefundrequest)请求拉起退款页面，请求中需携带待退款的订单号（purchaseOrderId）。

**代码示例**

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  /**
   * 拉起退款界面
   */
  async createRefundRequest() {
    if (!this.purchaseOrderId) {
      Logger.error(TAG, `Failed to create refund request. Error params`);
      return;
    }
    const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    await iap.createRefundRequest(context, this.purchaseOrderId).then(() => {
      // 退款成功
      Logger.info(TAG, 'Succeeded in create refund request.');
      // ...
    }).catch((err: BusinessError) => {
      // 退款失败
      Logger.error(TAG, `Failed to create refund request. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  }
```
