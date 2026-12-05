---
title: "Travel Booking"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation
fileName: multi-travel-accommodation
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:10"
---
# Travel Booking

#### Overview

This topic uses travel booking apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. The following describes how to develop 11 typical pages (the home page and pages for time selection, ticket query, ticket information filling, order submission, etc.) by complying with Differentiation, Consistency, Flexibility, and Compatibility principles of multiple devices. This enables you to quickly and efficiently master the capabilities of one-time development for multi-device deployment and implement features related to travel booking apps.

There are unique designs for core features of travel booking apps in vertical markets:

- Home page supports immersive browsing. A background image is set for the entire page and displayed in full screen, providing a more immersive reading experience for users.
- Time selection page and low price calendar page provide better experience based on the device type. Smartphones support page redirection, and other large-screen devices support calendar pop-ups.
- Ticket query page allows users to filter tickets and locate the target ticket quickly.
- Swiping up to query tickets hides information such as the date, providing immersive browsing experience, so that users can obtain more information.
- The top banner on the hotel details page can be displayed in different effects based on device models, providing better user experience on different devices.

Currently, the following device types are supported: bar-type phones, bi-fold phones (Mate X series), and tablets. The following practices will focus on these product forms and provide reference examples from the perspectives of UX design, architecture design, and page development, helping you develop travel booking apps.

- UX Design describes the interaction logic and common design points of travel booking apps. You can directly use the similar design points in other projects.
- Architecture Design describes a three-layer architecture (including data layer, logic layer, and display layer) with a clearer directory structure for apps.
- Page Development divides a page into different areas (including the top, content, and the bottom) and describes how to use the adaptive layout and responsive layout to implement different UI effects.

Before reading this topic, you need to be familiar with the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) for page development. The following sections describe how to use them in app development.

#### UX Design

For multi-device responsive design guide for travel and accommodation apps, see [Travel and Accommodation Applications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/tourist-accommodation-0000001957241545).

#### Architecture Design

The HarmonyOS project architecture uses a tiered architecture encompassing three layers: product customization layer, basic feature layer, and common capability layer. It provides a clear, efficient, and scalable design architecture. For details, see the logical design in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Page Development

This section describes how to use layout capabilities in travel booking apps to adapt a set of code to multiple devices at the page level. The following describes the layout capabilities used by each page area, helping you develop travel booking apps from scratch.

#### Home Page

The home page provides a ticket purchase window to meet users' requirements for booking tickets and reserving hotels.

- Divide this page into six areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Ke--vhoMQe6SXd1Qpgpwvw/en-us_image_0000002795565504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=48D71DA7271B227CB9AFE886EF6BD5025AF2347627992889487E8F5B973FBBF2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/NY7P4ebdRpW5VuRwdd1aQA/en-us_image_0000002795405566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F5D9524CEFA52C7347F7A7297EEE92E7E7EEE816011BD3B4BC94878C9E10D44) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/e4GQ9ebvQWqd30GyvjNhXw/en-us_image_0000002795565512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8074D1244CABD2C8490AD4E607D77EF5C1129CEFBE21BF4F144B941D1A8DCF81) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Bottom/Side bar | The [grid](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545) is used to listen for breakpoint changes and change the position. |
  | 2 | Top component | The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is added between the [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) and [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) components to implement the stretching capability. |
  | 3 | Train ticket selection | The **Tabs** component is used to implement the stretching capability. |
  | 4 | Access path | The **displayCount** attribute at different breakpoints of the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component is set to implement the extension capability of the adaptive layout. |
  | 5 | Popular news | The [grid](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545) of the responsive layout and the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) and [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) components are used. The **aspectRatio** attribute is set to implement the scaling capability. |
  | 6 | Hotel booking | The grid layout of the responsive layout and the **Stack** and **Grid** components are used. The **aspectRatio** attribute is set to implement the scaling capability. |

#### Time Selection Page

The time selection page provides a calendar and timetable to help users quickly determine the travel date and filter a ticket on the corresponding date.

- Divide this page into two areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/LXxWRgJuRoiR5EG6oFoR8A/en-us_image_0000002795565492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A4B919BC1F76075DDEA656F32362A540F3C1BF6C9D224B52B4745C96C2E2580) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Nnb-cK5lSRKDQVGf_l85-Q/en-us_image_0000002795405544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=720CD53BE5670443441624E87934D0275169F98C12D27253F2E8798A2046FFED) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/iq6lbqzKTy-vhQo2E0KLXw/en-us_image_0000002823965567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=43DB9D6E021C7EBEE4C1052089D72153DE603F34F509B2DC1C0ABEBB8A016DE1) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Date | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |

#### Ticket Query Page

The ticket query page is used to filter tickets by date and departure station, and sort tickets by departure time, price, and total duration.

- Divide this page into four areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/QYFt-YmBQ4CihjLeZh-Qrg/en-us_image_0000002795565494.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B045DAD8C4601AC96845E129461EDEC8A6D284B2CD7240689A8ED4AD7BF72D8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/gsRAWGjPRR2hVPI8SDCfAg/en-us_image_0000002795405568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B51FB51A1DCEE751EF3342AD66834548A266C783B57F2A46BE911BB6E8B26922) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/gM0lVzYwRS6lLkZmevJkXg/en-us_image_0000002824005551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F92A86158AEED33EC4F90DDF4E3E55ED2B58EBD0387B22C5DC89CB5EF49E8146) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Date selection | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
  | 3 | Ticket list | The **List** component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
  | 4 | Access path | The **List** component is used to implement the extension capability. |

#### Swiping Up to Query Tickets

The motion effect of swiping up to query tickets is mainly used to hide some filtered information when the user swipes up, so that the user can obtain more information in immersive browsing.

- Divide the ticket query page into two areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/R_7x0EQ2S_Kxoftv1M2WIw/en-us_image_0000002795565516.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=27B58FBECC916C0C7DD94A98ECE1769F1E34E6F3ED347E3E95B85596EB48CF1D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/7xzn8fvsRkubVbb_H4tLuQ/en-us_image_0000002824005539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4916F1185DCAF07B2CE7FAE11FF0A9F8E9DF91FBED863C1F65C4A4601DA889D7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Ra5PvyrtS_62TlOk_vrsEA/en-us_image_0000002795405578.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05C363A197D1A3973A70A934BB26D2FDF614AA1165A24BFB865F659BDC93275) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Ticket list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |

#### Ticket Information Filling Page

The ticket information filling page provides the features of confirming orders and selecting passengers to facilitate ticket booking.

- Divide this page into six areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/6Hp8SvT7S2GCAiBlvDlkFw/en-us_image_0000002795565486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=54C8418FEC6DAC15C7F366072A71C348A27C7C15C55263639AB7F4F87BA6C88F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/9Ba8iITdTmCnaq0ufMfSjw/en-us_image_0000002823965561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EB3F438FEAEA93CB05F5CAAD3AC9BE787B986FEC21B3E3D78273DB045BCF306) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/FbIjP5OtQ_imm86eklqkHQ/en-us_image_0000002824005525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=47DB83598E8D53EA8A287711E8A7F6A535877EA308D5112D47A918DE68A48120) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Date bar | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to adaptively stretch the date and button. |
  | 3 | Train ticket information | The grid breakpoint capability is used to implement the stretching capability on the train ticket information area at different breakpoints. |
  | 4 | Passenger selection | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to adaptively stretch the passenger selection widget. |
  | 5 | Terms | The grid breakpoint capability is used to implement the orientation layout on the terms area at different breakpoints. |
  | 6 | Submission button | The grid breakpoint capability is used to implement the orientation layout on the submission button at different breakpoints. |

#### Order Submission Page

The order submission page mainly displays ticket and passenger information, helping users confirm order information.

- Divide this page into five areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/8Yyt_NYlQnKWvuyONPxETA/en-us_image_0000002823965543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FBAF22F2BFE66B2CA4AE7482407D20FC0F7FC7EB2320C077CDE84DDED7E5BEB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/O-GSfeqMRWy4cgyk12NQwA/en-us_image_0000002824005527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F120EDF4FA6C71028D2BEAA4A3220CD2E099767631C877AC16A28E655BCB5994) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/_Wao49C4T0eS9IOW0M6LIw/en-us_image_0000002795405546.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=349DECBB382BBD943146F95D0D832AC5D4BB92849E6E3D2658A0A8DAC48D2317) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Date bar | The stretching capability is used to adaptively stretch the date and button. |
  | 3 | Ticket and passenger information | The stretching capability is used to adaptively stretch the module. |
  | 4 | Terms | The grid breakpoint capability is used to implement the orientation layout on the terms area at different breakpoints. |
  | 5 | Submission button | The grid breakpoint capability is used to implement the orientation layout on the submission button at different breakpoints. |

#### Order Information Page

The order information page displays the order details and ticket information for users to check.

- Divide this page into five areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/-W3_QvN_RliLLPm5PYaIKw/en-us_image_0000002824005555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AA819B12444912970F52ACD86F2EED49B859BA14C084276C327B11DAFD921D9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/xxI2Boa6RLe5ijjEozPUOw/en-us_image_0000002795565500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE232701045C12926765245DF9E64F9F230720438DEC1948E67F0173F7C860C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ftQQEkTnSGKRfENw3abWZg/en-us_image_0000002824005537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E3C802CA3D9EE85849C9E3013354ECEAEEE6E01CD09A845264DED654562048B) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Train ticket order information | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
  | 3 | Order information widget | The **Tabs** component is used to implement the stretching capability. |
  | 4 | Services | The **Grid** component works with the **Swiper** component to implement the extension and equalization capabilities. |
  | 5 | Bottom/Side navigation | The grid breakpoint capability is used. The **BarPosition** attribute of the **Tabs** component is set at different breakpoints. |

#### Paid Order Information Page

The paid order information page allows users to view paid orders and confirm order information.

- Divide this page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/b8H4ISP8Q2KAsMy_HeTUdQ/en-us_image_0000002823965571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=62E63D7707EDDD4367E7BD0F1329113452E663F308D35587B1E726AFD8922535) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/XUGanYQCR4e70Sgg29vnzg/en-us_image_0000002795405570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=228E4A396025BC0FDB9B6479117B8CCEB6F487E64CBFAF914CF5DBED3CD84CDC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/O0w-ZE49TDO0J3ZMnjJu_Q/en-us_image_0000002795405558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=23D2E0BA78D31516661C16C3B6805B1FED5EEAEE0912F3BCF2C748FC47170E21) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Order type selection | The **Tabs** component is used to implement the stretching capability. |
  | 3 | Order information list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |

#### Hotel Home Page

The hotel home page provides hotel reservation services.

- Divide this page into four areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/4KOOtrYtTx-_0RF3pF8utw/en-us_image_0000002823965535.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=93B37F82DB49C465BADF0CD3DA9921B2E5EA3AA0A7318573415D3EB2C2B5B72A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/OcrZUsDBRdyoK-722BOFbQ/en-us_image_0000002823965533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=618ED4F8F4A0BE8A9195E03A4861135201E0ACA9392D6A1050012CAB9A52B904) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/oE4BOkKaQpWKWEpZxO-3FA/en-us_image_0000002795565488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C798AC3AC779548F98DD1DA54FE247EC870294EEFF1F2B98BE774DD370A90F2E) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Widget banner | The **Swiper** component is used for its implementation and the **displayCount** attribute is set to **auto**. |
  | 3 | Hotel recommendation | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
  | 4 | Bottom/Side navigation | The grid breakpoint capability is used. The **BarPosition** attribute of the **Tabs** component is set at different breakpoints. |

#### Hotel Ranking Page

The hotel ranking page displays the ranking of hotels for users to select.

- Divide this page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/e7f5XpTkSEKyQs5irukA-A/en-us_image_0000002824005541.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDCB948AE0E41F349BC81A6D160C0CCE114524A2E52CBC2CA42F41001BBFDBA6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/3Ll4JbxKRK-fobh_7hYG5w/en-us_image_0000002795565502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7D629C1226736D4D77A79716702656F93835BD76C9B94D16EADCF31C7A3C972) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/0NuAFOsvQTOPK3b6k6n6sA/en-us_image_0000002795405582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=80C414D40EF228842DA52D3F457FA89DCC6BB6731B3893B24FFC7E789E293518) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Hotel type selection | The **Tabs** component is used to implement the stretching capability. |
  | 3 | Hotel ranking | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |

#### Hotel Details Page

The hotel details page provides detailed information about the hotel, including preview images, room types, and prices, facilitating room selection and reservation for users.

- Divide this page into four areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/S-1LXdCeScqQlg20TgODtA/en-us_image_0000002823965557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0740310C33C6C5DD05F9E70BE477EF5030BCEAF73212FBA984CB74C383FBC5F9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/hlxFpM1BTSqUvlVlf5IwrA/en-us_image_0000002824005531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C31F893B7E7D715BF84E85F03B3F33D175F8276E1BC95827986BD0151C23A5C3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/92FjV5CMQUylPE2V3SXjag/en-us_image_0000002795405548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=91C4C26A8C238DA6921FADA89367929131B273D112A91B2C847DF1CF612B3A5C) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Hotel widget | The [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component is used to implement the orientation layout. |
  | 3 | Room reservation discount | The stretching capability is used to adaptively stretch the text and button. |
  | 4 | Room details | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
- Implementation of the top banner

The effect of the top banner varies with the device type. The motion effect of sliding up the top banner and expanding the image is supported on smartphones. Foldable phones support the **Scroll** component to display small images. After you tap them, large images are displayed. Tablets support the **Swiper** component for switching between views.

The **onReachStart** and **onWillScroll** attributes of the **Scroll** component are used when a user swipes up to expand or swipes down to collapse the banner.

```
Scroll(this.scroller) {
  HotelDetailsPictureView({ topLength: this.topLength })
}
.scrollBar(BarState.Off)
.width('100%')
.height('100%')
.onReachStart(() => {
  if (!this.isInitialization) {
    this.topLength = 225;
    this.isInitialization = true;
  } else {
    this.topLength = 460;
  }
})
.onWillScroll((xOffset: number, yOffset: number)=>{
  if (yOffset > 0) {
    this.topLength = 225;
  }
})
```

The **Scroll** component is used to support scrolling on a foldable phone. When a small image is tapped, the index value is passed as a parameter to change the content of the large image.

```
Scroll() {
  Row() {
    ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource, index: number) => {
      Column() {
        Image(item)
          .width(CommonConstants.THIRTY_PERCENT)
          .borderRadius($r('app.float.hotel_grade_border'))
          .margin(index === CommonConstants.NUMBER_FOUR ? {} : { right: CommonConstants.FIVE_PERCENT })
          .onClick(() => {
            this.getMainPicture(index);
          })
      }
    }, (item: Resource) => JSON.stringify(item))
  }
}
.scrollBar(BarState.Off)
.margin({ top: $r('app.float.calendar_column_margin') })
.width(CommonConstants.NINETY_PERCENT)
.scrollable(ScrollDirection.Horizontal)
```

```
getMainPicture(index: number) {
  this.mainPictureResource = CommonConstants.HOTEL_PICTURE_MESSAGE[index];
}
```

The **Swiper** component is used for tablets to scroll views.

```
Swiper() {
  ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource) => {
    Image(item)
      .width('100')
  }, (item: Resource) => JSON.stringify(item))
}
.width('40%')
.height('100%')
```

#### Low Price Calendar Page

The low price calendar page allows users to locate the most affordable time slots for booking a hotel room.

- Divide this page into two areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/_zA0u_UfT7m3q-5nsMUhSQ/en-us_image_0000002824005549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E1E203F645A47F009B4441BE23082DF668A669F9910C90AA66F806C7D7AB457) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/QXWSEIC5R8ePS8cbhCrDmQ/en-us_image_0000002824005523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0F26FBF1A9537D7C851216414C43F64C5DCF1E5D44F2F18D03A0958C4ECA401) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/aUpJOLrkTGClG5UGJX1_gw/en-us_image_0000002824005517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6B0887A95157A0083B2FE1AD30C5CF23B6C5CE443BFA889CCFEDF78F74BB9C) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Top component | The grid breakpoint capability is used to implement the stretching capability on the top component at different breakpoints. |
  | 2 | Date | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability, and the **layoutWeight** component is used to implement the stretching capability. |
- Low price calendar
  Breakpoint changes are listened based on the grid layout and response effects varies with breakpoints.
  ```
  getFoldStatus() {
    if (this.isShowingCalendar) {
      this.dialogController.open();
    } else {
      this.dialogController.close()
    }
  }
  ```
  ```
  Column() {
    Image($r("app.media.cheap_day"))
      .width('15vp')
    Text(CommonConstants.ROOM_BUTTON_MESSAGES[5])
      .font({ size: '8fp', weight: 500 })
      .opacity(0.4)
  }
  .onClick(() => {
    if (this.breakPoint === 'sm') {
      this.pageInfos.pushPath(new NavPathInfo('LowPriceCalendarPage',[]));
    } else {
      this.isShowingCalendar = true;
    }
  })
  ```

#### Sample Code

- Travel Accommodation
