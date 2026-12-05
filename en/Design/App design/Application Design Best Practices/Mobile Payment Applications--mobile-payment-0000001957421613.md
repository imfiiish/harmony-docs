---
title: "Mobile Payment Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/mobile-payment-0000001957421613
fileName: mobile-payment-0000001957421613
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2026-11-13 13:06:57"
---
# Mobile Payment Applications

Mobile payment applications mainly include typical service scenarios such as acceptance and payment, balance, bill, scanning, and transfer. Such apps need to make full use of the advantages of large-screen devices to improve the browsing and interaction efficiency during the design and adaptation of multi-end devices.

For details about the development guide of this scenario, see [Mobile Payment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-mobile-payment).

#### Home Page

For mobile payment applications, the home page provides rich information such as entry icons, ad images, and cards. During multi-device wide-screen adaptation, the extended layout and repetition layout can be used to display more information.

- Fixed number of entries: If the number of entry icons is fixed and cannot be increased due to service reasons, the icon background can be deformed to provide a more beautiful and comfortable layout for wide-screen devices to avoid excessive white space between entry icons.
- Adaptive change of the number of entries: The number of entry icons changes with the width of the device screen. More icons can be displayed in a row on the wide-screen device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/xuIUtRMaSqiTuY8h7jDBng/en-us_image_0000002330924762.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF7846D9807EC628806947F5AF76FD52961E8D7432736C7B060C5BA24CC0784D)

#### Acceptance & Payment Page

Page windowing: During wide-screen device adaptation, if there are a small number of elements on a page and many blanks on both side of the screen, you can use a shallow window to carry the original page to prevent elements from being improperly enlarged and the spacing from being excessively stretched, effectively reducing page jumps and achieving lightweight interaction.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/1WbUi96zT5qC-qxaCLqtmw/en-us_image_0000002364843077.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=576BFD07ADEFDFA45906BBBC538BE063C6E4AA61A75685752F235983B0E4DCE2)

#### Balance Page

Orientation layout: For the balance page on wide-screen devices, consider using the orientation layout, which involves rearranging page elements from a top-bottom layout to a left-right one. By doing so, components like cards and lists can be prevented from being excessively stretched horizontally on wide-screen devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/iruXiw3qTUKyXHK7sufadA/en-us_image_0000002364803205.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB7C7C9AD78FFA92714D0907ED3C805A899424B69E98CA7D54504F6F0F1027FA)

#### Bills Page

Split-view layout: The bills page can use the split-view layout on a wide-screen device with the bill list on the left and the income and expense analysis data of the current month on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/QcvAQKV_Qhebx_WhDgorag/en-us_image_0000002364803209.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=D14DEBB19961B6FEDA7862FC1A4895F227E0D3E0469DD870E4969AEC67370780)

#### Scan Page

Shallow window: When adapting the san function on a wide-screen device, you can also use the shallow window to effectively reduce the number of page jumps and achieve lightweight interaction.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/xqzmLLtwSKOyexNEeM0IUQ/en-us_image_0000002364803213.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=39344D114C42888E4E60B7853F4DF7054E9834C4AD4C8FC2E0C5453E61AFF78D)

#### Cards & Bank Card Page

Card pages can use the repetition layout to increase the number of displayed card columns and the amount of displayed page information. For example, a bar phone displays one column of cards, a foldable device displays two columns of cards when unfolded, and a tablet or PC displays three columns of cards.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/O4xTnyjZTQ2idg94qC0_Bg/en-us_image_0000002364803201.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=2464ECAA2B5CF68771E9E6A124CED500622FA3619F0E97C9BB31698370484A8F)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/UtAhetOmTnaUV7bOOXq5kA/en-us_image_0000002330924794.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=401D9B2BFB8876B724DBF6E842FAAE70AFB1B50B28B838A5D3F17299321FDE2A)

Example of displaying more columns of cards horizontally on a wide-screen device

#### Transfer & Payment Page

On the transfer and payment pages, shallow windows can be used on wide-screen devices to carry the original pages. This can avoid too many blanks on the pages due to insufficient elements, reduce page jumps, and achieve lightweight interaction.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/lpzbBqe8TZSD3K_yB4YdzQ/en-us_image_0000002330764958.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=725403EB3C9440085BF7C875A909BE00C19A0FACA1DE05B92053C613B8920173)

Example of the transfer information page displayed in a shallow window

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/80nhQop4R2OUJiZsLOKWOQ/en-us_image_0000002330924786.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA6D56D286BFF8C829DBFE759682BA160D1DADFC423CAF9A66382EA1E177FB22)

Example of the payment page in a shallow window

#### Service Widget

It is recommended that mobile payment apps display core functions or important information on the home page as service widgets. Users can tap the widgets to quickly access the corresponding function screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/qgUo1hOVTfuRs8BnKOvyyg/en-us_image_0000002364843101.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3B9DF10C9EE06815117D1704756439F82AF3710AE0923639C804B7A5406BE23)
