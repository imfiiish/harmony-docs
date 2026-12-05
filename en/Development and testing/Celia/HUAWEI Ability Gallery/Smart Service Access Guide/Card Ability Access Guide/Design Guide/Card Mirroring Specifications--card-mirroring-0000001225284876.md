---
title: "Card Mirroring Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-mirroring-0000001225284876
fileName: card-mirroring-0000001225284876
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# Card Mirroring Specifications

#### **Card Mirroring Specifications**

This document describes the specifications for mirroring ability cards.

Languages such as Arabic, Persian, and Hebrew, are written from right-to-left (RTL), which is opposite direction of most major world languages, such as English. When an ability needs to be released to countries and regions where RTL languages are used, or the card content needs to automatically change the display direction with the system language, it is recommended that when completing translation and regional feature adaptations, you account for RTL languages and user habits for interactive elements, such as text, UI layout, gesture-based operations, animations, and icons.

#### **Mirrored Layout Examples**

1. In a left-to-right (LTR) language, display LTR characters from left to right, as shown in card 1.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.91722601178651130789657529042072:50001231000000:2800:357D5BA620EE05A34D05047A57CEE1345E107FB24A07D80A0E97D2A401DB7B03.png?needInitFileName=true?needInitFileName=true)

2. In an RTL language, display RTL characters from right to left, as shown in card 2.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.87246152375104514955899011443959:50001231000000:2800:1AE6424B73496747219CB9B3BA6402E4334500AAE78E7F1E058A369BD08E2981.png?needInitFileName=true?needInitFileName=true)

3. In an RTL language with LTR characters, determine the layout of LTR characters based on the basic direction (that is, RTL) of the language, but display the characters from left to right, as shown in card 3.

The layout of UI elements in a card is determined by the system language. For example, if a user changes the system language from English to Arabic, the UI elements in the card need to be arranged from right to left, even if the card content has not been translated into Arabic.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.23631315268550730247445895318664:50001231000000:2800:769D4DB2C3844C7C226507F6221F3EB3B158074ED0E3396A59F1DC8AB1743DBB.png?needInitFileName=true?needInitFileName=true)

#### **Mirroring Specifications**

| UI Element | Display Direction for an LTR Language | Display Direction for an RTL Language |
| --- | --- | --- |
| Timeline | Progress an illustrated sequence of events from left to right. | Progress an illustrated sequence of events from right to left. |
| Intent | Use the right arrow (→) to indicate forward motion. | Use the left arrow (←) to indicate forward motion. |
| Text | Read sentences from left to right. | Read sentences from right to left. |
| Digit | Display digits from left to right. | Display digits from left to right. |
| Image | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.95531485811153875578203103169075:50001231000000:2800:FF4EB2B20B71173DA5C3299E9CEEBB425397D4007D8241568CD8D497B7BF6290.png?needInitFileName=true?needInitFileName=true) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.03271928519796707368117054219457:50001231000000:2800:15496E48E6CA45D1C12E7C02050AB561FE6D1890E0BD5CBB5D14F6AB8954269C.png?needInitFileName=true?needInitFileName=true) |
| Star icon | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162835.71891266319028607709078375463540:50001231000000:2800:E223B8391AD65581038C03065FD6176EBD33E4E34BA62806E440FDED48E2F7AE.png?needInitFileName=true?needInitFileName=true) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.31119584139983211147640962598996:50001231000000:2800:3193A0CFB5951FE3DCB51606B86ED457A9A46B19573CD94ED8999BA03D5E0048.png?needInitFileName=true?needInitFileName=true) |
| Operations tag | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.87240587410870016793202404975641:50001231000000:2800:9D8429E713A7AAB6082F84998C1E5970D0517862E1B6663E9E72085D0A7FAA3B.png?needInitFileName=true?needInitFileName=true) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.44697647951486416155056256160987:50001231000000:2800:3ACC7BE87F5721BFDEE925A1C0784517EB494C5D98DD2D0779CC1A824225D5D9.png?needInitFileName=true?needInitFileName=true) |
| Icon with a visual center or direction | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.31474907964228596766702044188444:50001231000000:2800:0E90C0AC9E4F581FED87628DBCAAE8D1FCC88D9F20F5583C957887931882532A.png?needInitFileName=true?needInitFileName=true) | Check box (The mark √ does not need to be mirrored.) |
| Check box (The mark √ does not need to be mirrored.) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.79088516221669474704426202441128:50001231000000:2800:7C176EA0BDE1C1CCF0EA511C4713DA5EBA82C167A5AE90F8D81A5F1724BA58EC.png?needInitFileName=true?needInitFileName=true) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.69847430828597562662804033627824:50001231000000:2800:BA222263430BAE6AC35546AB3BCBE4B991CCB8F778C2AEF1BC766AEB2D55190C.png?needInitFileName=true?needInitFileName=true) |
| Ellipsis (used to truncate long sentences) | ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.07213786089863704997522234049091:50001231000000:2800:6AE898BD7EAB0EA0BC88D2D3F4596894E68E6EEC669D0468024F2C58A289294D.png?needInitFileName=true?needInitFileName=true) | 正在上传... |

#### **Exceptions**

There are some exceptions in mirroring UI elements.

1. Icons, images, and logos of international standard organizations, countries, governments, and enterprises do not need to be mirrored. For example, the Bluetooth icon is a trademark and does not need to be mirrored.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.21745530562537027201534720660853:50001231000000:2800:FEA200D67631BE24D4ADDFBA9B78C1E74452BDCC1E8C889EDBADE396C198AE7D.png?needInitFileName=true?needInitFileName=true)

2. The brightness icon (gradient transition icon) needs to be mirrored. In English, the left half indicates dark and the right half indicates bright. In Arabic, the left half indicates bright and the right half indicates dark.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.36728860576195091488186564545229:50001231000000:2800:4820185C70C05F9160B369F25D4F8EE8D04DF3F7C71C400BB8070ACF79DC3AFF.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.30628163237377450139509439319048:50001231000000:2800:B0D5C1FF1F6485BF64051335BA8FF1BB14E6856EB8B8D77CF078D15D65021209.png?needInitFileName=true?needInitFileName=true)

3. Physical images, such as animated icons, clock icons, profile pictures, and photos, do not need to be mirrored. For example, the SIM card toolkit icon animates SIM cards and does not need to be mirrored.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.26816506759109491613820422951653:50001231000000:2800:B006D44DCE3E3E53DFC2650A53369BD47D07161FF3975BA0A44D8A8541664908.png?needInitFileName=true?needInitFileName=true)

4. Animated icons with an alignment indication need to be mirrored. For example, the edit and notepad icons, with a text alignment indication, need to be mirrored.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.43809841009214135882752397471734:50001231000000:2800:C1A30960B2172BCC3A5738C5FD8AA06E2F28E0BC4ADCD12D08B32A55B5B4D862.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162836.43336770390012635741727058394145:50001231000000:2800:EF1385211FB1526FA82821CB7B68B09B23FDA895B5395360F3D0346BD6926AD2.png?needInitFileName=true?needInitFileName=true)

The exception specifications are sorted by priority in descending order. If a UI element meets more than one exception specifications, the one with a higher priority applies. For example, if there is an animated enterprise icon, follow the first exception specification and do not mirror it.
