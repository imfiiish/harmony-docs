---
title: "General Card Design and API Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/general-card-design-0000001225604784
fileName: general-card-design-0000001225604784
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# General Card Design and API Development

Content abilities can be presented by card or voice. If you want to present them by card, you can call online card templates on the console of HUAWEI Ability Gallery through certain configurations. The configurations take effect on and adapt to various device models, including mobile phones, large screens, watches, speakers, and head units. This document describes how to design a card online using an appropriate template and develop the API for calling the card based on the API response example obtained during card design.

#### **1. Accessing the Fulfillment Page**

Sign in to the console of HUAWEI Ability Gallery and go to **Configure**. Configure the intent, and then configure the card style and obtain the example of the API response.

1) On the **Edit fulfillment** page, select **API** for **Card data source**.

2) Click **Set** under **Web service card instance**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.66306542440681022455449188257072:50001231000000:2800:C5E7C2D12732DEAA0A53A7A6DD7BB6B051F46670B58A23B880652EEC728BFAFD.png?needInitFileName=true?needInitFileName=true)

#### **2. Creating a Card Instance**

In the dialog box displayed after you click**Set**, enter the card instance name and click **OK**. The page for configuring the card style is displayed.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.34081938986950081655587966625483:50001231000000:2800:0FFAA86E9C3A287EC1C380EBD35C6019177CFF9C3B6AF98AA5CD0E9AD4C1EB30.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.44945783644779299904831462618072:50001231000000:2800:FEB591B87F2FC5D8A82C926E3592905844FE94DFC23B92B0CC31253E70DAFF41.png?needInitFileName=true?needInitFileName=true)

#### **3. Selecting and Configuring a Card Template**

Select **Plain text**, **Graphic**, or **Grid** in the **General template** section.

**General elements on a card**

| Element | Description |
| --- | --- |
| Main information | Pay attention to the following when configuring main information: 1. Tags can be inserted after the main information, and the tag style, text, and color can be customized. The text color cannot be changed. The tag text can contain a maximum of six characters. 2. You can highlight two fields in the main information text. |
| Auxiliary information | Pay attention to the following when configuring auxiliary information: 1. You need to group fields in auxiliary information. One to four groups are supported. 2. You need to select the text type. 3. You need to set symbols and lists. |
| Operation area | You can configure the button name, redirection address, and data source. |

#### **(1) Overall configuration of the Text template**

The **Text**template is suitable for displaying plain text. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.67424458390021290299330294535231:50001231000000:2800:090F1BEA2DCD1AD4E958054F9F0605602690E768A98851B675898733866B4F2C.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between **0** and **3**. |
| Main information location | Select **Line 1** or **Line 2** from the drop-down list. If you select **Line 2**, auxiliary information in line 1 must be a single-line text, instead of tags only, with no grouped fields, symbols or lists. |
| Performance | Select **None**, **Button** **only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(2) Overall configuration of the Graphic template**

The **Graphic** template is suitable for displaying basic information. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.64596607563402611422816014080404:50001231000000:2800:17B9CE454357CB1A53478D99C05452AF3A9ED6A871350E81C8A70986CEE8345C.png?needInitFileName=true?needInitFileName=true)

**Card style parameters**

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between **0** and **3**. |
| Main information location | Select a location from the drop-down list. |
| Image scaling | The options include **1:1**, **3:2**, and **3:4**. In the **Graphic** template, the image is fixed on the right and its scaling cannot be adjusted. |
| Function tag | The options include **None**, **Rating**, **Time**, **Duration**, **Updated episode count**, and **Custom**. The text can be customized but the color is fixed. |
| Operations tag | The options include **None**, **Hot**, **Latest**, **VIP**, **Recommended**, and **Custom**. When the location of main information is **Line 2**, you cannot set auxiliary information (including its field groups, text type, symbols, and list) in line 1. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(3) Overall configuration of the image-type Grid template**

The image-type **Grid** template is suitable for displaying one or multiple pieces of image-based content. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.31594137912283890718554182256889:50001231000000:2800:EF9CADEE37530F2D2C519F79AF32D4F4908B7FF5BAF0FB84EF6EFB86D5638E7C.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** or **None** as required. |
| Line number | Select **Odd** or **Even**. Note that you cannot select **Even** when **Image scaling** is set to **2:1**or **3:4**. If you select **Even**, the content cannot be swiped left or right. |
| Image scaling | The options include **2:1**, **1:1**, **3:2**, and **3:4**. |
| Image function tag | Select **Yes** or **None** as required. |
| Image operations tag | Select **Yes** or **None** as required. |
| Number of auxiliary texts | The options include **0**, **1**, and**2**. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(4) Overall configuration of the icon-type Grid template**

Currently, the icon-type **Grid** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162815.48596287351159584035780102161878:50001231000000:2800:E913D604AA289D2A2406B8A80FAB4B93E77B92FEE0F56B1364138462D1793E8C.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** to display or **No** to not display a title. |
| Style | Select**Round** or **Square** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or **B****utton + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

**Template Stitching**

If you choose a **Graphic** template as the upper part when creating a card, you must use an icon-type **Grid** template as the lower part of the card.

You need to configure the two parts respectively, following configuration rules of the corresponding template.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162816.05760040541907877643400317925824:50001231000000:2800:AA2E87F99C295B18B29CB84B9340C743F4FF42E7175B602E3ED50E6237CC8B3E.png?needInitFileName=true?needInitFileName=true)

#### **(5) Overall configuration of the List template**

The**List** template is suitable for displaying information in a list, and it can be configured for head units. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162816.88780517770782680554785736081498:50001231000000:2800:8F3C26C4AB058FC84DAC9F5195AEA11A07DAA7AD1A37D1EF390F85CC8ABE310A.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Display list title | Select **Yes**or **No** as required. |
| Display image | Select **Yes** or **No** as required. |
| Image position | Select **Left** or **Right** as required. |
| Image scaling | Select one of the following options as required: **1:1**, **3:2**, **3:4**, **Avatar**, and **App icon** |
| Image function tag | Select **Yes** or **No** as required. |
| Operations tag | Select **Yes** or **No** as required. |
| Number of auxiliary texts | Select one of the following options as required: **0**, **1**, **2**, and **3** |
| Display content source | Select **Yes** or **No** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for Style under**Performance**. A maximum of three buttons can be displayed. |

#### **(6) Overall configuration of the Full image template**

Currently, the **Full image** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162816.51658489497209534837788848212105:50001231000000:2800:571628C62381C051809B04BA6B7CDB59DEBFDF1EABAE351D24576431236E9B4C.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Image scaling | Select **2:1**or **5:2**as required. |
| Number of auxiliary texts | Select **0** or **1** as required. |
| Main information location | Select **Line 1**or**Line 2** as required. |

#### **4. Downloading the API Response Example**

After configuring the card style, you can view the card effect in the preview area in the middle of the page. In addition, you can switch the display mode, display size, and text size and preview the effect under these configurations.

You can also click the download button in the lower right corner to download the corresponding API response example. Develop your API based on the example, and ensure that the parameters in your API are passed following the example's structure.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162816.86820981809802744836327095121054:50001231000000:2800:D9572437E16B910E5C4AC974A9CDA083E616AFE43DDD8D83AE4DAB8CF4CF8EDE.png?needInitFileName=true?needInitFileName=true)

#### **5. Saving the Card Instance**

Click **Save** in the upper right corner to save the current card style design.

Go back to the **Edit fulfillment** page to view whether the card instance is successfully saved.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162816.34889150396786095384497522027605:50001231000000:2800:0C3496AB200C77CD9A560F3E487FD41004E829FCF695D602154DA29F8682EA46.png?needInitFileName=true?needInitFileName=true)
