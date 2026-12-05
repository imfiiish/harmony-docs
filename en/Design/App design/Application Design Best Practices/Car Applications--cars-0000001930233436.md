---
title: "Car Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/cars-0000001930233436
fileName: cars-0000001930233436
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:58:36"
---
# Car Applications

Car applications include scenarios such as home page, car details, 3D car viewing, and car comparison. In these scenarios, users can select interested car brand and model. They can view parameters, accessories, and functions, and the 3D car model, or change a favorite model color. These scenarios aim to provide users with better experience in car selection and viewing.

#### Home Page

The banner on the home page is displayed in carousel mode on smartphones. On wide-screen devices, the extended layout is used to display more banners. More entry icons of the function area are displayed on a wider screen through the extended layout. For cards, use the waterfall layout to display more columns on wide-screen devices and support pinch-to-zoom gestures to adjust the number of columns.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095832.02245015087021581492403697154709:50001231000000:2800:C3ABC149662F1D7B361C894CDF04FC2F801352F70009937DEA0A44B7251879BB.jpg)

In addition, it is recommended that the immersive banner design be supported on the device to bring more impact to the head image ads of car marketing and improve user experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095832.01820934545692640016372437842491:50001231000000:2800:B1FD08E79A7D6479963EC4A05EEB7890707805340864C4D4C9036B20DB459CB5.jpg)

#### Car Selection Page

The car selection scenario is mainly used to quickly search for a target brand and an interested car.

Paradigm 1. On a wide-screen device, the adaptive layout is used to display more car brands in the recommendation area, improving browsing efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095833.30316352476635446959269085773401:50001231000000:2800:C7713C5C560967FFE9ECD1C75497A42B30A1DDBB416EFC8D1F099263A86FB749.jpg)

Paradigm 2. On a wide-screen device, it is recommended that the split-view layout be used to improve efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095833.88653338516305406787640527111907:50001231000000:2800:1431A2C259996A1FC672312DCD17F53E900182ED9F4DA2C1BC0EBA67DFD4B2B0.jpg)

#### Car Details Page

In the car details scenario, there is usually a product image on the top. More product information can be displayed from the car selection list to the car details page on the tablet.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095833.61919232945902914279611788826161:50001231000000:2800:BB9198C9868498B5B20432C507305D4BC2F608A60DC26B4DC3EC8F8651248045.jpg)

#### Full-Screen 3D Car Viewing

On a foldable screen, it is recommended that the immersive layout be used to improve the full-screen car display experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095834.54627337020141882267631372757186:50001231000000:2800:1565DDD075C24F51DE860ED97FD610F09B3B793A3C112AA0CBC12F822A823261.png)

On a tablet, a larger 3D model image of a car can be displayed, and the visual effect is better.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095834.96875816307756362653657295814520:50001231000000:2800:2D45B99136470BE363493F344374ABBA00756FAF4B123A4BD1E8E412670F3020.png)

During 3D immersive car viewing, users can rotate the car body to view the car from different perspectives.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095834.24839529496069992386983089860281:50001231000000:2800:A04B8CDF6D4EAC5446AB624634FFA32FBC2483AFD804CABD72DD06A2ABFCDC68.png)

#### Semi-modal Price Inquiry Page

When users tap the bottom price inquiry button, the sheet component is used to display the page content. On smartphones, the panel anchors to the bottom of the screen. On wide-screen devices, the panel appears centered on the screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095834.49216593522544139708254255477668:50001231000000:2800:3E91DE8AABF67C4E9984EE0BBA0D8F7FA3808E0086A0BAE4A3FBA96245DBC8F5.jpg)

For details about how to develop a sheet, see [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition).

#### Car Scoring Page

On the scoring page, it is recommended that an immersive background be used to reduce the visual separation between the scoring area and the user comment area. The car model data is displayed in a visualized manner to improve user experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095835.84305364907882380564181309846128:50001231000000:2800:A5562D1934D1780AADE7CA1B46D5F613F46556F48557900488290B946DE00439.jpg)

#### Car Comparison Page

The car comparison (PK) scenario employs a repetition layout across multiple device types. Smartphones are limited to displaying a side-by-side comparison of two vehicles. It is recommended that wider screens on foldables and tablets display additional columns for vehicle comparison.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095835.15551215235290801547316143208187:50001231000000:2800:06A350C1F52229182ED6058603358B233A6E78D9063B4BC73E8944DBA87785F4.jpg)

#### Video-based Car Purchase Page

On the marketing page, when users browse car articles or videos pushed by the system, they can directly query the minimum price of the model. For smartphones, deploy a bottom-docked semi-modal panel. For foldable screens, use a 1:1 side panel to display recommended car models. For tablets, implement a 3:2 side panel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095835.35547229742266536295340085369648:50001231000000:2800:88077F4C7FE6ECDD3EF261BBF8C9D6187B4CB6F5DBE3BB6E7D21A0CB9CFAB8BB.jpg)

The side panel can be closed or opened by tapping the icon at the bottom.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095836.03478739350083871679939033601229:50001231000000:2800:69464B99DF7098FE840F82CAE7A293C77616869E3FBB4FC01FEB9AF8AA21485E.png)
