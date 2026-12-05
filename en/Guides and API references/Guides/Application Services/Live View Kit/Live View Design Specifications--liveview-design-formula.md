---
title: "Live View Design Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-design-formula
fileName: liveview-design-formula
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit"
updated: "2026-12-02 11:48:14"
---
# Live View Design Specifications

Live view notifications sent by your app must comply with the live view design specifications. Implementations that do not comply with the design specifications will not be granted the formal permission. After the live view feature is launched in your app, any action that violates the specifications will be regarded as a [violation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-introduction#penalties-for-violations).

- The lifecycle of a live view cannot exceed 8 hours. After 8 hours, the system considers that the live view has terminated.
- To ensure the timeliness of the live view content, you need to update the live view promptly. The system automatically adjusts the live view display in the following scenarios:
  - If a live view hasn't been updated for over 2 hours, its capsule display will no longer appear in the status bar or on the lock screen, but it will remain visible in the notification panel.
  - If a live view hasn't been updated for over 4 hours, the system will deem it terminated and remove it from all display entries.
- Content design requirements for live view widgets and capsules:
  - Do not display any information involving user privacy.
  - Do not use live views for marketing or advertising purposes.
- To ensure that the live view can be restored after a device reboot, the system persists live view data and automatically deletes it when the live view is terminated.

#### Design Principles

A live view aims to provide users with simple, convenient, and clear notification content, interaction, and visual presentation. Its design must comply with the [live view design principles](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section1181711415233).

#### Template Rules

A live view supports both widget and capsule modes, offering a more visual and streamlined presentation of key information. When designing a live view widget and capsule, you must comply with the specified rules. You are advised to use the following templates for different scenarios. If these templates cannot meet your business requirements, you may customize your own template.

- [General Widget Templates](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section1598402815257)
- [General Capsule Templates](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section198971755122812)
- [Lock Screen Templates](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section168294023217)
- [Ultra-Long Text Display Rules](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section938445193413)

#### Node Design Requirements for Different Application Scenarios

When designing live view nodes for a specific scenario, ensure that the following requirements are met. If certain nodes are not listed here, you can add them based on your business needs, preferably by referring to the node design templates.

- Important live view updates should use high-priority alerts such as ringtone or vibration, which can be set through the mute parameter for cloud-side updates and through the isMute parameter for device-side updates. In addition, you can configure the animation for capsules on the status bar to notify the user, through the remind parameter of capsules (only supported for cloud-side updates).

#### Instant Delivery

In the instant delivery scenario, you are advised to support user orders that can be completed within 8 hours. For scheduled orders, a live view should be created from the rider's pickup event or any subsequent node. The node design requirements are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Pending payment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/k8acyRPfRsyWU_qVdCiv9Q/en-us_image_0000002828550321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3B0FEAEEE5532BAC7D8F9F6914BCF2878F5C17BD1B28F37D34EACC764D48AA5) | The **To pay** status should be displayed for no more than 5 minutes. | When a user successfully cancels an order, terminate the live view immediately. |
| To be accepted by merchant | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/PGfHFdIIR8WKS-ONz_hKuA/en-us_image_0000002828670251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EA124FA3F8421841FA7F53C946396EA3E7F5B39E32F4C015B52D9AB601A7979) | N/A | When a merchant cancels an order, notify the user of the order information change in a timely manner. |
| Accepted by merchant | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/LYD89RtOR5SyLdbSr12TqQ/en-us_image_0000002800270360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0472648647C4F859A18EB30A0988CD15987830A352F2DB8963B2247187A1B2CC) | Reminder mode: Set it to ringtone or vibration, and enable the capsule position takeover animation. | N/A |
| Rider picking up the order | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/rN9WCxdoR0uMaLy9jz3Nww/en-us_image_0000002800110428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=C652A586517808FA900DA2D48EA34FAE7D95D69691D0B104DBE9BDE5835884E4) | N/A | N/A |
| Rider arrived at store | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/vnqK9W-wR3G3jDXwTof1sA/en-us_image_0000002828550323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=4051121B6D02C2BA8CF48A3D92081D5F8F89A2B36DE9CA0C8983F2B1A11DA14A) | N/A | N/A |
| Delivery in progress | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/u8HaftFxRHqcOWEX5xRDkw/en-us_image_0000002828670253.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=63DCE03A8BDC6B8AFC970DF8273A1EFE6F632A3CE0E629F2C6A2EAC521713EFC) | N/A | N/A |
| Delivered/To pick up | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/ojNbF5XCS_K-vB29IlSxlA/en-us_image_0000002800270362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5FC00DEE6140C217198B84B4D07A8CD74D92BD354D3F15311B85503F08AD49E) | ● Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. ● Status removal: The **Delivered** or **To pick up** status is displayed for up to 5 minutes. Upon direct handover, the status is removed immediately. | N/A |

#### Ride-Hailing

Ride-hailing can be divided into two categories based on whether a user departs immediately: immediate ride-hailing and scheduled ride-hailing.

In the ride-hailing scenario, a single live view can be updated up to 30 times every 5 minutes and up to 180 times per hour on each device. The node design requirements are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Requesting a ride | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/tGtsGbj6R2Cj2BFXqaglDA/en-us_image_0000002800110430.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE67202548941AAECD8C27EE3BA03DB2BFEDBD0366845E371DF1438698E23888) | N/A | ● When a user successfully cancels an order, terminate the live view immediately. ● In the case of scheduled ride-hailing, create a live view via the cloud 20 minutes before the scheduled departure to remind the user. |
| Queuing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/9Co1RkpURCO2zR16Wt5A3w/en-us_image_0000002828550325.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CDF4A2E1CB27C074AB125CF426D6F1B0E2DFAC3FBD4C3F74B4416489D8E3DC2) | N/A | N/A |
| Driver completing previous trip | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/DT5jkDNgSw2x3T39bYM-Vw/en-us_image_0000002828670255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=9181705537FDFB8CDE152CD84FD32912F0A613BB432A9162FF7F74FBBFC21B64) | N/A | N/A |
| Driver en route | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/8L89-SYeQNOQich5VuAu2g/en-us_image_0000002800270364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E56CAE5DEC3DEFA1DEB05968C3753D4CF58470F01D0C08BC154A1745A15630D) | Reminder mode: Set it to ringtone or vibration, and enable the capsule position takeover animation. | In the case of order cancellation by the driver or driver reassignment, update the live view, set the reminder mode to ringtone or vibration, and configure the dynamic effect of automatically expanding the capsule into a floating widget to promptly remind the user. |
| Arriving soon | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/OWDs9u3QROql4HFhSIenUA/en-us_image_0000002800110432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9F2C37DF35B27277F4AF018F645859A409BE761B852525A84A1C798BD3C3F10) | N/A | N/A |
| Driver arrived | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/TszLASa4Qe6zJMAi3RF28w/en-us_image_0000002828550327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C3324A2A0DA49BCC554DD175FB66B9DF08A2CF807862906851CD94786F1D660) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | N/A |
| Heading to destination | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/xyCXxOFJS4CAMwLxeViGvQ/en-us_image_0000002828670257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0085FDBE45F0D102036B952303B5282C1C113F679EB995783DA20A6C9D95549F) | N/A | N/A |
| Trip completed | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/0xhxr9ZaRYGm-zKzd9owEw/en-us_image_0000002800270366.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=21C794E20E937BA3F1395E6C45D6131AF8B8327BF0DFDF3B8614A0EF72C0812A) | ● Reminder mode: Set it to ringtone or vibration, and enable the capsule position takeover animation. ● Status removal: The **To pay** status is displayed for up to 5 minutes, and is removed immediately upon successful payment. | N/A |

#### Meal Pickup

The node design requirements are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Order placed | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/eptJb4QGRleWRWLcRZkkEg/en-us_image_0000002800110434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECE3F39ED24E57ADF5B74468D3C247353718D6EABBF87D1DC60E4A74B656A931) | N/A | When a user successfully cancels an order, terminate the live view immediately. |
| Meal in preparation | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/WZ-fXXJ1TXGdPnW9ohiJYA/en-us_image_0000002828550329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=295C5C2127D9C02B350453CA3598983B151F3F6312E630006C54501958FC9E26) | N/A | N/A |
| Meal ready | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/E0DxqV48ReeSP38DeYtulQ/en-us_image_0000002828670259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=878D2656FEAA8259733ABA989C2E1F99E2378650276933ADDB22ECEF93C06CDE) | ● Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. ● Status removal: The **To pick up** status is displayed for up to 15 minutes, and is removed immediately when a user picks up the meal. | N/A |

#### Queuing

**Queuing for a meal:**

The node design requirements in the scenario of queuing for a meal are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Queuing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/X02NVA7ERO-NnW8rUz5KTA/en-us_image_0000002800270368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=398BD6F56DD69B4DB158F2CA32BCBCF38DB31F84D1E9E364490FBEF0E153BF75) | N/A | When a user successfully cancels their place in the queue, terminate the live view immediately. |
| Coming up | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Nbs_RSRwTUeX-fd-pqyGgA/en-us_image_0000002800110436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9BC84BE6236D6386FA5F916A342F197767C13F02746D93AEFC6D3CC60D59A76) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | N/A |
| Your turn | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/O4Jh6xRZTm2ufITd6pobNw/en-us_image_0000002828550331.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E9B53597C4B399A6691B013D42625CC92C82BFAD7AD6DE354B656D12FD8246) | Reminder mode: Set it to ringtone or vibration, and enable the capsule position takeover animation. | N/A |
| Missed turn | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/nMYwlachR1WODsfbo_PdMA/en-us_image_0000002828670261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F373C3011F49525955BD7BA3A653395D21920EEEA9D4BAF4BDF27B842480F7C) | Status removal: The **Missed turn** status is displayed for 5 minutes. | N/A |

**Queuing in the bank:**

The node design requirements for the bank queuing scenario are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Queuing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/6-4GVhPURPWWvA3M-22RBw/en-us_image_0000002800270370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF3ECCA62A349FC3E7C5F0FD92D8A5D772327C4C08234AEC9B7EC62B1676DC73) | N/A | ● When a user successfully cancels their place in the queue, terminate the live view immediately. ● In the case of scheduled queuing, display the live view 30 minutes before the scheduled service time to remind the user. |
| Your turn | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/YJtwGYsDT9SoSFGzneNcDw/en-us_image_0000002800110438.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA71B99A1B7A952EA6DBD42897365C60185F77D68263C1C055D0BB10FEB004BF) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | N/A |
| Missed turn | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/txkXpZc2Shmnvm5QpD689w/en-us_image_0000002828550333.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBF85572C866F99622B110F658BABDC7209A78114AF14ADACDCFB821B65FCD57) | Status removal: The **Missed turn** status is displayed for 5 minutes. | N/A |

#### Timing

You are advised to support timing sessions that last no more than 8 hours. The live view can only be created and updated on the device side. The node design requirements are as follows.

| **Node** | **Design Template** | **Special Consideration** |
| --- | --- | --- |
| Timing in progress | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/TCJEZly2T9evApBa6K4dDA/en-us_image_0000002828670263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F1FA0EF72C0BC0EC7E68BCCF04A975230D689727F15BC7A7A8411572F961474) | ● The auxiliary area of the card must clearly indicate that the timing is in progress, and must not display any content that could cause confusion about the current status. ● When a user actively or passively stops timing, terminate the live view immediately. |
| Paused | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Z-3XtIp1Sb6wrlLCN0gKKg/en-us_image_0000002800270372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED917BCC215DFCAB81173773AC66AD953B744E62F041F400E7D2269FA3B897CD) | The auxiliary area of the card must clearly indicate that the timing is paused, and must not display any content that could cause confusion about the current status. |

#### Air Travel

Display the live view 3 hours before the scheduled departure in the air travel scenario. The node design requirements are as follows.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Not checked in | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/X_vFUyY2QZycibUwFsG6XQ/en-us_image_0000002800110440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC448D73E0457A3D7A7D79CEEC7C7C5EFC107E41296B71E74C54E8425378DB4A) | If online check-in and seat selection are not supported, remind the user to check in at the airport. | ● In the case of a ticket refund or rescheduling initiated by the user, terminate the current live view and create a new one based on the updated flight itinerary. ● If a user is only tracking a flight, display a live view to notify the user of key updates about the flight, such as boarding, departure, arrival, delay, and cancellation. |
| Checked in | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/XeWyx4meS8m_uXvvBfT-tA/en-us_image_0000002828550335.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=F88170899C59D777BE8CBFE79DA83DADEF0250DB84ACDDD8F1539A8A0C8A5419) | N/A | In the case of seat number changes, update the live view in a timely manner to display the new seat number information. |
| Boarding started | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/F-fh9xoPSkGdKPXNP3W33w/en-us_image_0000002828670265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F0EB25C568D6AAEC116337E8B1998E1F51C942F0EEE9FBFF5AA602916C674B0) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | N/A |
| Last boarding call | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/ZK24R3q8QIqZHaaJI2J_vQ/en-us_image_0000002800270374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1588EAC41DB24AA635DCB00A40FC92D28FB516A4187DCDE541AA56139B6028E4) | If a user has boarded the plane, this node is unnecessary. | N/A |
| Boarded | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/0rM7rGwAQRW-Lq6XzaKGuQ/en-us_image_0000002800110442.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=814B81CA43FFDC5BC2EA4B724FB61B9DC9A8EB494511980FBCCD004E2BAD7713) | N/A | N/A |
| Departed | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/eOpFYqz5RKy0eqwwjpR4Bw/en-us_image_0000002828550337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB36D49BA1598C5C6B748FE061E25FA7FB86C6D7A3B63EB9718D1BC3F17F446E) | N/A | N/A |
| Arrived | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/dIMfWDScTWSltHMoEl9W1Q/en-us_image_0000002828670267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE52B76DD0B94C7780D84940BBB93F6F95926096682F34F049D05F1E6E853B58) | Status removal: The status is removed immediately for trips without checked baggage. If a user checked baggage, the status will be displayed for 30 to 60 minutes. | N/A |
| Delayed | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Bz_egWM5SfyVFb_ZrGxjxg/en-us_image_0000002800270376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5A81A1B45ED5132A81137E2E4456F0C21002DB2550078CB5991A363E5A4E251) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | In the case of delays, update the information in the extended area to notify the user of the delay and estimated departure time. |
| Canceled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/U0DFkoR2Qriu2fssQUPlGQ/en-us_image_0000002800110444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=450C6F53F3D04268413C3A05286F3BADA96130662F205537DA867F1214FBD2E1) | ● Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. ● Status removal: The status is displayed for up to 30 minutes. | Also provide live view solutions for the following special scenarios: flight cancellation, connection, return, unscheduled landing, loss of contact, and accident. |
| Boarding gate changed | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/kO5U__5YSBGGd-rYemMaPQ/en-us_image_0000002828550339.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=64AD069B27EB3EEFFA49DB88534688B2893FAD450B56109E37E1161B7434EDAD) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | In the case of boarding gate changes, update the live view in a timely manner and set a reminder to notify the user of the new boarding gate information. |

#### Rail Travel

Display the live view 1 hour before the scheduled departure.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Planned departure | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Ru20MPDBQKipIynjPenUhQ/en-us_image_0000002828670269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7A5A0C57B38E0CDFB7C0A967A68DEF290A932E51EAC0410DB539A2177B865CC) | N/A | ● In the case of train delays, update the live view to notify the user of the delay and estimated departure time. ● In the case of temporary train stops, update the live view to notify the user of the stop and related key information, such as the reason and estimated departure time. ● In the case of train cancellation, update the live view to notify the user of the cancellation and related key information. ● After a user reschedules their trip, display the latest itinerary in the live view and remove the outdated trip. ● After a user cancels their trip, terminate the currently displayed live view. |

#### Shared Rental

You are advised to support shared rental sessions that last no more than 8 hours.

| **Node** | **Design Template** | **Node Constraint** | **Special Consideration** |
| --- | --- | --- | --- |
| Pending payment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/bVpe_J25RBS-OhUQVr0t5g/en-us_image_0000002800270378.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED28F4C4A3C69FAB8D49D01D0F68E213687F97ACE31C2DBBFE713E1D7982CA5D) | N/A | When a user temporarily pauses a rental, notify the user of the rental status change in a timely manner. |
| Rented | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/AjJ0YNxiSDaiZaE3nFvSKA/en-us_image_0000002800110446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=511006313BE7F9E282A5846715150DEE63B7CD2652A717DFD670825282D50165) | N/A | N/A |
| Rental error | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/P-TtcasGRH2MFEJ3XiO4ow/en-us_image_0000002828550341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CD2A6B2B6D5C024B62F01EC6DA2E5A035C88D1FB699DAC72D2C594913CBC88D) | Reminder mode: Set it to ringtone or vibration, and configure the animation of automatically expanding the capsule into a floating widget. | In cases where an item cannot be rented due to a malfunction or other reasons, notify the user in a timely manner. |

#### Workout

| **Node** | **Design Template** | **Special Consideration** |
| --- | --- | --- |
| In progress | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/ZqATPRTnQyqNl256nSgu7g/en-us_image_0000002828670271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=811FE3BF84814FC99EA983DF8253B377778CA81B489BCB3FF5F080266FB5DA0C) | When the workout is interrupted or paused, notify the user in a timely manner. |
| Workout paused | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/5ZsGiPVXQw2Eb6cHcXCNAQ/en-us_image_0000002800270380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=E47626719E1256A9BF790CDE47CA3BAA259674F9FF86C9FDAC58A8113835DA41) | When an anomaly is detected during the workout, notify the user in a timely manner. |

#### Navigation

| **Node** | **Design Template** | **Special Consideration** |
| --- | --- | --- |
| Navigation in progress | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/5zvhM5clQ8CEJdX76-h1uQ/en-us_image_0000002800110448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=1921D647079855DE01A29A557A0D014958DD8197D5BBF0A32B20203527CB37DB) | Upon route changes, notify the user of the latest route in a timely manner. |

#### Clock-in/out

| **Key Information to Be Displayed** | **Special Consideration** | **Key Node Requiring Notification** |
| --- | --- | --- |
| ● Clock-in/out location information ● Clock-in/out deadline | ● When a user enters the clock-in area, display a live view to remind the user to clock in promptly. ● When a user leaves the office area, display a live view to remind the user to clock out promptly. ● After a user completes clock-in/out, terminate the live view in a timely manner. | ● Clock-in/out reminder ● Clock-in/out succeeds |

#### Express Delivery

| **Key Information to Be Displayed** | **Special Consideration** | **Key Node Requiring Notification** |
| --- | --- | --- |
| ● Pickup location ● Number of packages to be picked up | ● When a user who has a package to pick up is near the package storage location, display a live view to remind the user to pick up the package promptly. ● After the user picks up the package, terminate the live view in a timely manner. | ● Pickup reminder ● Pickup completed |

#### Progress Indicator

| **Key Information to Be Displayed** | **Special Consideration** | **Key Node Requiring Notification** |
| --- | --- | --- |
| ● User operations (for example, uploading, downloading, importing, or exporting) ● Progress percentage | ● If the upload or download process is interrupted due to user actions or unexpected errors, the interruption must be communicated to the user promptly. ● The completion of key progress milestones must be communicated to the user in a timely manner. | ● Progress interrupted ● Progress completed |

#### Live Scores

| **Key Information to Be Displayed** | **Special Consideration** | **Key Node Requiring Notification** |
| --- | --- | --- |
| ● Match name and session ● Team names ● Live scores ● Match time | ● When the match is interrupted or paused, or resumes, notify the user in a timely manner. | ● Match started ● Match paused ● Match resumed ● Match ended |

#### Financial Trading

| **Key Information to Be Displayed** | **Special Consideration** | **Key Node Requiring Notification** |
| --- | --- | --- |
| ● Stock code, stock name, and buy/sell quantity ● Real-time price curve ● User operations (such as order placement for buy/sell) ● Order price, current price, transaction price, rejected orders, and other information | ● When a buy/sell order is submitted, notify the user promptly. ● When an order is partially executed, notify the user promptly. ● When an order is fully executed, notify the user promptly. ● When an order is rejected, terminate the live view in a timely manner. | ● Partial or full execution ● Order rejection |
