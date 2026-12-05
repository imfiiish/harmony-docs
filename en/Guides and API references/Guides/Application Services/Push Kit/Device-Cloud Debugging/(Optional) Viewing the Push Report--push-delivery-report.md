---
title: "(Optional) Viewing the Push Report"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-delivery-report
fileName: push-delivery-report
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Device-Cloud Debugging"
updated: "2026-12-02 11:49:13"
---
# (Optional) Viewing the Push Report

You can check your app's push reports. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, and find and click the desired project in the project list. Then, go to **Grow** > **Push Kit** > **Reports**. On the page displayed, you can view the push details by message and user.

The report data generated on the current day can only be viewed the next day.

#### Push Message Details

You can view details about scenario-specific messages that you have sent in charts and tables. You can select **AppGallery Connect**, **API**, or **All channels** from the drop-down list box to filter the details by channel. You can also filter the details by message type.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/kFzP1gffQR-DKAmMjdCDPg/en-us_image_0000002828550505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBD839ECB53FE642C81A6D87BDEF8998EEBA57A7E078E3A6A1A5523C201F7879)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/eHuOgdZHSRO13fkE7LCCyA/en-us_image_0000002828670437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=2930E97D5BF475AB0A3B27A946DEB1BA7A9598FBF430AA36898570EB81197A5E)

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/bVKFUeRMSe2_6r0i-7PZ2w/en-us_image_0000002800270548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF17673344FB9382C37A46E949A74D53BD1F3C54DD455D73EC578EEC928EF30) next to **Custom** to customize columns displayed in the push message report. By default, the following columns are displayed: **Date**, **Type**, **Requests**, **Sendings**, **Deliveries**, **Displays**, **Tappings**, **Delivery rate (%)**, **Tap-through rate (%)**, **Discarded for silent devices**, **App uninstalled**, **Invalid token**, and **Notification disabled**. You can select the **Select all** check box to display all columns, or click **Reset** to display only default columns.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/hfdNMccKSCiL9Aot-ljs-Q/en-us_image_0000002800110614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=A41AE84C436DAF3CA87FF490C86DC920AB6337CBCF27BE3673DDB0D4B8A478D4)

The data items in the report are described as follows:

- **Requests**: estimated number of devices covered by the push task.
- **Sendings**: number of messages actually sent to devices, which equals the number of requests minus the number of messages that do not meet the sending conditions.
- **Deliveries**: number of messages actually delivered to devices.
- **Displays**: number of messages displayed in the notification panel.
- **Tappings**: number of messages tapped by users.
- **Delivery rate (%)**: percentage of delivered messages to sent messages.
- **Tap-through rate (%)**: percentage of taps to displays.
- **Discarded for silent devices**: number of messages discarded because the target device has not connected to the Internet for over 30 days.
- **Discarded due to frequency control**: number of excessive messages discarded because the number of messages sent to the target device exceeds the upper limit.
- **App uninstalled**: number of messages that are not delivered because the app on the target device has been uninstalled and not reinstalled.
- **Invalid token**: number of messages that are not displayed because the token is invalid.
- **Notification disabled**: number of messages that are not delivered because the app notification function is disabled on the target device.
- **Message overwritten**: number of to-be-sent messages that are overwritten. Only one to-be-sent message is kept. Other to-be-sent messages will be overwritten and not be sent.
- **Others**: number of messages that are not delivered due to other reasons, for example, the push link cannot be accessed normally.
- **Expired**: number of messages expired because the target device is offline and does not go online in the message validity period.
- **Cached**: number of messages that are still in their validity periods but the target device is offline.
- **Undelivered**: number of messages that are not delivered to devices.

Messages that do not meet the sending conditions include the following: **Discarded for silent devices**, **Discarded due to frequency control**, **App uninstalled**, **Invalid token**, **Notification disabled**, **Message overwritten**, **Others**, **Expired**, and **Cached**.

#### Target User Details

You can view details about target users as well as statistics about active users, new users, and total users by time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/EgZ4gE58RJmve84ijmIoXQ/en-us_image_0000002828550507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=C319FCFB6538BE93A43229653D8AE66B2F5F566182D333496758DFEDBD3A4240)

The data items in the report are described as follows:

- **Daily active users**: number of users whose devices connect to the Push Kit server on the current day.
- **Daily new users**: number of users who newly install the app on the current day. If a user uninstalls and reinstalls the app, the user will not be counted.
- **Monthly active users**: number of users whose devices connect to the Push Kit server within the last 30 days.
- **Total users**: total number of users who install the app.
