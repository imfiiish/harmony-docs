---
title: "Enabling Service Notifications and Selecting a Subscription Template"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-noti
fileName: push-as-service-noti
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Push > Pushing Account-based Service Subscription Notifications"
updated: "2026-11-19 02:50:25"
---
# Enabling Service Notifications and Selecting a Subscription Template

#### Function Description

To give your users a better service experience, Push Kit allows your atomic service to provide the account-based message subscription function for users.

With Push Kit, your atomic service can initiate a subscription request to a user who has signed in using their HUAWEI ID based on the selected subscription template. Only after explicit user approval can your atomic service send messages to them.

Service notifications can be displayed at various locations such as the lock screen, notification panel, banner, and Assistant·TODAY.

The following table lists concept images for these display forms. The actual implementation may differ.

#### Service Subscription Notification Message Types

#### One-Time Subscription Notifications

One-time subscription notifications are designed to fulfill notification requirements for subsequent service stages following a user's interaction with your atomic service.

You can call the [serviceNotification.requestSubscribeNotification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-servicenotification#servicenotificationrequestsubscribenotification)() API in your atomic service to display a subscription authorization pop-up for users to allow a specific service notification. Then you can send this subscription notification at any time once. Users can subscribe to and unsubscribe from each message separately.

Since HarmonyOS 6.0, the one-time subscription pop-up supports the option **Always allow**. After a user selects the option **Always allow**, the subscription will be added to the settings page of the atomic service. In this way, no pop-up will be displayed when you call [serviceNotification.requestSubscribeNotification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-servicenotification#servicenotificationrequestsubscribenotification)() the next time and the previous selection will be retained. To modify the selection, users need to access the settings page of the atomic service.

#### Long-Term Subscription Notifications

This message type is officially supported since HarmonyOS 6.0.

One-time subscription notifications can meet most service scenario requirements for atomic services. However, in public service domains, there are cases where one-time subscriptions are insufficient, such as electricity bill reminders, call fee top-up notifications, and credit card payment notifications, which require recurring message delivery. To address such needs, Push Kit provides long-term subscription notifications. Once a user makes a subscription, you can send multiple messages over time.

You can call the [serviceNotification.requestSubscribeNotification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-servicenotification#servicenotificationrequestsubscribenotification)() API in your atomic service to display a subscription authorization pop-up for users to allow a specific service notification. After a user subscribes to a long-term subscription notification, the subscription will be added to the settings page of the atomic service. To modify the selection, users need to access the settings page of the atomic service.

Currently, long-term subscription notifications are available only to public services such as government, banking, and medical services. Future support will be extended to other public service sectors.

#### Enabling Service Notifications

- Before enabling service notifications, ensure that Push Kit has been enabled for your atomic service. For details, please refer to Preparations.
- Ensure that the category, tags, and qualifications have been configured for your atomic service. The platform will manage templates and permissions based on the certified category tag.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Apps and atomic services**.
2. Select the atomic service for which you need to enable service notifications.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/NK5j2PbGSiOJ2cy9hQdSrw/en-us_image_0000002369106556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D468FDECD587C41C1AA102BCCE7FFE078D938E34D6757AE609DA5684387E197)
3. Go to **Grow** > **Service Notification**. Then click **Open Now**.
  You can also find the entry to **Service Notification** from the **All functions** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/VImbzmo9QpSPyOWX6P9dgA/en-us_image_0000002369106560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D937B3C5AF3925E15CE7DDE2E917604B4BB357FAAEFE89FB32D12BD2D184109)

#### Selecting a Subscription Template

1. Click the **My Templates** tab and click **selections**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/08kkyKJJTvCWFayrQM3BGg/en-us_image_0000002369266428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=A51C61C83A3A681610E41F4993907365F2F0DB8C11DC301CDA5A58213B268292)
2. On the **Template library** tab page that is displayed, only templates that are available to the current atomic service (matched based on the certified category tag) are displayed. Select a one-time subscription notification template or a long-term subscription notification template as needed, and click **selections** on the right.
  If there is no matching service scenario template in the template library, sign in to AppGallery Connect, click the **Template library** tab, go to the bottom of the template list, and click the message indicating that no template found. Submit a new template request.
3. View basic template information in the **Basic Info** area and configure message details as needed in the **Message Details** area of the **Template Details** page. The message card preview based on your configuration will be displayed on the right. After finishing the configuration, click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/-3_6Fg5wSRaTUGLjE5mK3w/en-us_image_0000002369266432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACE5960AA3CD7BB6E0D211785FBBC997B3712F01C17B3B54BDC8B3E6E4115A87)
  - Basic Info: basic information about the template, including the template ID and description.
    - Template ID: ID of the subscription notification template.
    - Template Title: The title will be displayed in the subscription pop-up and subscription notifications.
    - Support for system notifications: If the template supports system notifications, atomic service subscription notification messages can be displayed on the notification panel and lock screen.
    - Notification Frequency: The one-time subscription option indicates that the user authorization covers only one message delivery. The value long-term subscription option indicates that the subscription remains valid for multiple future message deliveries, without requiring the user to subscribe again.
    - entrances: default message entrance.
    - Template Description: purpose of the template. The template description will not be displayed in the subscription pop-up or subscription notifications.
    - Sending device: device types supported by the template.
  - Message Details: including the template parameters, template subtitle, and scenario description.
    - Template parameters: Each available template has specific parameters. Select the parameters as required.
    - Template Subtitle: A subtitle consists of fixed text and placeholders. Fixed text is non-replaceable, while placeholders are template parameters that you have selected. The final subtitle is composed of the fixed text and placeholders and cannot exceed 1024 bytes. The template subtitle will be displayed on the message card.
    - Scenario Description: application scenario of the message template, which will only be provided for application review and will not be displayed in messages.
  1. Messages on the notification panel display only the content in the template subtitle. If a message is too long, only three lines will be displayed and the last line will be truncated with an ellipsis (…). For details, please refer to Notification Details.
  2. The template subtitle must be accurate and complete, without marketing information, and must fit the usage scenario of the template.
4. Check submission records on the **My Applications** tab page. You can click **View** next to a record to view the review progress. Generally, it takes 3 to 7 working days to review a template. A template would be available when its status changes to **Already approved**.
5. Check the ID and details of the approved template on the **My Templates** tab page.
  The values in the braces {{}} (for example, {{time_1}}) in **Template parameters** and **Template Subtitle** under **Message Details** are the parameters dynamically set when a template-based message is delivered. Ensure that the message to be pushed for your atomic service carries required parameters. For details, please refer to [Pushing Account-based Subscription Notifications](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-send-sub-noti).

#### Deleting and Recovering a Template

1. Each atomic service can apply for up to 50 one-time subscription templates and up to 25 long-term subscription templates. You can delete unnecessary or incorrectly selected templates to free up the quota.
  Click the **My Templates** tab and click **Delete** next to the template to be deleted.
  In the dialog box that is displayed, click **OK** to confirm the deletion.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/91STO4mpT3OTzN9Dgv60bg/en-us_image_0000002369106588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=53EAF96B3EC96EA091C1D264CA9542104711CF4B964343866818D4BB8D878C11)
2. Click the **Deleted** tab and you can see the deleted templates.
3. To recover a deleted template, click **Recovering** next to the template. After confirming the recovery, you can use the template again. After the recovery, the parameter settings of the template will still be available and you do not need to set the parameters again.
