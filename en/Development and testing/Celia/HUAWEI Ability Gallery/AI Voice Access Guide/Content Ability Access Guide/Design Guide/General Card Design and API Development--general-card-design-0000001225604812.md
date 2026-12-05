---
title: "General Card Design and API Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/general-card-design-0000001225604812
fileName: general-card-design-0000001225604812
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > Content Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# General Card Design and API Development

Content abilities can be presented by card or voice. If you want to present them by card, you can call online card templates on the console of HUAWEI Ability Gallery through certain configurations. The configurations take effect on and adapt to various device models, including mobile phones, large screens, watches, speakers, and head units. This document describes how to design a card online using an appropriate template and develop the API for calling the card based on the API response example obtained during card design.

#### **1. Accessing the Fulfillment Page**

Sign in to the console of HUAWEI Ability Gallery and go to **Configure**. Configure the intent, and then configure the card style and obtain the example of the API response.

1) On the **Edit fulfillment** page, select **API**for **Card data source**.

2) Click**Set**under **Web service card instance**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162900.03491192631324471293232348533027:50001231000000:2800:0F959E16CE65F39A54EF0CD02D1B00348E3A75AF2E2992741B59212969CFA3FA.png?needInitFileName=true?needInitFileName=true)

#### **2. Creating a Card Instance**

In the dialog box displayed after you click **Set**, enter the card instance name and click **OK**. The page for configuring the card style is displayed.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162900.57580353359665130872158253368899:50001231000000:2800:23B514CBDA17C4826B17D90A1D69C0253826F9586B725A74042989CA1192A1EA.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.08115053392639093673247388449089:50001231000000:2800:E76CBAF1326570FFFB413EFC4CF163FBD47CF33135A604B317C81585D0CE91A3.png?needInitFileName=true?needInitFileName=true)

#### **3. Selecting and Configuring a Card Template**

Select **Plain text**, **Graphic**, or**Grid**in the **General template** section.

**General elements on a card**

| Element | Description |
| --- | --- |
| Main information | Pay attention to the following when configuring main information: 1. Tags can be inserted after the main information, and the tag style, text, and color can be customized. The text color cannot be changed. The tag text can contain a maximum of six characters. 2. You can highlight two fields in the main information text. |
| Auxiliary information | Pay attention to the following when configuring auxiliary information: 1. You need to group fields in auxiliary information. One to four groups are supported. 2. You need to select the text type. 3. You need to set symbols and lists. |
| Operation area | You can configure the button name, redirection address, and data source. |

#### **(1) Overall configuration of the Text template**

The**Text** template is suitable for displaying plain text. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.52062566617998670776127176715345:50001231000000:2800:273BAFF6169D0F92F0CA544E11A0B93BD45FD1F3B3B22B390AFB11ED1D17E207.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between **0** and **3**. |
| Main information location | Select **Line 1** or **Line 2** from the drop-down list. If you select **Line 2**, auxiliary information in line 1 must be a single-line text, instead of tags only, with no grouped fields, symbols or lists. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(2) Overall configuration of the Graphic template**

The **Graphic** template is suitable for displaying basic information. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.63746558694337320240638658701136:50001231000000:2800:AA87578B03170C7AD4DEE86904C0CABED599FC85ADCD9D44E809EFF17E2336C2.png?needInitFileName=true?needInitFileName=true)

**Card style parameters**

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between**0** and **3**. |
| Main information location | Select a location from the drop-down list. |
| Image scaling | The options include **1:1**, **3:2**, and **3:4**. In the **Graphic** template, the image is fixed on the right and its scaling cannot be adjusted. |
| Function tag | The options include **None**, **Rating**, **Time**, **Duration**, **Updated episode count**, and **Custom**. The text can be customized but the color is fixed. |
| Operations tag | The options include **None**, **Hot**, **Latest**, **VIP**, **Recommended**, and **Custom**. When the location of main information is **Line 2**, you cannot set auxiliary information (including its field groups, text type, symbols, and list) in line 1. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of**General elements on a card**.

#### **(3) Overall configuration of the image-type Grid template**

The image-type **Grid** template is suitable for displaying one or multiple pieces of image-based content. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.89575665436351553621336404799801:50001231000000:2800:E9D75E37256AE81514DD886F3CC47152F4439BAA0F1DEFFADDF5BA93C9907316.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** or **None** as required. |
| Line number | Select **Odd** or **Even**. Note that you cannot select **Even** when **Image scaling** is set to **2:1** or **3:4**. If you select **Even**, the content cannot be swiped left or right. |
| Image scaling | The options include **2:1**, **1:1**, **3:2**, and **3:4**. |
| Image function tag | Select **Yes** or **None** as required. |
| Image operations tag | Select **Yes** or **None** as required. |
| Number of auxiliary texts | The options include **0**, **1**, and **2**. |
| Performance | Select **None**, **Button only**, **Data source only**, or**Button + data source** for **Style**under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(4) Overall configuration of the icon-type Grid template**

Currently, the icon-type **Grid** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.20407972578945512443071514940760:50001231000000:2800:7D8AB0D14079DAA4F5F6FD940EACC802DE23A622BDCE5EC7B1482070349F630D.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** to display or **No** to not display a title. |
| Style | Select **Round** or **Square** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or Button + data source for Style under **Performance**. A maximum of three buttons can be displayed. |

**Template Stitching**

If you choose a **Graphic** template as the upper part when creating a card, you must use an icon-type **Grid** template as the lower part of the card.

You need to configure the two parts respectively, following configuration rules of the corresponding template.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.28011643541010721145025440777641:50001231000000:2800:04D5F42D6320F5AC8798DBFF4709317ECA91036A1733FF84342D2B4FB42B7776.png?needInitFileName=true?needInitFileName=true)

#### **(5) Overall configuration of the List template**

The **List** template is suitable for displaying information in a list, and it can be configured for head units. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.15637178375142682674090063109634:50001231000000:2800:BE6934A80903C3151A91C5BCC7BC6562717A6C3DD1CB4D12D74F39C72413758C.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Display list title | Select **Yes** or **No** as required. |
| Display image | Select **Yes** or**No** as required. |
| Image position | Select**Left**or **Right** as required. |
| Image scaling | Select one of the following options as required: **1:1**, **3:2**, **3:4**, **Avatar**, and **App icon** |
| Image function tag | Select **Yes** or **No** as required. |
| Operations tag | Select **Yes** or **No** as required. |
| Number of auxiliary texts | Select one of the following options as required: **0**, **1**, **2**, and **3** |
| Display content source | Select **Yes** or **No** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

#### **(6) Overall configuration of the Full image template**

Currently, the **Full image** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162901.34081694783537719629062941867571:50001231000000:2800:6BDBB77F7095AFC11B1B822FACD817CFE5DACE53AC788F1407BA79A1738DF27E.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Image scaling | Select **2:1** or **5:2**as required. |
| Number of auxiliary texts | Select **0** or **1** as required. |
| Main information location | Select **Line 1** or**Line 2** as required. |

#### **4. Downloading the API Response Example**

After configuring the card style, you can view the card effect in the preview area in the middle of the page. In addition, you can switch the display mode, display size, and text size and preview the effect under these configurations.

You can also click the download button in the lower right corner to download the corresponding API response example. Develop your API based on the example, and ensure that the parameters in your API are passed following the example's structure.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162902.14001737535533696394022730525228:50001231000000:2800:919E5AA9AF126B472CF22DA9F48E5C495DE1F7C78577568AD93B590FC4A242DA.png?needInitFileName=true?needInitFileName=true)

#### **5. Saving the Card Instance**

Click **Save** in the upper right corner to save the current card style design.

Go back to the**Edit fulfillment** page to view whether the card instance is successfully saved.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162902.32471351992659010551356570920392:50001231000000:2800:5EEBAB2B68C5931D2BC7F3B02C82650E76EED5A58141CAE9D2C5EEEFAA23C788.png?needInitFileName=true?needInitFileName=true)
