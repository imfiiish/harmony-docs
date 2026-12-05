---
title: "E-Commerce Shopping Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples5-0000001930419478
fileName: responsive-design-examples5-0000001930419478
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:57:53"
---
# E-Commerce Shopping Applications

Applications or scenarios such as shopping and grocery purchase aim to enable users to enjoy efficient browsing and interaction. They mainly include product browsing, price comparison, and livestream shopping. A large-screen device can display more product choices and provide a more lightweight and efficient interaction experience. These applications and scenarios feature the following:

- Comfortable and aesthetically pleasing layout
- More product details
- Efficient details comparison
- Quick and smooth UI interaction
- No interruption to key information

#### Home Page

#### Immersive Ads

|  |
| --- |
| In an e-commerce shopping application, the home page usually provides various page redirection entries (including entry icons and product cards). By moving or extending entry icons and adding columns for displaying product cards, you can enable these entries to efficiently adapt to different device sizes, and improve the comfort, aesthetics, and browsing efficiency of the UI layout on large-screen devices. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095740.93464897299192052392266801899283:50001231000000:2800:BA03403A32EF8DDF9A6C74E442195D477ED8E35A99B74847DE7AB17D52E66AF0.png) |

#### Responsive Card Layout

Use the extended layout for multiple cards on wide-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095741.36169535624858150584853659930195:50001231000000:2800:D9FD8AB3928E2CADF72808259C44720067EE2F96455C71FAB3A0229ABC784D79.png)

Use adaptive transformation when there are two cards to adapt them to wider screens.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095742.70363475076035718251558334920213:50001231000000:2800:F36B894DF83D1326D98BE91846BAC9F0614AB7E5F8FC5E60DA46A352BC2F6654.png)

Below shows using paradigm 1 of adaptive transformation and orientation layout when there is only one card on a wide-screen device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095742.12788984912171007009283342927963:50001231000000:2800:7AC00E4C0FE9B800A1C0649EBD9A6CEACD6B4D862D6171FD66761C141B395A5F.png)

Below shows using paradigm 2 of adaptive transformation and orientation layout when there is only one card on a wide-screen device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095743.95110475908798696485840389179975:50001231000000:2800:F4F53B5B35324628A00C90392DF478476174E6CC09521B6BC560612A574587E9.png)

For details about the development guide of this scenario, see [Home Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section1976644133811).

#### Product Category

The product category page allows users to quickly find target products. A split-view layout enhances search efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095743.27303191385382723733121155333020:50001231000000:2800:1F82616EEF617BAF97B53CBAB3C27B220B3F5C6D32186B76C218388B6F58BA19.png)

For details about the development guide of this scenario, see [Product Category Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section1048762514385).

#### Product Search

To avoid the large-scale page redirection when users enter the full-screen search interface and prevent large blank areas in the search suggestion list, you are advised to adopt a lightweight search design on foldable devices and tablets. When a user taps the search box or search button, the search box is activated directly, and the recommended content and associated keywords are carried by the search panel, ensuring the overall stability of the UI layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095744.06971726627293482755349417827357:50001231000000:2800:67DE0F979BB906D367AAB6F11130D85CAA81771736ED63336AD3951278D914A7.png)

The application should decide whether to use this feature on the home page according to its service attributes. You are advised to apply it to the level-2 channel page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095744.64162381103337495727864654623666:50001231000000:2800:B928ABA6992B81DF4E2A6B5AC485984FAD5B1A4C86C5FA4364A13E0279E4BE1C.png)

#### Product Details

The product details page usually contains product images on the top. On a foldable screen, you are advised to use the extended layout to display more images. On a tablet, you are advised to use the split-view layout to help users search for products more efficiently when they enter the details page from the product list page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095744.73697914391624626279972808231594:50001231000000:2800:78C5E367BDD9971DBB63DBE3A6F13B950F77AB3B3DFFDCF148D81283101D0A4C.png)

In the split-view layout on a tablet, tap the full screen icon to display the full-screen orientation layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095745.89192634695988309746024505164796:50001231000000:2800:A5ABAEFFC66217771EC752B1C507D2D3B3970CF5BA004F3AF746E0F8CF069076.png)

In a default full-screen layout on a tablet, tap a product card to go to the product details page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095745.86939302850203260543424242966865:50001231000000:2800:ECFA4C12DDF70A88C51E36141843A2FF76D526F3900423DCD9335D0A9410EDB9.png)

For details about the development guide of this scenario, see [Product Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section112893356386).

In an orientation layout on a tablet, to view the next-level content of the details page, you are advised to use either of the following layouts:

Paradigm 1: On the details page, when a user taps the comment function, the next-level content is displayed on the side panel.

Paradigm 2: On the details page, when a user taps the comment function, the original full-screen page is narrowed down, and the next-level content is displayed on the right panel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095746.29351842264543186296080976218112:50001231000000:2800:9D9DB61BCC7543D764BE47C303EBC0AA37F43DF15FBCAC55EAF9A8B705A422F9.png)

For details about the development guide of this scenario, see [Product Details Page - Side Panel](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section8305102524814).

#### Split-Screen Price Comparison

On a large-screen details page, a user can tap the split-screen button to view the details of two products at the same time to compare prices.

After the split-screen button automatically switches to the full-screen button, a user can tap the full-screen button to return to the target full screen and exit the other split-screen task.

The following shows the price comparison effect in the split-screen layout on devices of different sizes.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095746.66025700310518097116347233265801:50001231000000:2800:A076D5955B32AEF1A8BB69CA1FEB2384A005849C5AC5464EFC694D1B82DF840B.png)

#### Customer Service on the Side Panel

On the details page, the side panel enables users to chat with the customer service while viewing product details, improving browsing efficiency.

The side panel also applies for other scenarios. For example, a user can temporarily open the shopping cart, and check comments and store information while viewing product details.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095747.44469094710748670932066870415609:50001231000000:2800:699308DC48E77C017A723F7543BC203FFF009A00EB107F725178D2996DDCEC2D.png)

#### Shopping Cart

On the shopping cart page, a user can quickly view and purchase and pay for products. On a foldable screen, more product details can be displayed in full screen. A large-screen display of tablets and devices may cause excessive blank areas, so you are advised to use repetition layout and display auxiliary information to ensure usage efficiency.

Paradigm 1: Repetition layout

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095747.50954371329946636290026997790153:50001231000000:2800:49E87B5A0B35BDC3715F83A37B33C8E7BFFC788D7A2299E120B1001A6CC09348.png)

Paradigm 2: Displaying auxiliary information on the right panel

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095748.76891472092361057891665363769048:50001231000000:2800:AEBD8147206CC5DEEF38F99ED7378525FE36452A6F476A058B29C0F01D6F93F1.png)

For details about the development guide of this scenario, see [Shopping Cart Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section49871612174810).

|  |
| --- |
| Paradigm 3: Changing from a list to a card layout A user can view the product to be paid in the shopping cart on the side panel while viewing product details, improving browsing efficiency. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095748.43267126330105401952239854771939:50001231000000:2800:1E771CC95997043CD34DFAD346E77623380FA3DA61114F84EFA781FBCCCB359F.png) |
|  |

#### Shallow Window Payment

On the page displaying full-screen product details payment, a shallow window can effectively avoid experience interruption caused by large-scale page redirection. The centered sheet component is used on tablets and foldable devices, and the bottom sheet component is used on smartphones to provide a lightweight, temporary window for quick interactions.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095749.14813485419352639257172235934872:50001231000000:2800:4689B6503B5269DD79DBAE694E0EDF224523E2D9711C5AF8BB2D4409F306C3E5.png)

For details about the development guide of this scenario, see [Product Payment Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section1965713469388).

#### Live Shopping

Live shopping is common in e-commerce shopping scenarios.

#### Full-Screen Livestreaming Room

The livestreaming images and recommended product information are responsively adapted on multiple devices based on the device screen sizes.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095750.72232183229220335189457612526625:50001231000000:2800:8B87168F174D4D160CCFA94BCDB22C05DCE7FF70E76CB739EB16654C054DA748.png)

On the same device, the layout can adapt to the aspect ratio of live streaming images.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095750.64290373093589847474142411073547:50001231000000:2800:46193657FD11DB2940BA474639B152160F516C5A1ECDB544D8E2FE852AA6CA2D.png)

For details about the development guide of this scenario, see [Livestreaming Room Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section838561613490).

#### Watch & Buy

**Livestreaming + Product Details**

A user can browse product details on the side panel while watching a live broadcast, improving purchase efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095750.13379695209012657192855538271517:50001231000000:2800:F7D4D8FE7DAE50091E0B5EA63D5509FB6CD260D95F55D07E9FA04453EA598DC5.png)

**Livestreaming + Shopping Cart**

A user can browse the shopping cart products on the side panel while watching a live broadcast, improving browsing efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095751.60584427319526891158503099420234:50001231000000:2800:09274A956149D2BE6A2E7BA0E14F3C129418B7122D7080425EF7ACD40D54BE9F.png)

**Livestreaming + Payment**

A user can pay for the products on the side panel while watching live streaming, avoiding interruption of tasks and ensuring payment efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095751.18168017895729307435248821477266:50001231000000:2800:ABD93C81DF8ECC9E3BCBCEA71D112488F250309C0A94F9B5907735BCA77265E6.png)

For details about the development guide of this scenario, see [Livestreaming Room Page - Side Panel](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section972591693910).
