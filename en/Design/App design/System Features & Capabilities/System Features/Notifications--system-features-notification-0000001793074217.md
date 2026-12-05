---
title: "Notifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-notification-0000001793074217
fileName: system-features-notification-0000001793074217
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2025-10-31 08:49:04"
---
# Notifications

Notifications, as a vital system feature, allow users to promptly receive new messages, helping them efficiently handle tasks.

#### Design Principles

- Provide valuable notification content for users.
- Avoid sending notifications with the same content to disturb users.
- Use the standard layout instead of the complex custom layout to ensure seamless user experience.
- Do not use notifications as gadgets or advertising boards.
- Do not forcibly change the notification attributes for commercial purposes (for example, forcing pinned notifications on the top in the form of live views), which can degrade user experience.

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.76088081557958508682154975867686:50001231000000:2800:B3A1D949A0335313150DDB5D703C91A2C1DF574353A0AE9338068892157BF90F.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.12155969321722780817165150024714:50001231000000:2800:DC06D512469DC33599CE37354D238E53F3425948CFEFE3CB968538F3F6235F5D.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.26419491837063153121536653527150:50001231000000:2800:DB7684EF9A99CA738B038574A932EE6888C15547AC70C3C7E357A456E39C6292.png) |
| Do not customize the complex layout that compromises notification consistency. | Avoid using notifications as gadgets or advertising boards. | Do not forcibly pin notifications to the top. |

#### Notification Details

#### Single Notification

**The basic elements of a single notification comprise the icon, text in different levels, and timestamp.**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.21096706764049714466531662678319:50001231000000:2800:3202E9F25546209BB814A0DDF96FB7E5B0107D2C990282B2D6E3F53E17A849BD.png)

**Notification Elements**

1. Notification icon: indicates the function and type of a notification. The system retrieves the icon from an application or an atomic service in a unified manner.
2. Notification title: succinctly summarizes the notification content or describes its purpose. Do not directly use the application or service name as a title.
3. Time: indicates the time when the notification was sent. The system displays the time by default.
4. Content detail: provides a description of the content or offers supplementary information. A maximum of three lines can be displayed; if the text exceeds this limit, truncate it using an ellipsis (...).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.60361533989032156157145535077218:50001231000000:2800:60C3CB57F812280E5D0369D7914547D449071EE0BF6E6527038F30A8C3724277.png)

**Interaction Rule**

Tap the entire notification to go to the details page.

#### Multiple Notifications

**If an application sends multiple notifications, the notifications in the same partition must be set as a combined notification.**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164902.51039590433490063288133938183395:50001231000000:2800:6697845DE445C6572EEA7345CC2A0E5538D229AFA0F8D53BBA3A69689EA2B937.png)

**Collapsed view**

1. Notification icon: indicates the source of a group of notifications. The system obtains the icon of an application or an atomic service in a unified manner.
2. Notification content: contains titles and content details of the latest three notifications.
3. Time: indicates the time when the latest notification was generated.
4. Number of collapsed notifications: indicates the number of collapsed notifications. If the number exceeds 3, + N is displayed.

**Expanded view**

5. Title area: displays the icon, name, and collapse arrow of a group of notifications.

6. Content area: displays the title and content of each child notification.

#### Template Styles

#### Styles for Common Notifications

By default, the three-line common notification style is used.

|  |
| --- |
| **A single notification** |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.00770806289419993397027534935867:50001231000000:2800:99603AB84D797388A6B08743D04050E74198D8967BC7ECE952DC15392DDCDAB1.png) |

|  |
| --- |
| **A single notification with content exceeding three lines** |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.72631690116200963226925052295764:50001231000000:2800:A3FC27087443E4AFE148CF8B914620B0CBF57E36BA51597DA27BFDB4F53185E8.png) |

#### Styles for Notifications with Image Previews

Use the following styles for notifications with image previews:

- Use square-shaped images with high resolutions to avoid cropping issues.
- Use images that are closely related to the notification content.
- Avoid using an image that is the same as the application icon.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.08166572085742658182862322098973:50001231000000:2800:BB2685B42677358213398F033F5CE09A93DAD1079343124319591F8727E07B6B.png)

#### Style for Communication or Dialog Notifications

This style is applicable to communication or dialog notifications. The user profile picture is typically displayed on the left.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.29445787964625713127578166803537:50001231000000:2800:CE9715709476524D2625C10A6180001DA55E0788E08440F8B168D81E7E029740.png)

#### Style for Multi-line Text Notifications

This style is applicable to the notifications whose text content needs to be displayed in different lines.

A maximum of three lines of content can be displayed. Excess content of each line is truncated by an ellipsis (...).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.92292890891064030504445954175425:50001231000000:2800:FC80A59FFE5E13AC298B99BB04CDA15C8017B7368DAB245CA959D83D7D5A2569.png)

#### Notification Scenarios

**Notifications can be sent to users via different channels in different scenarios. To customize the notification experience, configure the notification scenario before sending the notification.**

For details about the development guide, see [Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-kit-introduction).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.88062088136305239153395542624640:50001231000000:2800:AB4ABCB0392E54A7BC9F1A72B9F7B9E7B1432333D763DFCB8D0DD396FC63353B.jpg)

1. Notification panel: displays notifications sorted by category and timestamp within each category on the notification browsing page.
2. Lock screen notification: displays only the notifications received during the current screen lock period on the lock screen. By default, the bottom icon and the number of notifications are displayed; however, the notifications can be expanded into a list for further viewing.
3. Banner notification: displays banner notifications on top of the screen for 5s. Its height varies depending on the display state: three lines in non-immersive mode and one line in immersive mode.
4. Application icon badge: indicates that the application or atomic service has a new message. Note that this message may differ from the content displayed in the notification panel and is defined by the service provider.
5. Notification icon: displays the icon in the status bar and on the AOD screen.

#### Notification Panel

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.13830558706179768227567064373585:50001231000000:2800:CB87D72A6E0F7B8C4E636F1B206CC587DAC2789D719FC7DE63E536D96E6B8D20.png)

1. The live view is displayed on the top of the notification panel. Notifications in the same partition are sorted by creation time.
2. Important notifications, including social communication notifications and service reminders, are displayed behind the live view and sorted by timestamp in an area.
3. Content information notifications are sorted by timestamp in the More area.
4. Notifications are displayed in the notification panel by default. You do not need to configure it for an application.

#### Lock Screen Notifications

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.80986546513312396059213610863619:50001231000000:2800:74418466D2A6F1C0923DD1A973B5E6C4CA9E1BF1AE57058D7AEFA5EBB930E2C2.png)

- Only common notifications received during the current screen lock period are displayed on the lock screen.
- If you enable the function of displaying previews when the screen is locked, the notification content will not be hidden.
- Users can configure whether notifications for an application can be displayed on the lock screen. Lock screen notifications are controlled by the notification mode in the notification settings.

#### Banner Notifications

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.92912934119657174684419877086730:50001231000000:2800:AC8A9D610C7E0EFB620D02263B95EAD92AD63F27061704595B1041E692AB4F2D.png)

1. Banner notifications are highly informative and take effect only for applications with the banner notification mode enabled.
2. Banner notifications are usually displayed only for 5s at the top of the screen. However, banner notifications for incoming calls and alarms are displayed for a long time.
3. If multiple banner notifications are received, only the latest one is displayed.
4. Three-line height of the secondary text is displayed for banner notifications in non-immersive mode.
5. Only one-line height is displayed for banner notifications in immersive mode.

#### Application Icon Badges

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164903.79651943554361350560113529133561:50001231000000:2800:1ACADD0EABF05B0ADC5FAE2EE277CEA7FCE4495BDB693117583672A9125E5737.png)

- The application icon badge on the home screen is a numbered badge.
- The badge indicates the number of new application messages, which may not be notifications.
- A maximum of 99 + can be displayed on the numbered badge.

#### Notification Icons

- Notifications are displayed as icons on the status bar or other designated areas. The icons are the same as the notification widget icons.
- The notification icon is an icon of an application or a service obtained by the system.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164904.22497788709122359887924425182523:50001231000000:2800:724C0BDEAC1439C571928D4C88AEDC8D0BCF8B265740B846A4BAB1BADA36B82F.png)

#### Ultra-Long Text Display Rules

#### Notification Title

- The title can contain a maximum of 22 English characters or 15 Chinese characters. It is advisable to display entire strings for optimal clarity.
- Line breaks are not allowed. If the content cannot be fully displayed in one line, it is truncated with ....

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164904.12538339107803736799595991519420:50001231000000:2800:A3E0F8210B36DEE61845A4441D9D98DAC22C7213E10E342304A96C228519B762.png)

#### Notification Content Details

- The content details can contain a maximum of 84 English characters or 57 Chinese characters. It is advisable to display entire strings for optimal clarity.
- A maximum of three lines can be displayed for the content details. If the content cannot be fully displayed in three lines, it is truncated with ....

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164904.94685912841633081114435229938990:50001231000000:2800:10BC72CAAFE6E20404B08A85C9AF887785D9F94523177F4A998B0816BC509613.png)
