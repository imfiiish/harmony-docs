---
title: "Switch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/toggleswitch-0000001956852745
fileName: toggleswitch-0000001956852745
lang: en
section: "Design > App design > Components > Selection Components"
updated: "2025-10-31 08:47:53"
---
# Switch

A switch enables or disables a feature. For details about the APIs for development, see [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#toggletype).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164752.80363123625943900775700268463972:50001231000000:2800:00B93B09BBB0D5C0E5C98760A2817A4933110E1308D477950C88AD7515AD61E6.jpg)

#### How to Use

The switch is a type of **Toggle** component used to enable or disable a function and indicate its current status. You can choose the switch style in [ToggleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#toggletype).

Explicitly signify the switch status. A switch usually consists of a handle and a slider area. Users can tap the handle to change its position. The slider area displays obvious color feedback, indicating whether the switch is turned on. Even in a customized scenario, the on and off status feedback needs to be clearly distinguished.

**Enhance operation awareness and risk mitigation.** If the switch controls important functions or settings that have great impact, consider adding a confirmation dialog box for users to confirm their selection.

**The interaction of the switch should be simple and intuitive to avoid too many steps or complex operations.** Generally, a switch is used together with a list. In basic interaction scenarios, it is used to enable a function. It can also be associated with and bound to interaction events of other components. For example, a switch can be enabled to allow users to perform operations on other list options. When list items are associated with each other, the inactive list items need to be unavailable.

**The interaction of the switch should be simple and intuitive to avoid too many steps or complex operations.** Users can enable or disable a function by tapping or swiping the switch. If users tap other areas in the list, the system does not respond to the switch operation.

**You can customize switch styles as needed.** You can use the default style and change the color of the basic style. For further customization, such as adjusting the size, corner radius, or handle radius, configure parameters of [SwitchStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#switchstyle12).

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164752.91828849795014800106407180350794:50001231000000:2800:3DC3F2BB2AC1383DBFD18ED61E8D166DF942E205D78310EFAED271328F188A8C.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164752.77318469587204665300991835362961:50001231000000:2800:1A336EF0587C3251F0E375BE562E9324F986902D55CCBCA413E959EBD9875DD6.png) |
| **Enabled by default** | **Disabled by default** |
|  |  |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164752.06863767956687833101420683875472:50001231000000:2800:FA0E31AD208C45F5C9922172F78CF8D7700225E87C6DEEAD6A6EF68F2261E413.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164752.80567167050812852431469781201460:50001231000000:2800:BD17A598CF6858EBD1D9954F85D9ED443FC514B8B4E5C475BF444C122179EAFE.png) |
| **Custom corner radius and colors** | **Custom sizes and colors** |

**Switch on Wearables**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164753.00155649930958552659311991713436:50001231000000:2800:3298F2101EE1C5C8F530D99B6CE3478F4C14BED8A2F85D4D56E6E7E9556E994B.png)

**Visual Rules**

Round watch

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164753.37956398277739572768941204206239:50001231000000:2800:49A8FC57DD8BC05D3E8C03568E6F5F17B49197A817D2017E1E03C8016232D099.png)

Square watch

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164753.16429202578139101467916758356955:50001231000000:2800:E78975BEB250DF3A90D81FAA004BBE7B4060395189CE775854BEEA0ABABBAA0B.png)

#### Development Documents

[Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#toggletype)
