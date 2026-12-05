---
title: "General Card Design and API Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/general-card-design-0000001269884933
fileName: general-card-design-0000001269884933
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide > Content Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# General Card Design and API Development

Content abilities can be presented by card or voice. If you want to present them by card, you can call online card templates on the console of HUAWEI Ability Gallery through certain configurations. The configurations take effect on and adapt to various device models, including mobile phones, large screens, watches, speakers, and head units. This document describes how to design a card online using an appropriate template and develop the API for calling the card based on the API response example obtained during card design.

#### **1. Accessing the Fulfillment Page**

Sign in to the console of HUAWEI Ability Gallery and go to **Configure**. Configure the intent, and then configure the card style and obtain the example of the API response.

1) On the **Edit fulfillment** page, select **API** for **Card data source**.

2) Click **Set** under **Web service card instance**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.24331052411656699049991315793685:50001231000000:2800:6D512567D91A78BD3015B9009A1A4B9A42890F3D938064B8652E27F939F7F9AA.png?needInitFileName=true?needInitFileName=true)

#### **2. Creating a Card Instance**

In the dialog box displayed after you click **Set**, enter the card instance name and click **OK**. The page for configuring the card style is displayed.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.63900282820778551326175513407753:50001231000000:2800:316FF9562545D8D8635E80EB9F5077457DEC4A9D5EBBC227FA60A52F2394CE49.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.01011881958811385606944914839075:50001231000000:2800:CF1BAC4465298E5615105C50254711FBF23357DCEF041EE7E8F52F7908F5072F.png?needInitFileName=true?needInitFileName=true)

#### **3. Selecting and Configuring a Card Template**

Select **Plain text**, **Graphic**, or **Grid** in the**General template** section.

**General elements on a card**

| Element | Description |
| --- | --- |
| Main information | Pay attention to the following when configuring main information: 1. Tags can be inserted after the main information, and the tag style, text, and color can be customized. The text color cannot be changed. The tag text can contain a maximum of six characters. 2. You can highlight two fields in the main information text. |
| Auxiliary information | Pay attention to the following when configuring auxiliary information: 1. You need to group fields in auxiliary information. One to four groups are supported. 2. You need to select the text type. 3. You need to set symbols and lists. |
| Operation area | You can configure the button name, redirection address, and data source. |

#### **(1) Overall configuration of the Text template**

The **Text**template is suitable for displaying plain text. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.96955220811640067370243523931598:50001231000000:2800:9D757BCD2C881992F40B61CDEC520D7AAF903BF0921083D0ECB04D9B710BA661.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between**0** and **3**. |
| Main information location | Select**Line 1** or **Line 2** from the drop-down list. If you select**Line 2**, auxiliary information in line 1 must be a single-line text, instead of tags only, with no grouped fields, symbols or lists. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(2) Overall configuration of the Graphic template**

The **Graphic** template is suitable for displaying basic information. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.96764165338602013353339815072068:50001231000000:2800:D45B685024578C271997C2124604CD1AA32542DE5B527FF597CF10B72E611465.png?needInitFileName=true?needInitFileName=true)

**Card style parameters**

| Parameter | Description |
| --- | --- |
| Main information type | Select **Text** or **Number** as required. |
| Number of auxiliary texts | Set this parameter to an integer between **0** and **3**. |
| Main information location | Select a location from the drop-down list. |
| Image scaling | The options include **1:1**, **3:2**, and **3:4**. In the **Graphic**template, the image is fixed on the right and its scaling cannot be adjusted. |
| Function tag | The options include **None**, **Rating**, **Time**, **Duration**, **Updated episode count**, and **Custom**. The text can be customized but the color is fixed. |
| Operations tag | The options include **None**, **Hot**, **Latest**, **VIP**, **Recommended**, and **Custom**. When the location of main information is **Line 2**, you cannot set auxiliary information (including its field groups, text type, symbols, and list) in line 1. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of**General elements on a card**.

#### **(3) Overall configuration of the image-type Grid template**

The image-type **Grid** template is suitable for displaying one or multiple pieces of image-based content. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.47213783576823285512732828793558:50001231000000:2800:6C0FD52DDCE1ADD2BA3D66F695DBFD22CEFCD5E0486C6B79686ED4A04FA8C837.png?needInitFileName=true?needInitFileName=true)

**Card style parameters**

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** or **None** as required. |
| Line number | Select **Odd** or **Even**. Note that you cannot select **Even** when **Image scaling** is set to **2:1** or **3:4**. If you select **Even**, the content cannot be swiped left or right. |
| Image scaling | The options include **2:1**, **1:1**, **3:2**, and **3:4**. |
| Image function tag | Select **Yes** or **None** as required. |
| Image operations tag | Select **Yes**or **None** as required. |
| Number of auxiliary texts | The options include **0**, **1**, and **2**. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

When configuring a selected parameter (of main information or auxiliary information), please refer to the description in the table of **General elements on a card**.

#### **(4) Overall configuration of the icon-type Grid template**

Currently, the icon-type **Grid** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162848.72486848117631628476118189513735:50001231000000:2800:6CA536D6D39E9083C93FD9CB1A722AF89BC8726CACF5F4B25D7DF36FAE264980.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Grid title | Select **Yes** to display or **No** to not display a title. |
| Style | Select **Round** or **Square** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

**Template Stitching**

If you choose a **Graphic** template as the upper part when creating a card, you must use an icon-type **Grid** template as the lower part of the card.

You need to configure the two parts respectively, following configuration rules of the corresponding template.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162849.78322676855423147244203313306206:50001231000000:2800:0B158CB90D782AB1E669A3B6F521D84B36FF2F2EF407404009F1CF4D83D6E8C1.png?needInitFileName=true?needInitFileName=true)

#### **(5) Overall configuration of the List template**

The **List** template is suitable for displaying information in a list, and it can be configured for head units. You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162849.09095362820164090147635981360389:50001231000000:2800:FE295035719263203057419B57251A77FFEBFDF87C4FBF528545F94EBB2EC283.png?needInitFileName=true?needInitFileName=true)

Card style parameters

| Parameter | Description |
| --- | --- |
| Display list title | Select **Yes**or **No** as required. |
| Display image | Select **Yes**or **No** as required. |
| Image position | Select**Left**or **Right** as required. |
| Image scaling | Select one of the following options as required: **1:1**, **3:2**, **3:4**,**Avatar**, and **App icon** |
| Image function tag | Select **Yes** or**No** as required. |
| Operations tag | Select **Yes** or **No** as required. |
| Number of auxiliary texts | Select one of the following options as required: **0**, **1**, **2**, and **3** |
| Display content source | Select **Yes** or **No** as required. |
| Performance | Select **None**, **Button only**, **Data source only**, or **Button + data source** for **Style** under **Performance**. A maximum of three buttons can be displayed. |

#### **(6) Overall configuration of the Full image template**

Currently, the **Full image** template can only be configured for mobile phones.

You only need to select and drag the template from the left menu to the middle area. Then you can configure the card style on the right and view the structure of the API response in the lower part of the page.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162849.95342271710875104610031292280234:50001231000000:2800:103035353B10D7EBE4EC6F4A7962985E0FBC6F68D854C8DFB6F897CE587DECD6.png?needInitFileName=true?needInitFileName=true)

| Parameter | Description |
| --- | --- |
| Image scaling | Select **2:1** or **5:2** as required. |
| Number of auxiliary texts | Select **0** or **1** as required. |
| Main information location | Select **Line 1** or **Line 2** as required. |

#### **4. Downloading the API Response Example**

After configuring the card style, you can view the card effect in the preview area in the middle of the page. In addition, you can switch the display mode, display size, and text size and preview the effect under these configurations.

You can also click the download button in the lower right corner to download the corresponding API response example. Develop your API based on the example, and ensure that the parameters in your API are passed following the example's structure.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162849.51991965804646025870212684071265:50001231000000:2800:9EB9DD459C9D110BDADFD5183B7B99445BB2E6376BDAA07FF25E92D772A3AE2B.png?needInitFileName=true?needInitFileName=true)

#### **5. Saving the Card Instance**

Click **Save** in the upper right corner to save the current card style design.

Go back to the **Edit fulfillment**page to view whether the card instance is successfully saved.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162849.25412039552559168429770001502652:50001231000000:2800:AE6381B5A032F217539E879726D264DB469441B1A9015DB788C58F2194E6B73D.png?needInitFileName=true?needInitFileName=true)
