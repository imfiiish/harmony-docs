---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-guide-0000001225444840
fileName: configuration-guide-0000001225444840
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Instant Access Guide > App Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating an app ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162809.61270500557892699635977383254524:50001231000000:2800:989DE8B2E02EC7EB5AD2C1E844985BD7FED7DD4C197476F694BDFA3B7230D97D.png?needInitFileName=true?needInitFileName=true)

#### **2. Configuration Procedure**

| No. | Step | Description |
| --- | --- | --- |
| 1 | Create an ability. | Create an ability that redirects users to a specific app. |
| 2 | Configure ability information. | Enter basic ability information, select countries or regions where the ability is to be released, and enter ability presentation information. |
| 3 | Add an intent. | Currently, only user intents can be configured for app abilities. User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather.Resident intents: If an app link is defined as the fulfillment of a resident intent, the intent is saved as an icon in the app ability list of HUAWEI Assistant TODAY. When a user taps the icon, the specified page of the app is displayed. |
| 4 | Add a fulfillment. | Configure the link, which can be a deep link or an HTML5 page link. |
| 5 | (Optional) Configure content data synchronization. | After you configure content data synchronization, HUAWEI Ability Gallery starts a timer to periodically obtain and save data from your server. |

#### **3. Configuration Example**

1. Create an ability.
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console > HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162809.09889449546397733620555111761527:50001231000000:2800:A731B03A89CD65339E47B4ABC15EDC10E68F66C9C6850A61E55BFCF1005AA703.png?needInitFileName=true?needInitFileName=true)
  （2）View sites and their supported countries/regions.
  Select sites in service-distributed countries/regions.
  HUAWEI Ability Gallery has three sites worldwide, which are responsible for service data storage and service implementation. Depending on the country/region selected for service distribution, your service will be provided by the infrastructure of the site corresponding to the country/region, and the relevant service data will be stored and processed on the server deployed there.
  The following table lists the three sites and their supported countries.
  - Europe
  - Russia
  - Asia, Africa, and Latin America
  | Site | Country/Region |
  | --- | --- |
  | Europe | Austria, Albania, Andorra, Aland Islands, Australia, Belgium, Bulgaria, Bosnia and Herzegovina, Canada, Curacao, Croatia, Cyprus, Czech Republic, Denmark, Dutch Caribbean, Estonia, Finland, France, Faroe Islands, Germany, Greece, Gibraltar, Greenland, Guernsey, Hungary, Italy, Iceland, Israel, Jersey, Latvia, Lithuania, Luxembourg, Liechtenstein, Malta, Montenegro, Moldova, Monaco, Marne Island, Netherlands, Norway, New Zealand, Poland, Portugal, Republic of Ireland, Romania, North Macedonia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Serbia, San Marino, Sint Maarten, St. Martin, St. Pierre and Miquelon (France), Saint Vincent and the Grenadines, Turkey, Ukraine, United States, United Kingdom, Vatican |
  | Russia | Russia |
  | Asia-Africa-Latin America | Afghanistan, Algeria, American Samoa, Angola, Anguilla, Antigua And Barbuda, Argentina, Armenia, Aruba, Azerbaijan, Bahrain, Barbados, Belarus, Belize, Bengal, Benin, Bermuda, Bhutan, Bolivia, Botswana, Brazil, Brunei Darussalam, Burkina Faso, Burundi, Cambodia, Cameroon, Cayman Islands, Central African Republic, Chad, Chile, Christmas Island, Cocos (Keeling) Islands, Colombia, Comoros, Cook Islands, Costa Rica, Côte d'Ivoire, Djibouti, Dominica, Dominic, Ecuador, Egypt, El Salvador, Equatorial Guinea, Ethiopia, Fiji, French Guiana, French Polynesia, Gabon, Gambia, Georgia, Ghana, Grenada, Guadeloupe, Guam, Guatemala, Guinea, Guinea-Bissau, Guyana, Haiti, Honduras, Hong Kong (China), India, Indonesia, Iraq, Jamaica, Japan, Jordan, Kazakhstan, Kenya, Kiribati, Korea, Kuwait, Kyrgyzstan, Laos, Lebanon, Lesotho, Liberia, Libya, Macao (China), Madagascar, Malawi, Malaysia, Maldives, Mali, Marshall islands, Martinique, Mauritania, Mauritius, Mayotte, Mexico, Micronesia (Federated States of), Mongolia, Montserrat, Morocco, Mozambique, Myanmar, Namibia, Nauru, Nepal, New Caledonia, Nicaragua, Niger, Nigeria, Niue, Norfolk Island, Northern Mariana Islands, Oman, Pakistan, Palau, Panama, Papua New Guinea, Paraguay, Peru, Philippines, Puerto Rico, Qatar, Reunion Island, Rwanda, Saint Barthélemy, Saint Helena, Saint Kitts and Nevis, Saint Lucia, Samoa, Sao Tome and Principe, Saudi Arabia, Senegal, Seychelles, Sierra Leone, Singapore, Solomon Islands, Somalia, South Africa, South Sudan, Sri Lanka, Suriname, Swaziland, Taiwan (China), Tajikistan, Tanzania, United Republic of, Thailand, The Bahamas, The Democratic Republic of the Congo, The Republic of Cabo Verde, The Republic of Congo, The State of Eritrea, the State of Palestine, The United Arab Emirates, Timor-Leste, Togo, Tokelau, Tonga, Trinidad and Tobago, Turkmenistan, Turks and Caicos Islands, Tuvalu, Uganda, Uruguay, Uzbekistan, Vanuatu, Venezuela (Bolivarian Republic of), Vietnam, Virgin Islands, British, Virgin Islands, U.S., Wallis and Futuna, Yemen, Zambia, Zimbabwe, Tunisia |
  Select a regional operations center for service review.
  Five regional operations centers are deployed worldwide to ensure that HUAWEI Ability Gallery provides services in operational compliance and in a localized manner. Your ability will be reviewed by the regional operations center corresponding to the selected country or region. This ensures that your ability meets the release specifications of all involved regions.
  The following table lists the five regional operations centers and their covered countries/regions.
  - Middle East and Africa operations center
  - Asia Pacific operations center
  - Latin America operations center
  - Europe operations center
  - Russia operations center
  | Operations Center | Country/Region |
  | --- | --- |
  | Middle East and Africa | Afghanistan, Algeria, Angola, Bahrain, Benin, Botswana, Burkina Faso, Burundi, Cameroon, Central African Republic, Chad, Comoros, Côte d'Ivoire, Djibouti, Egypt, Equatorial Guinea, Ethiopia, Gabon, Gambia, Ghana, Guinea, Guinea-Bissau, Iraq, Jordan, Kenya, Kuwait, Lebanon, Lesotho, Liberia, Libya, Madagascar, Malawi, Mali, Mauritania, Mauritius, Mayotte, Morocco, Mozambique, Namibia, Niger, Nigeria, Oman, Pakistan, Qatar, Reunion Island, Rwanda, Saint Helena, Sao Tome and Principe, Saudi Arabia, Senegal, Seychelles, Sierra Leone, Somalia, South Africa, South Sudan, Swaziland, Tanzania, United Republic of, The Democratic Republic of the Congo, The Republic of Cabo Verde, The Republic of Congo, The State of Eritrea, the State of Palestine, The United Arab Emirates, Togo, Uganda, Yemen, Zambia, Zimbabwe, Tunisia |
  | Asia Pacific | American Samoa, Bengal, Bhutan, Brunei Darussalam, Cambodia, Christmas Island, Cocos (Keeling) Islands, Cook Islands, Fiji, French Polynesia, Guam, Hong Kong (China), India, Indonesia, Kiribati, Laos, Macao (China), Malaysia, Maldives, Marshall islands, Micronesia (Federated States of), Myanmar, Nauru, Nepal, New Caledonia, Niue, Norfolk Island, Northern Mariana Islands, Palau, Papua New Guinea, Philippines, Samoa, Singapore, Solomon Islands, Sri Lanka, Taiwan (China), Thailand, Timor-Leste, Tokelau, Tonga, Tuvalu, Vanuatu, Vietnam, Wallis and Futuna, Japan, Korea |
  | Latin America | Anguilla, Antigua And Barbuda, Argentina, Aruba, Barbados, Belize, Bermuda, Bolivia, Brazil, Cayman Islands, Chile, Colombia, Costa Rica, Dominica, Dominic, Ecuador, El Salvador, French Guiana, Grenada, Guadeloupe, Guatemala, Guyana, Haiti, Honduras, Jamaica, Martinique, Mexico, Montserrat, Nicaragua, Panama, Paraguay, Peru, Puerto Rico, Saint Barthélemy, Saint Kitts and Nevis, Saint Lucia, Suriname, The Bahamas, Trinidad and Tobago, Turks and Caicos Islands, Uruguay, Venezuela (Bolivarian Republic of), Virgin Islands, British, Virgin Islands, U.S. |
  | Europe | Austria, Albania, Andorra, Aland Islands, Australia, Belgium, Bulgaria, Bosnia and Herzegovina, Canada, Croatia, Cyprus, Czech Republic, Denmark, Dutch Caribbean, Estonia, Finland, France, Faroe Islands, Germany, Greece, Gibraltar, Greenland, Guernsey, Hungary, Italy, Iceland, Israel, Jersey, Latvia, Lithuania, Luxembourg, Liechtenstein, Malta, Montenegro, Moldova, Monaco, Marne Island, Netherlands, New Zealand, Norway, Poland, Portugal, Republic of Ireland, Romania, North Macedonia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Serbia, San Marino, Sint Maarten, St. Martin, St. Pierre and Miquelon (France), Saint Vincent and the Grenadines, Turkey, Ukraine, United States, United Kingdom, Vatican, Curacao |
  | Russia | Armenia, Azerbaijan, Belarus, Georgia, Kazakhstan, Kyrgyzstan, Mongolia, Russian Federation, Tajikistan, Turkmenistan, Uzbekistan |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162809.92391854636490706782303865024141:50001231000000:2800:312EBDDD89F3D04D7254E545DD538C5119D9FD66D5ED683B0C087CAF2AA91A79.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162809.69542523785394961099163174257221:50001231000000:2800:B4866B36F42C3A948F0CD6B22D06BC71CADB9EDCE955065BD29416B2FBEBE9B5.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.75402255503025153158334546660379:50001231000000:2800:D99C5AAA02ACAA08C6CA1666A7F275B8A6E8A7FDE9548C86C86E31A0513BFEC1.png?needInitFileName=true?needInitFileName=true)
  (4) Click**Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.33545480671088263198029451513473:50001231000000:2800:86B228000D1F51846D2C7F121F19259106B7428CECA6EB78C90370F2617255B5.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click **Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.11094870854044549398977437444490:50001231000000:2800:C4B6F260E276FC87664FE555E9A20FEA0CBE4811B4BF77E1F6E6E39A5A7A6BAB.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.01683345628465157303597292297651:50001231000000:2800:E764BC445EA0A1C35D08D23D991BB2426B8E64F8E54F9263EA31E9E9792B099D.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information > Review results > Security and privacy** to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.97789013789205704795308469323568:50001231000000:2800:855F52D6D099C11E53E27387D94007CC9E186DA6C030B323B976C0C6B55A16AB.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.63020208566312719062764872259069:50001231000000:2800:C5C55A4B8863125376C6168B6F9198DAE579307AE9249446F9EBCF130291A96F.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.64392483564125066732901413635506:50001231000000:2800:42B8F9FF01257F6F05655DFB7BBA69CA2D7E10F14F8CF544D499051B3975B480.png?needInitFileName=true?needInitFileName=true)
  Ability categories
  | Level-1 Category | Level-2 Category |
  | --- | --- |
  | Media & entertainment | TV, Videos, Short videos, Music, Karaoke, Live streaming, Radio, and Games |
  | Tools | Weather, Constellation, Calendar, Exchange rate, Emails, Memo, Fortune-telling, Notes, Encyclopedia, Other tools, Input, Browser, Wi-Fi, Mobile phone service, Safety performance, Oneiromancy, Calculation, Search, Alarm clock, Questions and answers, Taking photos, Beautify the image, Photos, Video editing, Office software, Recruitment, Search (Overseas), Scan (Overseas), Ring, Lock screen, Application recommendation, Knowledge Graph, and Scan |
  | News and references | News, Sports, Books, Audio books, Anime, Magazine, and Humor |
  | Communication | Community, Social, Smart chat, Marriage, and Communication |
  | Lifestyle convenience | Housing, Local lifestyle, Housekeeping, Ticketing, Accumulation fund, Social security, Government affairs, Home renovation, Recharge, and Telecommunications and mail |
  | Price comparison | Online store, Discount, Packages, Group buying, Overseas purchase, Shopping guide, and Parity |
  | Travel | Railway tickets, Plane tickets, Bus tickets, Map-based navigation, Bus and metro, Moving vehicles rentals, Car rentals, Cab hailing, Bike sharing, Travel ticket, Ship ticket, Hotels, Ticket, Tourism strategy, and Travel Assistant |
  | Food | Menu, Take-out food, Fresh, and Catering services |
  | Education | Knowledge learning, Language learning, Dictionary, Article library, Question library, Translation, and Prepare for examination |
  | Automobile | Car maintenance, Automotive Information, Query Violation, Parking payment, Car trading, and Driving test |
  | Sports and health | Sports, Register, Medical, Health preservation, and Health |
  | Financial services | Stocks, Funds, Banks, Loan, Money management, and Keep accounts (P2P lending and lottery services are not integrated.) |
  | Kids | Children's education, Infants & Mothers, Children's stories, Children's games, and Children's song |
  | Smart home | Smart Home |
2. Configure ability information.
  (1) Enter basic ability information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162810.52124602757307571242463601325937:50001231000000:2800:BA722D58F90ABE6B36923946056DD182BAAD02E5C6DC1A551077F0144DF3AA15.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.09222354167819407035525839327516:50001231000000:2800:0C07B0217F19E9F809BAFDBA0DD40841C68B325D2EC549BCDD6D8FDFC7BE769D.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.38367097384285488877193108960365:50001231000000:2800:7DEEC396D1E89295D7867365AD1D2791342527CA8FA645C75739DE1506F5966B.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Import | Ability display information can be imported in batches. You can download the batch import template and enter the ability display information in multiple languages in the template. Depending on the language set for the website, Chinese or English Excel template will be downloaded. The content supports 79 languages. The English version needs to be submitted for translation. |
  | Language | The language you specified when creating an ability is automatically filled in here. |
  | Ability name | The name you specified when creating an ability is automatically filled in here. The name is displayed to users. |
  | Other names | Other names of the ability, which are used to trigger the ability by voice command. Other names for the ability which users can say in order to trigger it by voice command. For example, you can add HUAWEI Movies as an alternative name for HUAWEI Video Movies. Up to 10 different names can be added for an ability in each language. |
  | Short description | One-sentence description of the ability to help users understand what it does. |
  | Full description | Detailed description of an ability, including the detailed function description and usage instructions (including the ability entry and triggering mode). |
  | Developer name | The developer name will be displayed in the card promotion area. If you are an enterprise user, you are required to use the official name of your company. |
  | Small icon Large icon | Ability icons to be displayed in the ability list. The small icon is mandatory. The large icon is mandatory in the link fulfillment scenario. Icon requirements: square corners and opaque background. The dimension of the small icon is 72 x 72 px, and that of the large icon is 160 x 160 px. PNG, JPG, and JPEG formats are supported. |
  | Preview images | No need for App Ability to upload. Images will be displayed on the ability details page in HUAWEI Assistant TODAY. |
3. Add an intent.
  Currently, only user intents and resident intents can be configured for app abilities.
  1. User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather. If your user's intent matches the intent you configure here, HUAWEI Ability Gallery will provide the user with the required ability.
  (1) Click **Add user intent**. The configuration page is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.88141295118596831370700029590494:50001231000000:2800:DC1490703FFE478A2224F5D5619AB5758825D7A1D124D8BD3F6FE5E3B5B3B43F.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.35307714902608386934459703198609:50001231000000:2800:16433E2EA20071779BCDB04F699A4677C57A6868FA852E824AE94ACB1970387E.png?needInitFileName=true?needInitFileName=true)
  Basic information
  | Parameter | Description |
  | --- | --- |
  | Intent ID | The intent ID is sent to the corresponding ability through an ability request, and the ability responds based on the intent ID. The ID can contain only letters, digits, underscores (_), and dots (.), and must be unique under an ability. |
  | Intent name | The intent name facilitates intent management and is used only for operations review and intent recognition. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Category | The intent category is related to the ability category selected during ability creation. |
  Trigger modes
  | Parameter | Description |
  | --- | --- |
  | Image recognition | Used in scenarios where image recognition is required. The ability is triggered when users express intents by taking photos or recognizing images on the screen. For example, a user takes a photo of a flower for the purpose of recognizing what type of flower it is. In this trigger mode, select **Have CV capacity** if you are able to provide the computer vision capability. |
  | 2D barcode | Used in scenarios where 2D barcode recognition is required. The ability is triggered when users express intents by scanning barcodes. |
  | Keyword | Used in scenarios where search is required. The ability is triggered when users express intents by searching for keywords. For example, a user searches for the keyword encyclopedia. Note: Use commas (,) to separate keywords. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.24085999655521176343667238313353:50001231000000:2800:E5A80D9FEC543B00F2A355E2EC05B05039F7401EFEF8218450E11A7216B8CAB0.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Keyword | Keywords can be configured in multiple languages. The languages that can be selected are the same as those supported for presentation information. When a user changes a language for ability presentation information, the keyword information in that language needs to be changed accordingly, and the system checks whether keywords are configured for at least one language. |
  | Touch | Click**Add device label** and select the corresponding device. Set **Name**, **Product model**, and **Product sub-model**. **Name**: A maximum of 32 characters are allowed. **Product model**: Product ID of the device that accesses the HiLink platform. This parameter is mandatory and contains 4 characters. **Product sub-model**: Product sub-ID of the device that accesses the HiLink platform. This parameter is optional and contains 2 characters. If this parameter is not set, the default value **00** is used. Note: 1. The product model and sub-model can contain only digits and letters. 2. A maximum of 50 device labels can be added. |
  Intent fulfillments
  | Parameter | Description |
  | --- | --- |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. Select**APK/RPK/HTML5 Link**. Based on the deep link of an app or quick app, or HTML5 link, an ability is presented as an icon of the corresponding app, quick app, or HTML5 page, or can be directly accessed through voice commands. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  2. Resident intents: If an app link is defined as the fulfillment of a resident intent, the intent is saved as an icon in the app ability list of HUAWEI Assistant TODAY. When a user taps the icon, the specified page of the app is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.80307982587336170502254406866915:50001231000000:2800:9E80C31ECB68E4E0203ACAF5917A6F2F384150F2DB61A125DFD1576253735A86.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. Select **APK/RPK/HTML5 Link**. Based on the deep link of an app or quick app, or HTML5 link, an ability is presented as an icon of the corresponding app, quick app, or HTML5 page, or can be directly accessed through voice commands. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click **Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.03630033118755460915658469857591:50001231000000:2800:AC89F6656FD69D32AD16E1B2FD3B1B8D6D96DDB375DF41589D5AD092BE5B7747.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162811.32433836439970028807947091172543:50001231000000:2800:36F72405F96AA8FDBDC229434B02D02C3EE1E4BF56F166CF66D64EC887366ED6.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The value can contain only characters and digits. |
  | Type | Select **APK/RPK/H5 Link**. |
  | Supported devices | Select the devices that the ability can be distributed to. |
  (3) Configure the setting mode.
  The options are **APK LINK**, **RPK LINK**, and **H5 LINK**.
  Select at least one setting mode. If all setting modes are supported, you can configure them all.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162812.77036917159190188676698335114957:50001231000000:2800:955F6B1D40BCD928F40B94D1819BFD45980E85AA7DAACF8AB1FEF73131F80399.png?needInitFileName=true?needInitFileName=true)
  APK link parameters
  | Parameter | Description |
  | --- | --- |
  | APK LINK | Enable it if you want to redirect your users to an app when they tap an ability icon. In the voice scenario, the app is opened by voice command. |
  | App | Name of an app. You'll find all apps that you released on AppGallery from the drop-down list. Select the desired one. |
  | App keywords | Common keywords of an app, which are used for voice trigger scenarios. For example, if you configure Taobao as a keyword of the Mobile Taobao app, a user can say "Taobao" to open Mobile Taobao. App keywords must be configured based on the languages supported by the app. A maximum of 10 keywords can be configured for each language. |
  | App package | Enter an app package name. |
  | Activity | URL of the app home page. If the URL cannot be obtained, set this parameter to **NA**, which does not affect the service running. |
  | Min. app version supported | Enter an integer ranging from 1 to 999999999. If the configuration is incorrect, the redirection may fail. How to obtain: Check the **versionCode** field in the **AndroidManfest.xml** file. |
  | Min. Android version | Minimum Android version required by an ability. |
  | Redirection URL | Deep link for redirecting to the landing page. Correct formats: huawei:// com.huawei:// com.huawei://hag com.huawei://hag/App/ability com.huawei://hag/ability?type=App&test=1 Incorrect formats: huawei com.huawei com.huawei.xxx URL starting with http:// URL starting with https:// |
  | Enable in-ability search | Indicates whether to provide the search capability. If this parameter is set to **Yes**, you need to select a parameter from the following redirection parameters as the search parameter. For example, when a user says "search for a fairy tale book (desired content) in Taobao (app or ability name)", the app, with the search capability enabled, can respond to the spoken request. |
  | Redirection parameter settings | Dynamic parameters in a deep link, whose values are generated based on the user intent. Such parameters are not needed if an ability already makes the user intent clear through the redirection URL; otherwise, set necessary parameters such as the song or singer name for searching for a song. If this parameter is set to **Yes**, you need to select a parameter from the following redirection parameters as the search parameter. |
  | Parameter | Name of a redirection parameter in a deep link. (The parameter is **param1** mentioned in [App Ability Deep Link Development](https://developer.huawei.com/consumer/en/doc/distribution/service/development-guide-0000001270004737#EN-US_TOPIC_0000001270004737__p8060118).) |
  | Standard name | Leave this parameter empty. |
  | Type | Three options are available: **string** (character string), **int** (integer), and **float** (floating point). |
  | Length | Maximum length of a parameter. This parameter is available only when **Type** is set to **string**. |
  | Description | Description of a parameter. |
  | URL encoding | Indicates whether to perform URL encoding for the parameter value before a deep link receives it. |
  | Default value | If this parameter is not set, the default value will be used. |
  | Mandatory | Specifies whether this parameter is mandatory for using a deep link. |
  | JSON object parameters | If the values of parameters in a deep link are defined in JSON format, you need to describe the parameters in each JSON data structure. For example, if a parameter is in the format of **param1={"param2":"value2","param3":"value3"}**, it is a JSON object parameter, in which **param1** is the parent parameter, and **param2** and **param3** are child parameters. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162812.69493478895441374862127768346405:50001231000000:2800:D430C90D4E532D933EACE6CBE5572F4EB7F47EC1CE480BA8C5561990FBBE5E7B.png?needInitFileName=true?needInitFileName=true)
  RPK link parameters
  | Parameter | Description |
  | --- | --- |
  | RPK LINK | Enable it if you want to redirect your users to a quick app when they tap an ability icon. |
  | RPK name | Name of a quick app. You'll find all quick apps that you released on AppGallery from the drop-down list. Select the desired one. |
  | RPK keywords | Common keywords of an RPK, which are used for voice trigger scenarios. For example, if you configure Taobao as a keyword of the Mobile Taobao RPK, a user can say "Taobao" to open Mobile Taobao. RPK keywords must be configured based on the languages supported by the RPK. A maximum of 10 keywords can be configured for each language. |
  | RPK package | Name of an RPK. After you select a native app, this field is automatically filled in with its RPK name. |
  | Min. PRK version supported | Enter an integer ranging from 1 to 999999999. If the configuration is incorrect, the redirection may fail. How to Obtain: Check the **versionCode** field in the **manifest.json** file. |
  | Min. version of quick app engine | Minimum version number of Huawei Quick App Loader required by an ability. |
  | Redirection URL | Deep link for redirecting to the landing page. Correct formats: huawei:// com.huawei:// com.huawei://hag com.huawei://hag/App/ability com.huawei://hag/ability?type=App&test=1 Incorrect formats: huawei com.huawei com.huawei.xxx URL starting with http:// URL starting with https:// |
  | Enable in-ability search | Indicates whether to provide the search capability. If this parameter is set to **Yes**, you need to select a parameter from the following redirection parameters as the search parameter. For example, when a user says "search for a fairy tale book (desired content) in Taobao (app or ability name)", the app, with the search capability enabled, can respond to the spoken request. |
  | Redirection parameter settings | For details, please refer to **Redirection parameter settings** for configuring an APK link. |
  HTML5 link parameters
  | Parameter | Description |
  | --- | --- |
  | Redirection URL | URL of the landing page. |
5. (Optional) Configure content data synchronization.
  HUAWEI Ability Gallery periodically obtains and saves specified data from your server, so that the data can be used to provide abilities for users. This greatly reduces the frequency of accessing your server, and shortens the service request delay to some degree.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162812.42958721292472505328100050948377:50001231000000:2800:C3518CA2B0B3804A1C314D63A5F177164C156B82AD431FB070D322751E87F97F.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Access key | Access key of the content synchronization URL. This parameter is optional. |
  | Secret key | Secret key of the content synchronization URL. This parameter is optional. |
  | Url | Select an API type and enter the content synchronization URL. |
