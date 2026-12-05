---
title: "Performing Self-Service Testing and Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-self
fileName: push-as-service-self
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Push > Pushing Account-based Service Subscription Notifications"
updated: "2026-11-19 02:50:27"
---
# Performing Self-Service Testing and Analysis

#### Self-Service Testing

Self-service testing allows you to simulate the scenario of pushing account-based subscription notifications from the server side and generate request payloads for constructing and sending requests.

Each atomic service can send a maximum of 1000 test messages (including messages sent via API calls before the atomic service is released and those sent on the testing UI) per day. The count is reset the next day.

1. Go to **Service Notification** in AppGallery Connect, click the **Self-service test** tab, and click **Add Notification Test**.
2. On the **Notification Test Details** page that is displayed, enter the correct template ID to display the message configuration information of the template. Set parameters as needed and click **Send Notifications** to deliver messages to involved devices.
3. Click **Generating a message**. In the dialog box that is displayed, you can click **copy** to copy the generated content.
  1. Basic Configuration
    - OpenId of the recipient: OpenID of the user who will receive the test message.
    - Template ID: ID of the selected template.
    - Template Title: title of the selected template, which is automatically associated with the template ID.
  2. Message Configuration
    - Template Subtitle: subtitle configured when the template is selected.
    - Parameter Information: including the name, type, and value of each parameter. You can change parameter values based on the format requirements.
4. Click **View** to go to the details page and view the notification test details and test result.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/GSYqVgRySrWRNEjntBhChg/en-us_image_0000002369266484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0172E8E27BB2DBD70B92FB6F00019F532FA65E0B318C019D11B0C73D3EB3917)
5. Click **Delete** next to a test record to delete it if you no longer need it.

#### Self-Service Analysis

Self-service analysis allows you to track the delivery status of specific notification messages and the subscription status of a notification template.

#### Message Tracing

Go to **Service Notification** in AppGallery Connect and click **Self-service analysis**.

Enter a valid **requestId** from the past three days along with the correct **openId**, and click **Inquiries** to view the results.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/GVx_wk62Tl-KsSQZTKNdRw/en-us_image_0000002369106624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=3424AC203C2FA6ED0ACBDADF1EA253CFCE242553F61FAFF458EE88F8223B4F16)

#### Template Subscription Status Tracking

Enter the ID of a successfully selected template along with the correct **openId**, and click **Inquiries** to check the subscription details of the template.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/vFJjOWpfQFm-vVSM07nYIA/en-us_image_0000002369106632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=09AB80F7BF5A5A968D74F49911A1A4DDF9AD6573A0AA879572345B03E716A96A)
