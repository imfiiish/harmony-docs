---
title: "Creating an In-App Product"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-create-product-0000001099854866
fileName: agc-help-create-product-0000001099854866
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Operating an App > Product Management"
updated: "2025-09-23 03:14:06"
---
# Creating an In-App Product

|  |  |
| --- | --- |
| You can use Huawei Product Management System (PMS) to host in-app product information on Huawei server, facilitating management of in-app product prices and global promotion of your apps. In addition, you can increase app exposure on the app details page through [product marketing](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/managing-product-marketing-0000001100014696#EN-US_TOPIC_0000001100014696). You can add products [one by one](#section873719282516) or [in batches](#section173850553264) in AppGallery Connect. Besides, you can call [APIs](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-pms-add_product-0000001115868326) to add products. |  |

Products can be classified into subscriptions and auto-renewable subscriptions.

| Product | Description |
| --- | --- |
| Non-subscriptions | A product that is purchased once. Such products can be further divided into consumables and non-consumables. Consumables: Products that are intended to be consumed and purchased repeatedly, such as in-game currencies and items.Non-consumables: Products that will not expire or decrease once purchased, such as ad filtering and update to a professional edition. |
| Auto-renewable subscriptions | A product that can be automatically renewed, for example, monthly membership. |

You can configure virtual products when you select non-subscriptions (consumables or non-consumables), and the app distribution countries and regions include the Chinese mainland. The managed virtual product inventory service provided by AppGallery Connect is available to products delivered to the Chinese mainland. Currently, auto-renewable subscriptions do not support virtual products. For details, please refer to [Configuring a Virtual Product](#section22140508113).

#### Before You Start

- (Recommended) Use Google Chrome 62.0.3202.62 or later to access the service.
- Set the release countries or regions for your app.
- Prepare product IDs for your in-app products. A product ID must:
  - Contain only letters, digits, underscores (_), and periods (.) and start with a letter or digit.
  - Contain up to 148 characters.
  - Be unique within an app. Once saved, the product ID cannot be changed. This ID cannot be used to create another product even if it is deleted.

#### Adding a Single Product

#### Non-subscription

1. Sign in to AppGallery Connect and choose Apps/Atomic services.
2. Click an app for which you need to add a product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111403.96699720031125235135194995468796:50001231000000:2800:7EC5EF86716DC758BE46E4E2F44F50B6BCE31A5BCC479E84DFFA9E72B8AB09E8.png)
3. Go to Operate > Products > Product Management.
4. On the Products tab page, click Add products.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.97282546161722945284429110057212:50001231000000:2800:A88DFC037E44F97A593A09259D56A8E29FFCF154A25B0F79B5B050B8D5A668C0.png)
  If you have not set the countries or regions to which your app will be distributed, a message will be displayed, prompting you to select distribution countries or regions for your app.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.68003634124870548788870466337713:50001231000000:2800:2A5D647582426BCEC9C7F181EFA2A1E9920A4480059721E11AD2AC68CFB13810.png)
5. Configure product information and click Save.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.25643662795628578926976105000211:50001231000000:2800:60C96EA168F0FF76BBC70F76904645223718AED79D6B56B6BBDEC75E4D2BCB29.png)
  The following table provides the related parameters.
  | Parameter | Description |
  | --- | --- |
  | Type | For non-subscriptions, you can only select **Consumables** or **Non-consumables**. For details, please refer to [Non-subscriptions](#EN-US_TOPIC_0000001099854866__en-us_topic_0000001239502323_en-us_topic_0000001064472502_p133713287137). CAUTION: After the product is created, its type cannot be changed. |
  | Product ID | The product ID must start with a letter or digit and can contain up to 148 characters, including letters, digits, underscores (_), and periods (.). CAUTION: The product ID must be unique within an app. Once saved, the product ID cannot be changed. This ID cannot be used again even if the product is deleted. |
  | Language | Click **Manage languages** and select the languages supported. CAUTION: Select a language from the drop-down list box of **Language**, and set **Product name** and **Product Description** for this language. You need to set them for each supported language. |
  | Product name | Enter up to 55 characters. The product name cannot be left empty or contain vertical bars (\|). |
  | Product Description | Enter up to 100 characters. The product description cannot be left empty or contain vertical bars (\|). |
  | Product sales scope | Click **Set country or region** and set the countries/regions where the product is available for sale. Select at least one country/region. NOTE: If **New country or region** is selected, HUAWEI AppGallery will automatically make your product available for sale in newly added countries/regions at the global product price you set. |
  | Product price | Click **View and edit**, and set an appropriate price for the product. NOTE: This parameter indicates the in-app product price (tax included) displayed to users for payment. Huawei will convert the revenue generated from users' payments with tax deducted based on the local exchange rate and share it with developers based on the settlement sheet. |

1. Click View and edit to set tax-inclusive prices.
  Set **Base price**, select a country/region and currency, enter a base price, select a sorting rule and the countries and regions for which you want to convert prices based on exchange rates, and click **Convert prices** to update their local tax-inclusive prices.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.94948084458120388535523707281035:50001231000000:2800:B3BE8FE1054442643BF3471FE40DBE97A55605069C7170D44A9A0C0EEA7AB4C1.png)
  - After you click Convert prices, the system automatically calculates the tax-inclusive prices for the product in the selected countries and regions based on the exchange rates and tax rates.
  - You can also manually change the tax-inclusive price for a specified country or region on the list as required.
  - If no exchange rate is found when you convert the price for a country or region, you need to manually enter the tax-inclusive price.
  - Huawei will update the exchange rates every day but will not update the product prices you have saved. You need to manually update the prices as required.
  - The tax rate varies depending on the country and region. If a country or region does not have a tax rate, the tax rate is zero and a hyphen (-) is displayed for it. So the tax-inclusive price equals the tax-exclusive price.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.09554232965965281920524435306011:50001231000000:2800:5C080B1CF5AFF33CA6C29CF6836CBC2B99192425B2FD40E6634B3967D6D66E22.png)
  The following table provides the related parameters.
  | Parameter | Description |
  | --- | --- |
  | Base price | Base price of a product. The base price can be tax inclusive (default) or tax exclusive. **Tax inclusive**: The base price includes the tax amount.**Tax exclusive**: The base price does not include the tax amount. NOTE: The system [calculates the tax-inclusive price](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-rule-description-0000001146614687#EN-US_TOPIC_0000001146614687) based on the exchange rate. The system automatically converts the base price to the local price in each country or region, and adjusts the converted price according to the following rules: General currency requirements: The value can be a number with two decimal places. For example, if you enter **1.34**, the base price is set to **1.34**.Countries or regions listed in the table below have special currency requirements.- For countries or regions that support only integers, the entered value is rounded to two decimal places. For example, if you enter **5.02**, the base price is set to **6.00**. – If they require a multiple of 0.20 for the price, the entered value will be rounded up to the nearest multiple of 0.20, with two decimal places. For example, if you enter **1.23**, the base price is set to **1.40**. |
  | Sort by | Sorting rule of countries and regions. Alphabetic orderCountry/Region |
  | Pinned country/region | (Optional) You can pin some countries or regions on the top so you can view and edit their local prices at ease. **Pin selected countries/regions**: When you set **Sort by** to **Alphabetic order**, you can select one or more countries or regions to be pinned.**Pin selected region**: When you set **Sort by** to **Country/Region**, you can select a geographical region to be pinned. |
  Countries and regions with special currency requirements are listed in the following table.
  | Area | No. | Country or Region | Currency | Remarks |
  | --- | --- | --- | --- | --- |
  | Europe | 1 | Hungary | HUF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 2 | Iceland | ISK | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Asia Pacific | 3 | Vietnam | VND | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 4 | Indonesia | IDR | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 5 | Japan | JPY | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 6 | French Polynesia | XPF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Middle East, North Africa, and South Africa | 7 | Cameroon | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 8 | Senegal | XOF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 9 | Republic of the Congo | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 10 | Guinea | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 11 | Gabon | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 12 | Mauritania | MRO | Only multiples of 0.20 (with two decimal places) are supported, for example, **1.00**, **1.20**, **1.40**, **1.60**, **1.80**, and **2.00**. |  |
  | 13 | Niger | XOF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 14 | Chad | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 15 | Equatorial Guinea | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 16 | Kenya | KES | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Latin America | 17 | Paraguay | PYG | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 18 | Colombia | COP | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 19 | Chile | CLP | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |

1. Click Save. In the displayed dialog box, click OK.
2. To activate a product, go back to the product list and click Activate in the Operation column of the product.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.15783110934248564295159120209485:50001231000000:2800:47705569297E9A9E043A2D2EFA3367B170CA88BE412F1E38E592252F5187F78F.png)

- A maximum of 50,000 products can be created for an app.
- In addition to creating products in AppGallery Connect, you can also call the required APIs to create products [one by one](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-addproduct-0000001115868346) or [in batches](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-batchaddproduct-0000001162468145).

#### Auto-Renewable Subscription

1. Sign in to AppGallery Connect and choose Apps/Atomic services.
2. Click an app for which you need to add a product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.31108768544285577993834477866435:50001231000000:2800:75CB9BC8E52B9DEC0BB192883F0F2549CD4BF18DB4738D53495D8A7AE4A0711C.png)

1. Go to Operate > Products > Product Management.
2. On the Products tab page, click Add products.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.29425067723621554914128515091728:50001231000000:2800:65F91575359D8CDC2652B4963D5752A0B38D2EFD9ECFD4A3E95546B5F182B2E0.png)
  If you have not set the countries or regions to which your app will be distributed, a message will be displayed, prompting you to select distribution countries or regions for your app.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.40683717268175422963376807842884:50001231000000:2800:B984093F27DA9B97C2071CD472F12C9310797C4D9F1043F51D405AD16C74B7F0.png)

1. Configure product information and click Save.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.75397828324157261724570610064226:50001231000000:2800:34AB89479EF52EBCD76F39596A495B48A4D79741955929C4566CDD6B65F1C0AD.png)
  The following table provides the related parameters.
  | Parameter | Description |
  | --- | --- |
  | Type | Select **Auto-renewable subscriptions**. CAUTION: After the product is created, its type cannot be changed. |
  | Product ID | The product ID must start with a letter or digit and can contain up to 148 characters, including letters, digits, underscores (_), and periods (.). CAUTION: The product ID must be unique within an app. Once saved, the product ID cannot be changed. This ID cannot be used again even if the product is deleted. |
  | Language | Click **Manage languages** and select the languages supported. CAUTION: Select a language from the drop-down list box of **Language**, and set **Product name** and **Product Description** for this language. You need to set them for each supported language. |
  | Product name | Enter up to 55 characters. The product name cannot be left empty or contain vertical bars (\|). |
  | Product Description | Enter up to 100 characters. The product description cannot be left empty or contain vertical bars (\|). |
  | Subscription period | This parameter is displayed only when **Type** is set to **Auto-renewable subscriptions**. The system automatically charges for the subscription based on this period. Renewal stops under any of the following scenarios: the user cancels the subscription, the user takes no action to agree to a price increase, or the system fails to collect subscription fees from a user account for multiple times. Currently, the following renewal periods are supported: 1 week, 1 month, 2 months, 3 months, 6 months, 1 year, 30 days (last subscription date + 30 days), and 31 days (last subscription date + 31 days). |
  | Subscription group | This parameter is displayed only when **Type** is set to **Auto-renewable subscriptions**. It indicates the group to which an auto-renewable subscription belongs and must be created in advance. For details about how to create a subscription group, please refer to [Adding a Subscription Group](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-manage-subscription-group-0000001100174674). |
  | Product sales scope | Click **Set country or region** and set the countries/regions where the product is available for sale. Select at least one country/region. NOTE: If **New country or region** is selected, HUAWEI AppGallery will automatically make your product available for sale in newly added countries/regions at the global product price you set. |
  | Product price | Click **View and edit**, and set an appropriate price for the product. NOTE: This parameter indicates the in-app product price (tax included) displayed to users for payment. Huawei will convert the revenue generated from users' payments with tax deducted based on the local exchange rate and share it with developers based on the settlement sheet. |

1. Click View and edit to set tax-inclusive prices.
  Set **Base price**, select a country/region and currency, enter a base price, select a sorting rule and the countries and regions for which you want to convert prices based on exchange rates, and click **Convert prices** to update their local tax-inclusive prices.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.07289039343164756581575780593165:50001231000000:2800:16FBC682746CE3820C49A030393834390CC72E440D8C09E354AE03FCEA3E88CF.png)
  - After you click Convert prices, the system automatically calculates the tax-inclusive prices for the product in the selected countries and regions based on the exchange rates and tax rates.
  - You can also manually change the tax-inclusive price for a specified country or region on the list as required.
  - If no exchange rate is found when you convert the price for a country or region, you need to manually enter the tax-inclusive price.
  - Huawei will update the exchange rates every day but will not update the product prices you have saved. You need to manually update the prices as required.
  - The tax rate varies depending on the country and region. If a country or region does not have a tax rate, the tax rate is zero and a hyphen (-) is displayed for it. So the tax-inclusive price equals the tax-exclusive price.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.51724162510358076224348614025829:50001231000000:2800:F6757545FF9C76C6D85C479896C3E777087A930DEAF204F26D460D192DF8BCDC.png)
  The following table provides the related parameters.
  | Parameter | Description |
  | --- | --- |
  | Base price | Base price of a product. The base price can be tax inclusive or tax exclusive. **Tax inclusive**: The base price includes the tax amount.**Tax exclusive**: The base price does not include the tax amount. NOTE: The system [calculates the tax-inclusive price](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-rule-description-0000001146614687#EN-US_TOPIC_0000001146614687) based on the exchange rate. The system automatically converts the base price to the local price in each country or region, and adjusts the converted price according to the following rules: General currency requirements: The value can be a number with two decimal places. For example, if you enter **1.34**, the base price is set to **1.34**.Countries or regions listed in the table below have special currency requirements.- For countries or regions that support only integers, the entered value is rounded to two decimal places. For example, if you enter **5.02**, the base price is set to **6.00**. – If they require a multiple of 0.20 for the price, the entered value will be rounded up to the nearest multiple of 0.20, with two decimal places. For example, if you enter **1.23**, the base price is set to **1.40**. |
  | Sort by | Sorting rule of countries and regions. Alphabetic orderCountry/Region |
  | Pinned country/region | (Optional) You can pin some countries or regions on the top so you can view and edit their local prices at ease. **Pin selected countries/regions**: When you set **Sort by** to **Alphabetic order**, you can select one or more countries or regions to be pinned.**Pin selected region**: When you set **Sort by** to **Country/Region**, you can select a geographical region to be pinned. |
  Countries and regions with special currency requirements are listed in the following table.
  | Area | No. | Country or Region | Currency | Remarks |
  | --- | --- | --- | --- | --- |
  | Europe | 1 | Hungary | HUF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 2 | Iceland | ISK | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Asia Pacific | 3 | Vietnam | VND | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 4 | Indonesia | IDR | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 5 | Japan | JPY | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 6 | French Polynesia | XPF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Middle East, North Africa, and South Africa | 7 | Cameroon | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 8 | Senegal | XOF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 9 | Republic of the Congo | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 10 | Guinea | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 11 | Gabon | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 12 | Mauritania | MRO | Only multiples of 0.20 (with two decimal places) are supported, for example, **1.00**, **1.20**, **1.40**, **1.60**, **1.80**, and **2.00**. |  |
  | 13 | Niger | XOF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 14 | Chad | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 15 | Equatorial Guinea | XAF | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 16 | Kenya | KES | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | Latin America | 17 | Paraguay | PYG | The base price must be an integer rounded to two decimal places, for example, **5.00**. |
  | 18 | Colombia | COP | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |
  | 19 | Chile | CLP | The base price must be an integer rounded to two decimal places, for example, **5.00**. |  |

1. Click Save. In the displayed dialog box, click OK.
2. To activate a product, go back to the product list and click Activate in the Operation column of the product.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.38562750308444471013806011078956:50001231000000:2800:22E8413506321730F0A0DC4EBA0F78EBFF7C12938644CA4489F78C3264F95E9C.png)

- A maximum of 50,000 products can be created for an app.
- In addition to creating products in AppGallery Connect, you can also call the required APIs to create products [one by one](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-addproduct-0000001115868346) or [in batches](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-batchaddproduct-0000001162468145). Click here for more details.

#### Importing Products in Batches

1. Sign in to AppGallery Connect and choose Apps/Atomic services.
2. Click an app for which you need to import products.
3. Go to Operate > Products > Product Management.
4. On the Products tab page, click ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.36482980122019273333131081121913:50001231000000:2800:C1B84BFA5C10A5E242F9AB73895E053131689DA1352B7C4657DB6D7D1C99F28A.png), and complete product information in the template.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.38038759106913085551588466987184:50001231000000:2800:3E8DEC3E461447941725829DBE67AC5261A62893FE68E5AC86485888A20A56D6.png)
  For details about the country/region, language, and currency that you can enter in the template, please refer to [Supported Countries/Regions, Languages, and Currencies](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-supported-countries-overview-0000001146718725).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111404.38622940414769733816732183467106:50001231000000:2800:85371E7EED91FDA60D04196D887BCE6475E62A7895C2FD77FC0F3A23E369DAEB.png)

1. Hover over Batch operation and choose Add products. In the displayed dialog box, click ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.28245305795151732258785285260265:50001231000000:2800:D93050462EF50BAC39C3BB4BF3F2DB300F0F8F37E96A552FA73084D196DCF33E.png) to upload the product template that you have configured.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.47378868083030469030543801711382:50001231000000:2800:50525AA60D542618828EF68B665C16836D8EC82A1E97D073FD6F3E7DAAC89F25.png)

1. In the displayed dialog box, click OK.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.90518908585556468965928342914388:50001231000000:2800:7F8D3788E6A66AAF2E4DD027EF704F49ED8CD9CFC33E3E97971BE71141409A2A.png)

A maximum of 50,000 products can be created for an app.

#### Configuring a Virtual Product

The managed virtual product inventory service is available to in-app products delivered to the Chinese mainland. You can configure virtual products in AppGallery Connect and allow your users to use redemption codes to redeem for these products. When a user taps to purchase a product on AppGallery or GameCenter, AppGallery or GameCenter initiates a payment request. After the payment is complete, the user can get a redemption code from AppGallery or GameCenter and go to the corresponding app or web page for redemption.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.64919345795841110440995786466340:50001231000000:2800:539D2DD05A8F776FF74A8EFBFBF5B5EBED65C5D71FAC39778F09BB4FE28D2DF1.png)

Currently, virtual products can be configured only for non-subscriptions (consumables and non-consumables). Each virtual product can have multiple digital redemption codes. You can click **Configure virtual product inventory** to configure a virtual product, set the validity period for a redemption code, and upload a redemption code.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.06892113360280271734860350082531:50001231000000:2800:B36AB7C7AA9A360C24B3BF51EFCE2001980538F9A8EA5590F51140707764BF1E.png)

- If the distribution countries or regions of your app do not include the Chinese mainland, the Configure virtual product inventory link is not displayed.
- If you have set a deep link or notification URL for product marketing, the Configure virtual product inventory link is not available.

1. Sign in to AppGallery Connect and choose Apps/Atomic services.
2. Click an app for which you need to configure a virtual product.

1. Go to Operate > Products > Product Management.
2. On the product list, click Edit in the Operation column of the non-subscription for which you want to configure a virtual product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.20663078707210664428283593439683:50001231000000:2800:86E6F72DBFF463CC2EC2C9173FC57CD86EF5DF471BA631131599578C0F9D938C.png)
3. On the Edit Product page, complete product information and click Add.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.96896701241692355983820368957954:50001231000000:2800:6CCC52BE4483406D7DA604B7558ABB65CF080A830FDA0988136654A004F9D2E4.png)

1. Click Add next to Total inventory.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.98355063177556462687212011916217:50001231000000:2800:EAB1DB2B5EDAA0D2B86A87041559266F6412BA634C67F50A8133AE0AF15971CA.png)

1. On the Configure virtual product inventory page, set Redemption code validity period and click Download the template. Enter redemption codes to be imported in the downloaded template, click Browse, and select the configured template. In the displayed dialog box, click OK. Then click Save in the upper right corner and click OK as prompted.
  - Redemption code validity period: The time here is displayed in the local system time. When displayed on users' phones, the time will be automatically converted to the time on users' phones. The validity period must be longer than 48 hours.
  - Requirements for filling the template:
  - The file must be a TXT file encoded using ANSI.
  - Each line in the file contains only one record. Do not add comments.
  - A redemption code can contain only letters, digits, underscores (_), and separators.
  - A redemption code must be unique in the template. The system will filter out duplicate codes automatically.
  - The file size cannot exceed 100 MB.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.09775542311719839521531587322744:50001231000000:2800:980579817F27D14937E1A5B655D8A80550F990431D41C71D54D5D2B662FD99D9.png)

1. On the page that is displayed, set Instructions for redemption code use, and click Save in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.91439612382577399429583277987320:50001231000000:2800:96C6C74B2A20B6C39E0CBB0BAB5D0040D8913E74BEAB987DD73702BFACB35858.png)

1. Check the inventory details about the added virtual product. The status of the product is To be sold. Click Release next to the product in the Operation column.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.15534991702454488984202542298149:50001231000000:2800:EE15C3DE1366DA03B310ED2696B74FDD4F7365A3FBFC23034940CFF9EC2DB555.png)

1. Confirm the number of redemption codes and validity period. The validity period is editable. Then click Release. In the displayed dialog box, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.38033091751671148831878963247004:50001231000000:2800:419D0AA71103B2F4548B9A5E953E775D3F0F35BD31467006C9509B6E02362282.png)

1. After the product is released, the Product marketing tab page is displayed. You can manage product marketing.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111405.15544187338002829904692082094687:50001231000000:2800:71470DE3461C30BC26D8A6492A104C54F879801CFF06FE97D082238A84B0B3AC.png)
  To configure product marketing, ensure that the involved product has been activated. Otherwise, it cannot be purchased.
