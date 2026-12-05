---
title: "Travel and Accommodation Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/tourist-accommodation-0000001957241545
fileName: tourist-accommodation-0000001957241545
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:58:16"
---
# Travel and Accommodation Applications

Travel and accommodation, and ticket booking scenarios usually include core functions such as train/air ticket booking, hotel booking, and ticket information query. Based on these core functions, the scenarios aim to provide smooth and immersive user experience and more lightweight and efficient interaction experience.

#### Ticket Purchase

#### Home Page

The home page displays information such as the entry for ticket query, entry icons, trending news, and hotel reservation.

For tablets, leverage the wide-screen advantage by adopting the orientation layout. The left section remains fixed, containing the ticket inquiry entry, quick-access icons, and trending news. The right section supports vertical scrolling through a list of hotel cards.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095808.45647638723276261318511761433018:50001231000000:2800:8DA6AA1DF04FCAF2585739B0BB8620F7B33E8B33FD3478874A309AF4827FA0B7.png)

#### Time Selection Page

When users select the time for ticket query, foldable devices, tablets, and PCs display the calendar using the system's semi-modal component.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095809.51108401065775390051262672142130:50001231000000:2800:A4D98918D50BAC811110BC64C610C755C99F3B63A6280948308F80EAFB21165D.png)

For details about the development guide of this scenario, see [Time Selection Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section147288193403).

#### Ticket Query Page

The ticket query result page displays the train schedule cards for the query date. You can keep the original layout on foldable devices and use the split-view layout on tablets and PCs, delivering a higher efficiency of presenting ticket information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095810.23402683624801583158623348513403:50001231000000:2800:BE74D794837AD3F6F92D94F8902FADA4513A88A4885B445C42718DCFA18086D3.png)

After a user swipes up the page, the date is moved up to the title bar, the tab page and operation blocks in the upper part, and the toolbar in the lower part are collapsed to display more train details.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095810.00481558353723996199796171743578:50001231000000:2800:80DB231A549B16D1B595A90F32372B48FAA9E66084F62CD73D2E655794D8E4C4.png)

For details about the development guide of this scenario, see [Swiping Up to Query Tickets](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section052546194213).

#### Ticket Information Filling Page

The split-view layout on tablets and PCs allows users to select the train number on the left while entering passenger details on the right, improving users' ticket booking efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095811.59887678172437382083523706833811:50001231000000:2800:24CA6EB65D8212AD660D9CEC239D1D4EEE6B1DA656CDA870EA05418EF39B74C9.png)

For details about the development guide of this scenario, see [Ticket Information Filling Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section3911202734415).

#### Order Submission Page

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095811.72455750736646996181983463469645:50001231000000:2800:39329411068116918901F0E5AE9470C8EBBCD89022DC6030C838BE579EAC7DD2.png)

#### Order

#### Order Details Page

Smartphones use the list layout, and foldable devices, tablets, and PCs use the grid layout. In these scenarios, the order page can directly display the information about tickets to be paid or booked.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095812.83114256401934877782457123806622:50001231000000:2800:199881A450B92B753BFA34C9D93945DD9110ED679028FA0A6E46B54F75D5D554.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095812.07997562854409985388455065392161:50001231000000:2800:6755425EF60B503C416F26FFFC13F2CAF2F2047839EB1035FC7074BE51B7ED53.png)

For details about the development guide of this scenario, see [Order Information Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section755015294519).

#### Paid Orders Page

The split-view layout on tablets and PCs allows users to view orders on the left and order details on the right, improving operational efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095813.45323277206548103837313232751460:50001231000000:2800:A40959E35DE8A9229117B5E71812D3718CB11211C9210CBF9D1284572C3054F8.png)

#### Live Notification Page

Live notification is a form that helps users focus on ongoing tasks and quickly view and process the notified events in a timely manner. It can be a live capsule or a live card. It is very useful in scenarios such as ticket booking and travel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095813.42997720688707487705249656183365:50001231000000:2800:CCE5A3BE300426E56A1DB7CC5C4389FA6F7C6203FB4D295DB4FE620040FD6237.png)

#### Hotel

#### Home Page

Using card-style ad images with an extended layout on wide-screen devices is recommended. The cards should transform according to the physical dimensions of the device, with the image content automatically cropped to adapt to the layout. Ensure that the card-style ad image is displayed properly on multiple devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095814.36249959585711589688199604996313:50001231000000:2800:C99B8C3B31F5E88216B95C8B3C65482EE4AAC0101A7FD1FC45715700DEEEFCD9.png)

For details about the development guide of this scenario, see [Hotel Home Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section41871019476).

#### Rankings Page

Use immersive banners on smartphones and foldable devices and adopt a left-right asymmetric layout (with a larger banner on the left and a smaller one on the right) for tablets and PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095814.51838807612845701885114206923127:50001231000000:2800:C3A9BAAC9813A827016A5C7FA349D79B4798ED5A0D2A6779DBA34C37BC4B7C6C.png)

For details about the development guide of this scenario, see [Hotel Ranking Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section159523974711).

#### Details Page

On smartphones, use a vertically stacked layout where the top section supports horizontal swiping through hotel images, and the bottom section contains the details in a vertically scrollable area. On wide-screen devices, employ a left-image, right-details layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095815.16396299960977984572405016808354:50001231000000:2800:FAC7E78EBC4857DEAF104B4603B9305EA965842B51D6877C5479C7C9383BA67D.png)

For details about the development guide of this scenario, see [Hotel Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-accommodation#section185431244812).
