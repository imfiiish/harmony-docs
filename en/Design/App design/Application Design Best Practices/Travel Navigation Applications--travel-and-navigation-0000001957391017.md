---
title: "Travel Navigation Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/travel-and-navigation-0000001957391017
fileName: travel-and-navigation-0000001957391017
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:58:25"
---
# Travel Navigation Applications

|  |
| --- |
| Travel navigation scenarios usually include core functions such as location information query, route suggestion, navigation, and ride hailing. Users can experience the interaction between the panel and the bottom-layer map through the floating panel. Based on this core scenario, this type of applications features the following: The semi-modal panel at the bottom is used on the phone, and the semi-modal side panel is used on other devices.The panel supports multi-level height adjustment.The default height of the panel needs to be differentiated based on the screen size to give full play to the screen size advantage.Users can drag the semi-modal side panel of a foldable screen or tablet to the left or right.It is recommended that tabs be placed in semi-modal panels on wide-screen devices such as foldable screens and tablets. |
|  |

#### Home Page

1. The bar-type machine uses the semi-modal panel at the bottom. On a wide-screen device such as a foldable screen or a tablet, use a semi-modal side panel instead of a bottom panel stretched in full screen to reduce blocking of the map by the panel.
2. Default panel height varies with the screen size. On smartphones and foldable devices, the panel maintains a medium height to avoid obstructing the map view. The panel is displayed at the highest height by default because the screen space is sufficient on the wide-screen device.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095816.76914424697865851538498655998198:50001231000000:2800:F14AFA28BE93ABFC978354ED1B5023C7CD3A3E82F0D2A769478BEE0F3C51D673.png)

For details about how to develop a sheet, see [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition).

#### Multi-Level Height Adjustment

By default, the panel is displayed at a medium height to show the shortcuts and frequently used locations, facilitating operations. The panel can be collapsed by swiping down to display only the search function, releasing more screen space for the map. Swiping up on the panel can display more information, and the panel can be hidden or displayed by tapping the map.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095816.25980023515804045153646716853958:50001231000000:2800:8D738006C6D12021ED6E7BCB0131FBF35E538F538414507CBD214AC9A79C0C05.png)

**Panel Height - Low**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095816.33973492658653037750867113806101:50001231000000:2800:56184C208444C401632899DA358AB651463466234C314F9E69013547F4163E12.png)

**Panel Height - Medium**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095817.36081894872841744855495214345253:50001231000000:2800:96A3491768C43AA8C6CC973688AEF093E6749538E2000DC0F5C10A243C3D0113.png)

**Panel Height - High**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095817.70525163058044764523705752936001:50001231000000:2800:FF44DB4789F2B3186748BCA5E50DF4D7998693403CB73E9D7121A101F1CAE2F6.png)

**Hiding Panel**

Hiding the panel can achieve the immersive map browsing experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095817.84038098252988365281245884978843:50001231000000:2800:7FFB22DEF692DE0943B33FD120B79E80C38BA7AFF7643ADDF0AC06C52085DEA1.png)

**Sliding the Panel to Adjust Multi-Level Height**

Tap the blank area on the map to hide the panel, and tap the blank area again to display the panel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095817.92817808214828141403753446571753:50001231000000:2800:1B013738C9E571E299C0ED0E60406E4B350940484B07374666B96CC58939BDDB.png)

#### Innovative Layout

Adapting to user experience and different operation habits of the left hand and the right hand, the panel can be dragged to the right side of the screen on the foldable screen and the tablet device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095817.92114111859266176644735470527746:50001231000000:2800:A00ADD1AF813184F4F5C86E5B1A0D54BE6FDDEC1664F88A227CECAF705549E97.png)

**Draggable Side Panel**

On a foldable screen or tablet, the semi-modal panel is fixed on the left side of the screen by default. Users can drag the panel to the right side of the screen using the bar on the top of the panel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095818.36831926657457592523267594908270:50001231000000:2800:3C98F0013A1C6834F242671BF3CE76FC663FE5353FAB2871746AC421D93F8957.png)

#### Location Details Page

**Paradigm 1**

After a location is selected on the map, the location details on multiple devices are displayed on the original panel to ensure sufficient business exposure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095818.30765725622160753144679000636424:50001231000000:2800:FEAE9DF8C1BF189DF318DF5B86E8CFD9B7FF8C176B2E68BF7714682AD87D8CAC.png)

**Paradigm 2**

After a location is selected on the map, there is no change on smartphones and foldable devices. However, on tablets and PCs, the location details are displayed in a **Popover** component near the selected point.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095818.11163694439219139815369505220040:50001231000000:2800:FA2ABDB78A9EFB7DAE7E90EE1117937D24417C5C2AA535E98DCCF46CE337D310.png)

**Swiping Up to View More Location Information**

Users can swipe up on the phone or foldable screen to view more location details.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095819.06473796011741879535438015568845:50001231000000:2800:E3027707AAC377EBDE20BFE11F787A2E10CFAE8E0AD2651F8BA91B6DEBF55460.png)

On tablets, users can swipe up within the **Popover** component to view more content, while on PCs, they can use the mouse wheel to scroll inside it.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095819.61916473766840502355268524137857:50001231000000:2800:32B0745C8E5DE9AC766D17F36E4C7D7B93B0A6170B910F8B3B7CC169BFCBAE66.png)

#### Search

The search scenario is one of the core functions of map apps. Users can tap search to open the panel, which is displayed at the maximum height. The search results are displayed in a list. It is recommended that the search box be restricted within the panel on smartphones and foldable devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095819.15763810978980953257107362656011:50001231000000:2800:3E15114E393AB90E89290E835CD618BFD04936311397325B19A381F23F52D0D5.png)

#### Paradigm 1 of Sliding Down the Map Panel

On smartphones and foldable devices, users can swipe down on the panel to display the location details in the form of cards. On tablets and PCs, the search list and **Popover** are displayed at the same time, making full use of the screen space to facilitate users to view location information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095820.53382375661839177260201442465433:50001231000000:2800:2B5B048D7D2798256304811A0C655EEA5802CF0FA8ACBB415D02605F70D66849.png)

#### Paradigm 2 of Sliding Down the Map Panel

On smartphones and foldable devices, the search results panel can be swiped down while the interface continues to display both the results list and the multi-pin map. On tablets and PCs, the search list and a details popover are presented simultaneously.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095821.91073173821382627745018868942500:50001231000000:2800:611A1D6A2AD625D93BA2150B61B4607F6C7860A80FC487C9EC7F3E4AECFFD411.png)

#### Route

On multiple devices, users can tap the input box of the start or end point to open the panel. The panel is displayed at the maximum height, and the search results are displayed in a list. It is recommended that the text box be restricted within the panel on smartphones and foldable devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095821.57538154830616147353963366218537:50001231000000:2800:DD8ADAEABC72E0789D1B3584F01426E59079D7527F62EBDB33BD8FC20376DFAF.png)

#### Route Suggestions

On smartphones, foldables, and tablets, route results are presented by default in a medium-height panel, allowing users to view both the list of suggestions and the corresponding routes on the map simultaneously for an integrated experience. On PCs, the results are displayed in a list layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095822.64603750763717340156292700181319:50001231000000:2800:F92B931A23F7B382923F581B4BA183FBDD8E33692E3AFD0C1ECAFC4E0C135356.png)

**Adaptive Layout**

On a foldable screen or tablet, the route result on the panel is displayed in a small card. After users swipe up to the maximum height, the layout of route recommended solutions automatically changes, improving user experience on large-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095822.45139451722595153326931965843331:50001231000000:2800:E213AA05AAEF2F798466148D11A5E091D4663721A73E5F729EB8DFDD73F27D41.png)

#### Navigation

As a core feature of travel navigation applications, the navigation functionality should maintain a unified design across different devices. On smartphones, the top background panel and the bottom sheet adopt an immersive design, seamlessly aligning with the device borders without any spacing. For foldable devices and tablets, the floating panel design is retained, and the content is presented through an adaptive layout on the larger screens, enhancing the user experience. On PCs, since there is no navigation function, users can simply click the route results to view the detailed travel plans.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095823.15939049214022643634543531395552:50001231000000:2800:DC4135622F3D61269D3798F585B28B0F45CA4C870393CF26C7FA5182037C9AAE.png)

#### Ride-Hailing

The ride hailing function is often used in travel navigation scenarios. Therefore, there is a fixed entrance on the home screen of the panel. When users access the ride hailing screen, the multi-end device displays the panel at medium by default, the destination search box and common function areas, and the start point on the map. On smartphones, the bottom sheet and the selected map pins are displayed simultaneously. On large-screen devices, more of the map area is exposed, significantly improving the usability and context of the view.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095823.93197983914627528192333471557383:50001231000000:2800:73B42D8913934793E41651DA9B74802B8A827D153E48F939AC0D894C9B8D0C2B.png)

**Vehicle Selection**

Users can select the start point and end point and access the vehicle model list. On multiple devices, the vehicle model list is displayed on the semi-modal panel, and the ride hailing route is displayed on the map.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095823.87025814974635696824881454168141:50001231000000:2800:5D1CD14B74D9BF1024B2156E3847EF2E26A706F7004913650A9E7FFC5AFDB505.png)

**Convenient Ride Hailing**

Alternatively, users can search for location results, select the travel method as taxi horizontally on the side panel of the recommended route page, and directly take a taxi. On multiple devices, the content on the side panel is the same, and a larger map is provided on the large-screen device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095824.71331969723214334869491868618920:50001231000000:2800:1A7C65F5BFD3E41802471804DC45D8F317D314F9D3B285EAD2FC8F576157DECE.png)

#### Live View

Live notification is a form that helps users focus on ongoing tasks and quickly view and process the notified events in a timely manner. It can be a live capsule or a live card. In the map navigation scenario, important information can be displayed in live notifications during navigation and ride hailing.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095824.37308250575179685450882884440997:50001231000000:2800:C41126B9680F96E2AC2125B2C87488AC6BDDF83E115DC908B6720C8B7151D4DD.png)

#### Multiple States

1. Live view messages of the same event are displayed in one form in different scenarios. For example, if the landing page of the current event is in the foreground, there is no capsule. When the landing page of the current event is on the notification panel or screen lock, the capsule is not displayed on the status bar.
2. To avoid excessive user disruption, the live notification card—which is pinned to the top of the notification panel by default—must not be overused.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095824.07061870926685279664124585087235:50001231000000:2800:15CD36C3D395ECFB96E5F457397E1DEFEEBBD1EA33AABCBB587E40B0046CD99C.png)

For details about how to develop a live view, see [Live View Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/live-view-kit-guide).

#### Service Widget

1. In the navigation scenario, important information or operation instructions of such apps are displayed on the home screen in the form of widgets. Users can tap a widget to directly access the corresponding function interface, thereby directly accessing the service and reducing the experience level.
2. On the home screen, users long press a service widget to bring up the shortcut menu and then touch the Edit option to display the editing screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095824.40326362263578974799473440636089:50001231000000:2800:33140F791BC556B993B2BBFCA4F0A040CC68386416608D387F095D91A40D06DC.png)
