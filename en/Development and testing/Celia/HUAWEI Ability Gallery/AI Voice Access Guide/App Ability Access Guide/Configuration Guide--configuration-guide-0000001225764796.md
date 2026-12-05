---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-guide-0000001225764796
fileName: configuration-guide-0000001225764796
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > App Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating an app ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.95012014579172167394108186420842:50001231000000:2800:227B2C83BA88D8E86DD2DAF5CD65AB9AE33DCF71033BB8741DF9BB24D69B3314.png?needInitFileName=true?needInitFileName=true)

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
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console** > **HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.14528482484373916915468578907327:50001231000000:2800:E6EAAA5AF5AD747291E940FD122BEE2F44A1F003357591946F4AED2F1D46D3D9.png?needInitFileName=true?needInitFileName=true)
  (2) View sites and their supported countries/regions.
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.34257172304020750279605816472752:50001231000000:2800:7C9608CED655A642A9E12B4711130C0F25E9508F5FB1FEE9DC7B69A53FB77AAD.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.25427100619385562197149240250550:50001231000000:2800:ADBF888A664DEBDDB8A8D584AE78C16D57CD4D4E610360F773EC1027FED5F076.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.45106153680313327717029436378503:50001231000000:2800:353C76257435697DA84105A707F1C7091E4E84DD84254AB90B17E5851A4DF8C1.png?needInitFileName=true?needInitFileName=true)
  (4) Click **Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.34560424666972832207579715019693:50001231000000:2800:22E7D223F82703CEACAF448A6889F2D9E6E384C2F9AFB2C04085D8525F9871DF.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click **Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162914.16646954164137185185508310337808:50001231000000:2800:28790DEEBB8BF207728FA2948EB12425F33F1FE85B8D731A7613E6F91BF502B4.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.65056150349700553282698542009303:50001231000000:2800:982A49357D63E6A07EAD275A2F1FC30CFEF391B82B8446BBB9158F9B43FA084E.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information** > **Review results** > **Security and privacy** to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.16990047174605123276759398618242:50001231000000:2800:56F79C7A145926A1D08178A9F53D11A9EC68F66CBC4A1548BD91A201C51B35DE.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.55164220606741063979432034447755:50001231000000:2800:6CE804FDBF53257F4C3CD20324940B9B0D116A41A7C88519D1C6B2F58075AE2B.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.53592508199991866613529963736078:50001231000000:2800:1903862BB2A0C4CF6ECFE25CCF42AF5CE7B56E72002EF07B27C0F5DA6F2B290C.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.49614845557402787332948903354004:50001231000000:2800:BD52471049197370476F137BBE5AD6C00F9C710D748DBFD022DBD08FFDC06432.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.00048980581799499463687989363972:50001231000000:2800:3F33605F2D0E1B114F8B642C46F5BB729C465067D1D62582BD7B71B9D2778C31.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162915.07076378690084459564078260626466:50001231000000:2800:802BE639B2AB038D8D47C0E746D740CEB4B4D921E4B156BBA8F030BC2022E988.png?needInitFileName=true?needInitFileName=true)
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
  (1) Click**Add user intent**. The configuration page is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.89795098677937065860272539415026:50001231000000:2800:B9C6550DB368518EE8EF9948C66AAA300AF363D1772C160721085AB362BF6156.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.55779889771661045996653907002810:50001231000000:2800:0E256E65EF710D86ABBF489E436BC2439666061D2118AB76AB777B32B869CE2A.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.07763672428379660812483344664315:50001231000000:2800:C32B002AE0BDB44D16EF5838998FCCFEB1BFD4EF109734B4513ED5C200E9470E.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Keyword | Keywords can be configured in multiple languages. The languages that can be selected are the same as those supported for presentation information. When a user changes a language for ability presentation information, the keyword information in that language needs to be changed accordingly, and the system checks whether keywords are configured for at least one language. |
  | Touch | Click **Add device label** and select the corresponding device. Set **Name**, **Product model**, and **Product sub-model**. **Name**: A maximum of 32 characters are allowed. **Product model**: Product ID of the device that accesses the HiLink platform. This parameter is mandatory and contains 4 characters. **Product sub-model**: Product sub-ID of the device that accesses the HiLink platform. This parameter is optional and contains 2 characters. If this parameter is not set, the default value **00** is used. Note: 1. The product model and sub-model can contain only digits and letters. 2. A maximum of 50 device labels can be added. |
  Intent fulfillments
  | Parameter | Description |
  | --- | --- |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. Select **APK/RPK/HTML5** **Link**. Based on the deep link of an app or quick app, or HTML5 link, an ability is presented as an icon of the corresponding app, quick app, or HTML5 page, or can be directly accessed through voice commands. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  2. Resident intents: If an app link is defined as the fulfillment of a resident intent, the intent is saved as an icon in the app ability list of HUAWEI Assistant TODAY. When a user taps the icon, the specified page of the app is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.93180138717376457335283273389629:50001231000000:2800:35CE58879F3CBBDBF9620E81A55D8D7C66599ABDBDB280A5EC15859A3D20377F.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. Select **APK/RPK/HTML5 Link**. Based on the deep link of an app or quick app, or HTML5 link, an ability is presented as an icon of the corresponding app, quick app, or HTML5 page, or can be directly accessed through voice commands. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment**to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click **Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.39799031239072565482701387075284:50001231000000:2800:D6BB8831BC4797A4977A13FE3928221C82B24D42C473B683018D72345535265B.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.62080000909840728240640298156773:50001231000000:2800:0F57F9EA2BB0E2229A145F5AB4167B928D5EE127B88D60CB1910CA1955B68641.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The value can contain only characters and digits. |
  | Type | Select **APK/RPK/H5 Link**. |
  | Supported devices | Select the devices that the ability can be distributed to. |
  (3) Configure the setting mode.
  The options are **APK LINK**, **RPK LINK**, and **H5 LINK**.
  Select at least one setting mode. If all setting modes are supported, you can configure them all.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.65137560040458193679381687222271:50001231000000:2800:B2C99CD35F7D882F17D147697E086041CD2F7CECD8F48E9CF3726B2197943941.png?needInitFileName=true?needInitFileName=true)
  APK link parameters
  | Parameter | Description |
  | --- | --- |
  | APK LINK | Enable it if you want to redirect your users to an app when they tap an ability icon. In the voice scenario, the app is opened by voice command. |
  | App | Name of an app. You'll find all apps that you released on AppGallery from the drop-down list. Select the desired one. |
  | App keywords | Common keywords of an app, which are used for voice trigger scenarios. For example, if you configure Taobao as a keyword of the Mobile Taobao app, a user can say "Taobao" to open Mobile Taobao. App keywords must be configured based on the languages supported by the app. A maximum of 10 keywords can be configured for each language. |
  | App package | Enter an app package name. |
  | Activity | URL of the app home page. If the URL cannot be obtained, set this parameter to **NA**, which does not affect the service running. |
  | Min. app version supported | Enter an integer ranging from 1 to 999999999. If the configuration is incorrect, the redirection may fail. How to obtain: Check the**versionCode** field in the **AndroidManfest.xml** file. |
  | Min. Android version | Minimum Android version required by an ability. |
  | Redirection URL | Deep link for redirecting to the landing page. Correct formats: huawei:// com.huawei:// com.huawei://hag com.huawei://hag/App/ability com.huawei://hag/ability?type=App&test=1 Incorrect formats: huawei com.huawei com.huawei.xxx URL starting with http:// URL starting with https:// |
  | Enable in-ability search | Indicates whether to provide the search capability. If this parameter is set to **Yes**, you need to select a parameter from the following redirection parameters as the search parameter. For example, when a user says "search for a fairy tale book (desired content) in Taobao (app or ability name)", the app, with the search capability enabled, can respond to the spoken request. |
  | Redirection parameter settings | Dynamic parameters in a deep link, whose values are generated based on the user intent. Such parameters are not needed if an ability already makes the user intent clear through the redirection URL; otherwise, set necessary parameters such as the song or singer name for searching for a song. If this parameter is set to **Yes**, you need to select a parameter from the following redirection parameters as the search parameter. |
  | Parameter | Name of a redirection parameter in a deep link. (The parameter is**param1** mentioned in [App Ability Deep Link Development](https://developer.huawei.com/consumer/en/doc/distribution/service/development-guide-0000001270004737#EN-US_TOPIC_0000001270004737__p8060118).) |
  | Standard name | Leave this parameter empty. |
  | Type | Three options are available: **string** (character string), **int** (integer), and **float**(floating point). |
  | Length | Maximum length of a parameter. This parameter is available only when **Type** is set to**string**. |
  | Description | Description of a parameter. |
  | URL encoding | Indicates whether to perform URL encoding for the parameter value before a deep link receives it. |
  | Default value | If this parameter is not set, the default value will be used. |
  | Mandatory | Specifies whether this parameter is mandatory for using a deep link. |
  | JSON object parameters | If the values of parameters in a deep link are defined in JSON format, you need to describe the parameters in each JSON data structure. For example, if a parameter is in the format of **param1={"param2":"value2","param3":"value3"}**, it is a JSON object parameter, in which **param1** is the parent parameter, and **param2** and **param3** are child parameters. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162916.00260676053807540311313186042004:50001231000000:2800:D8D75D524727A6AA16122C18C24432C553D0364653FA3E66AB56C7D94BE860C3.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.35292838716729035728778457244661:50001231000000:2800:AD2B8003A4C71A79F7141C1A707CB2943D0F44878F20EBBE7650C09313D2BA67.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Access key | Access key of the content synchronization URL. This parameter is optional. |
  | Secret key | Secret key of the content synchronization URL. This parameter is optional. |
  | Url | Select an API type and enter the content synchronization URL. |
