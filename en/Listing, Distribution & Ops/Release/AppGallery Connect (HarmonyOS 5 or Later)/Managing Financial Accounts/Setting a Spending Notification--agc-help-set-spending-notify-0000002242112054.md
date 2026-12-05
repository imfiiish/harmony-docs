---
title: "Setting a Spending Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-set-spending-notify-0000002242112054
fileName: agc-help-set-spending-notify-0000002242112054
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Financial Accounts"
updated: "2025-10-15 08:58:06"
---
# Setting a Spending Notification

To prevent excess spending, AppGallery Connect allows you to set a spending notification. You will receive an email notification when your monthly spending amount reaches the threshold.

#### Before You Start

- Register as an enterprise developer and complete identity verification.
- Enable Payment Service.

#### Adding a Spending Notification

1. Sign in to AppGallery Connect.
2. Click the drop-down arrow next to your account in the upper right corner, and then click Account center.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165806.79658674623404254623381283435565:50001231000000:2800:E2F90DFA633700361A613C2B2F6556F971B36541767401BAE41B4E30F1C171CA.png)
3. Go to Fees > Spending notifications, and click New on the displayed page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165806.42018731323520931640158811961624:50001231000000:2800:77A8A9DC8103D7A8C851300A3D103CC5A32AB4CA63DC957BA644C570EC718A06.png)
  You can set up to 100 spending notifications.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165806.57091655678438726143184323742368:50001231000000:2800:D37CAC8A54ED19E74936A51D4E6455F91502A632DB758CEC647F65E2719B2B1A.png)
4. Set new notification parameters as prompted and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165806.76676077508225866166929560968389:50001231000000:2800:16BFBF86E272573C2F263EFF2D1CE2D6B28C21D7C4FA9001CD11800501FF9D54.png)
  | Parameter | Description |
  | --- | --- |
  | Notification name | Mandatory. Enter a name for the notification, with up to 100 characters. |
  | Threshold | Mandatory. AppGallery Connect will send you a notification when your spending amount reaches the threshold. For example, if the currency is CNY and the threshold is set to 100, a notification will be sent when your spending amount reaches CNY100. Enter a positive integer. |
  | Project | Optional. Project for which you need to add this notification. If you select **All**, the **Plan** and **Service** parameters will be dimmed. |
  | Plan | Optional. If **Project** is set to **All**, this parameter will be dimmed.If **Project** is set to a specific project:If you select a specific plan, the notification applies only to this plan.If you select **All**, the notification applies to all plans under the project, and the **Service** parameter will be dimmed. |
  | Service | Optional. If **Plan** is set to **All**, this parameter will be dimmed.If **Plan** is set to a specific plan:If you select a specific service, the notification applies only to this service.If you select **All**, the notification applies to all services under the plan. |
  | Include offer | Optional. Indicates whether the notification threshold includes the coupon usage. |

#### Deleting a Spending Notification

Go to **Account center** > **Fees** > **Spending notifications**, select one or more spending notifications, and click **Delete**. In the confirmation dialog box that is displayed, click **OK**.
