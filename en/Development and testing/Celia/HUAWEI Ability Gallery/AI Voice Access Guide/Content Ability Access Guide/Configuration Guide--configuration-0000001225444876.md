---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-0000001225444876
fileName: configuration-0000001225444876
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > Content Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating a content ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

The following figure shows the process of configuring a content ability.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.97523934771615649130283285299874:50001231000000:2800:04C12AECA327EC9E49328D0F63280C9D911A25CC0F65035A02246DC560B9E2D1.png?needInitFileName=true?needInitFileName=true)

#### **2. Configuration Procedure**

| No. | Step | Description |
| --- | --- | --- |
| 1 | Create an ability. | Create an ability model. |
| 2 | Configure ability information. | Enter basic ability information, select countries or regions where the ability is to be released, and enter ability presentation information. |
| 3 | Add an intent. | A content ability intent can be a user intent or event intent. User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather.Event intents: event notifications that you sent to HUAWEI Ability Gallery. When receiving an event intent, HUAWEI Ability Gallery checks whether the event name matches the configured one. If so, the event-related card is displayed to the user when he/she accesses Smart Service.Resident intents: If an ability is defined as a resident intent and a user subscribes to the ability, the ability will exist in HUAWEI Assistant TODAY until being covered by another ability. |
| 4 | Add a fulfillment. | The web service and code editing modes are supported. In the web service mode, you can configure ability fulfillment information, including the ability address, authorization information, AK/SK authorization, header authorization, OAuth authorization, and parameter configuration.Code editing is a quick and convenient development mode provided by HUAWEI Ability Gallery. You can develop abilities that comply with the ability category schema definition by editing code online based on existing abilities. Configure service links. |
| 5 | (Optional) Configure account authorization. | Push event notifications to Huawei users and authorize them to access resources on your server. |
| 6 | (Optional) Configure content data synchronization. | After you configure content data synchronization, HUAWEI Ability Gallery starts a timer to periodically obtain and save data from your server. |
| 7 | (Optional) Configure subscription links in HUAWEI Assistant TODAY. | HUAWEI Assistant TODAY allows users to go to the subscription page of an ability by tapping a subscription link. You can configure the subscription links. |

#### **3. Configuration Example**

1. Create an ability.
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console**>**HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.86209823838585154657030607173488:50001231000000:2800:C44AA475A6B9C43FB0C4F43160383EDBD3C81D9015321481E8F053B69D1C1D47.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.58786525791031975696251936360296:50001231000000:2800:19F815A8FBBB7CC54382F640BCB608BC459EF78D1632A673EADF5F573CB906D5.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed.
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.91619309044352034269161865688825:50001231000000:2800:BEEA1E6A38D4977FFB47201178ED347BF8536C75E89AFDAA4F913E5F88B0DE56.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.76106556607493541050450039817083:50001231000000:2800:8E2E5985ADB117D046EA09C708422F69E98193F8610239DE1B024FF466775F87.png?needInitFileName=true?needInitFileName=true)
  (4) Click **Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.50132729445334598397770912758902:50001231000000:2800:26463EA2AB29636D03591D12995417D1EB301D9B672A017AF495C3EB1DE3CE16.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click**Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.15950998360398988372648884589960:50001231000000:2800:E80527E90875FFD89A1C0A2A63BCAF7F6778C7F496F1EBB720F175849D5B0A09.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162906.23353478457400896332990603929466:50001231000000:2800:90D03E3FDEA612A3D66E645A13A8B4B15496CDD9926F08B133CB9E7FC29AAECA.png?needInitFileName=true?needInitFileName=true)
  For details about how to fill the questionnaire, please refer to the guide in the *Cyber Security and Privacy Protection Due Diligence Questionnaire*, which you can download as shown in the figure below.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.64834187322998575345028108935859:50001231000000:2800:E1171715AA02DE1843AF2AAD176D6927FD35F716D2EEA6068FEA6C1053C8F223.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.25907850856685064304930650549059:50001231000000:2800:7A2D39AC39466A71ACF03495B438C97269119BF5C470FA32CA615FA653A8ED12.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information** > **Review results** > **Security and privacy** to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.96356494166345933828971050631121:50001231000000:2800:3F385733718FCB09830D6B3DF22DBA1D7512F8422EE5FB86756D10C4A1A822B0.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.54080118024783159361590950148864:50001231000000:2800:2C0E548D9FAE60FD6F1299F2023105C89DCA11BC47394DBDE3A0C39E0944869B.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.88501845047734365408692060474884:50001231000000:2800:BFF69EEEB3ACF43165DB87B7275BFF853A817F8275181725A1BF1F18AE7F40B0.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.94201982974486544154550268278263:50001231000000:2800:3F61921E7710BEDFD0C553BA5DB8C3DE7DA90253F735992AA806FC9906E26019.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.54757014770614707903138698212000:50001231000000:2800:E80C9765BBCF989DD8DD77C79AA78B56F6F2C632F4E3099DF4763356DE914C0E.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162907.65508437732255740677920108327309:50001231000000:2800:DBE5F4DC2C1DE435C6866EB849ECB83B754534262C6493AB870435B0FA5705AC.png?needInitFileName=true?needInitFileName=true)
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
  | Preview images | Images for an ability, which will be displayed on the ability details page in HUAWEI Assistant TODAY. Dimension: 1080 x 1920 px Format: PNG, JPG, or JPEG Quantity: 3 The template of [Preview Images Design.zip](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20201021143130.79748079712653579705010834583842:50511124060545:2800:47F2120AE10B5282158A11D3A5857D84451A43D732C32AEC2C9A749E368B697F.zip?needInitFileName=true) |
3. Add an intent.
  Intents of content abilities are classified into user intents, event intents, and resident intents. At least one of them must be configured.
  1. User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather. If your user's intent matches the intent you configure here, HUAWEI Ability Gallery will provide the user with the required ability.
  (1) Click **Add user intent**. The configuration page is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.63825247221905605923671259286579:50001231000000:2800:AC5A7A745805C66CA3EF615EB80701D2BB5037E6B94B10152848B3EB1276CFB5.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.39802739239434144776021610215629:50001231000000:2800:865D5EEBE7AFA2459454194E8DEA2A342522FD5A90CA6FA5E50FDE275CDDE9BD.png?needInitFileName=true?needInitFileName=true)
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
  | Barcode | Used in scenarios where 1D barcode recognition is required. The ability is triggered when users express intents by scanning barcodes. |
  | Keyword | Used in scenarios where search is required. The ability is triggered when users express intents by searching for keywords. For example, a user searches for the keyword encyclopedia. Note: Use commas (,) to separate keywords. |
  | Voice | Used in scenarios where AI Voice or a speaker is required. The ability is triggered when users express intents through voice commands. For example, a user checks the weather using a speaker. If the voice trigger mode is selected, you need to set voice corpus. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.74624598889629773612220378070078:50001231000000:2800:843F21C55F30B42C4C813C9060737A90298C3AAB6C9EC37560FCDDC311E8EF1B.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Keyword | Keywords can be configured in multiple languages. The languages that can be selected are the same as those supported for presentation information. When a user changes a language for ability presentation information, the keyword information in that language needs to be changed accordingly, and the system checks whether keywords are configured for at least one language. |
  Intent fulfillments
  | Parameter | Description |
  | --- | --- |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Web service**, HUAWEI Ability Gallery obtains data from your server through an API and provides the ability for users. The ability experience is defined by Huawei. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  2. Event intents: event notifications that you sent to HUAWEI Ability Gallery. When receiving an event, HUAWEI Ability Gallery checks whether the event matches that already configured.
  Events fall into two categories: custom events and preset events.
  (1) Click**Add event intent**. The configuration page is displayed.
  - Custom event
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.87701733509207195169076169809022:50001231000000:2800:502E348EAECEF62DD6CFE95FDA5F5F7542EB4DAD0F7A46AE6C1F9408AAE6DA0D.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Type | **User reminder**: Remind users of their service changes (for example, flight take-off reminder). **Service entry**: Provide an entry for specified users to enjoy a service they want, for example, the entry of buying airline tickets. **Content recommendation**: Recommend ability-related content to users, for example, recommendation of cheap airline tickets. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
  | Event | Unique name of a pushed event under an associated app (or app ID). |
  | Description | Event push scenario and usage. |
  | Push to specified users | If you select **Yes**, you need to link accounts. For details, please refer to step 5. If account linking is not required, select**No**. |
  | Duration | Duration in which an event card will stay visible on the screen, which is calculated from the event start time. The event start time is carried in the event notification. If it is not carried in the notification, the stay duration is calculated immediately after the notification is received. |
  | Type | Select **Web service**. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  - Preset event
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.76730664011990868810805508140949:50001231000000:2800:A33E6848A3C4648DC37F3A12C5CA8AF58575950B5ADF88A947BF89440EF7214F.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Type | **Account linking guide**: If an ability requires account linking and a user subscribes to the ability but does not link accounts, an event of this type will be pushed from your server to instruct the user to link accounts. **Service setting**: For an ability that is available only after user information is set, after a user subscribes the ability and link accounts, an event of this type will be pushed from your server to instruct the user to set personal information. For example, express delivery abilities require users to set phone numbers. This event is not required if an ability can be used without user information set in advance. **Service introduction**: After a user subscribes to an ability, link accounts (if necessary), and sets personal information (if necessary), an event of this type will be pushed from your server to introduce the ability content to the user. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
  | Event | Unique name of a pushed event under an associated app (or app ID). |
  | Description | Event push scenario and usage. |
  | Duration | The duration cannot be changed for preset events. |
  | Type | Select **Web service**. |
  | New fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  3. Resident intents
  Resident intent cards can be used only in HUAWEI Assistant TODAY. If you need a resident intent card, just creat it, with no need to push events. The card will be always available in HUAWEI Assistant TODAY. It is able to redirect users to your ability or recommend content to users, such as popular recipes and hotels.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.90221967686700838876088697990542:50001231000000:2800:F103A0CCA9E13CCA742299094DEE2D3C81F5F77C19F19CF2E53DDCD3F174B042.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Web service**, the ability is displayed as a resident card. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click**Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.01664629243654766160339070645521:50001231000000:2800:D4273138EB34A170C8399FF64892AF3D08B7EED41BC1E57BA70AAA3B88DDA620.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162908.41976721130789240659994476391789:50001231000000:2800:7FFC8D30D048A3392A8C53B119653988DD82D2D5DC58D1140AE2565D1AFC6054.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The name can contain a maximum of 50 characters, including characters and digits. |
  | Type | Select **Web service**. |
  (3) Configure the setting mode.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.55871157501849347683060107994040:50001231000000:2800:46B30E916FAA811B9A93200361E081AECCBAB5F1E6F783A995907D3BC1BC4F32.png?needInitFileName=true?needInitFileName=true)
  Distributable ability capabilities
  | Parameter | Description |
  | --- | --- |
  | Provide texts and images | The ability provides texts and images. |
  | Provide voice broadcasting | The ability supports conversion from text into audio. |
  | Provide audio resources | The ability supports audio playback. |
  | Provide video resources | The ability supports video playback. |
  Personal data authorization
  | Parameter | Description |
  | --- | --- |
  | Anonymized unique device ID | Unique ID of a Huawei device, which can be used to count the number of users. The ID varies by developer and will change when a user reinstalls the app. |
  | User location | Location information obtained from a user device (such as a phone or tablet with the positioning function), including the longitude and latitude. The information can be used to check the weather or recommend nearby services. |
  | Voice texts or photos of a user | The text recognized from user speech is used in Natural Language Understanding (NLU) to identify and respond to user intents. For example, a user can query the weather through voice commands. The photo taken by a user is used in Computer Vision (CV) to identify and respond to user intents. For example, a user can take a photo to search for similar products. |
  | Anonymized unique advertising ID | Open advertising identifier (OAID) is a temporary universally unique identifier (UUID) that varies by developer. It is used to advertise, recommend, and profile by device while protecting user privacy. Users can reset their OAID as needed. |
  (4) Configure service links.
  The links (required only for mobile phones/tablets) are configured for the **Go to service** function (tap the three-dot icon button on the top of the card and then tap **Go to service**), which are different from those to be redirected when a card is tapped.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.14968055498573792194300630764139:50001231000000:2800:16332937A5628054C80EF9FFA00D4B268D9F56CAE62E6C8543E7DEF0D673B49E.png?needInitFileName=true?needInitFileName=true)
  Service links
  | Parameter | Description |
  | --- | --- |
  | Link to app | Enter the link URL and app package name, for example, **com.company.module**. Enter the supported minimum app version, which is an integer ranging from 1 to 999999999. |
  | Link to quick app | Enter the link URL. Enter the supported minimum RPK version, which is an integer ranging from 1 to 999999999. Enter the supported minimum version of Huawei Quick App Loader, which is an integer ranging from 1 to 999999999. |
  | Link to HTML5 page | Enter the link URL. |
  (5) Configure the Card.
  The web service mode is supported.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.08079262807486061668774324016352:50001231000000:2800:FE00132DD76D6893FF409C848E7B2742EBE951B167402884964DCB27D52DDB2B.png?needInitFileName=true?needInitFileName=true)
  (Optional) Web service card instance: If an ability fulfilment needs to be displayed as a card, you can select a card template and configure a maximum of 20 card instances.
  Configure the card style to quickly generate a card instance, and click **Set**.
  For details, please refer to [General Card Design and API Development](https://developer.huawei.com/consumer/en/doc/distribution/service/general-card-design-0000001225604784#EN-US_TOPIC_0000001225604784__p8060118).
  The web service mode is supported.
  - Web service
    HUAWEI Ability Gallery obtains data from your server through an API and provides the ability for users. The ability experience is defined by Huawei.
  | Parameter | Description |
  | --- | --- |
  | Service URL | Access URL of your service. Enter an HTTPS URL to ensure data transmission security. |
  | Authorization type | Configure authorization information if your service URL can be accessed only after authorization. The following authorization modes are available: AK/SKAuthentication is performed based on a pre-shared key. HeaderAuthentication is performed based on parameters carried in the HTTP request header. OAuthOAuth 2.0 authentication is performed. Currently, only the client mode is supported. |
  | Access key | Access key for accessing the instruction receiving URL. |
  | Secret key | Secret key for accessing the instruction receiving URL. |
  (Optional) Configure API parameters.
  You can configure parameters when using the HUAWEI Ability test tool to perform an API test.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.37878060167131203310016322449668:50001231000000:2800:47CC03011243D6EA0B427CFBF0CCFCDA02C5BCDC2C702FE2AA8714131EDBD511.png?needInitFileName=true?needInitFileName=true)
5. (Optional) Configure account authorization.
  Account authorization is divided into two parts: **Huawei authorizes developer** and **Developer authorizes Huawei**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.76016520227331251576586205996603:50001231000000:2800:0E606DDC0FC6FCDEC1E004CF9D652333F606DF27C6C8BB2E618478206B9D2C62.png?needInitFileName=true?needInitFileName=true)
  1. **Huawei authorizes developer**
  You can link your account to HUAWEI IDs so that you can push event notifications to Huawei users.
  | Parameter | Description |
  | --- | --- |
  | Instruction receiving URL | This URL is used by HUAWEI Ability Gallery to synchronize Huawei user information to your server. After processing the information, your server needs to return a URL for the user to sign in to your ability. |
  | Access key | Access key for accessing the instruction receiving URL. |
  | Secret key | Secret key for accessing the instruction receiving URL. |
  2. **Developer authorizes Huawei**
  Huawei users can link their accounts to your account to access resources, such as audio album purchased, on your server.
  | Parameter | Description |
  | --- | --- |
  | Authorization type | Set this parameter to **Authorization code**. |
  | Authorization URL | URL for obtaining the authorization code. This parameter is optional. |
  | Token URL | URL for obtaining the AT/RT. |
  | Client ID/Client secret | Access encryption. |
  | Account acquisition | Select this option if you require that the account provided by you must be linked before users can access your ability. |
6. (Optional) Configure content data synchronization.
  HUAWEI Ability Gallery periodically obtains and saves specified data from your server, so that the data can be used to provide abilities for users. This greatly reduces the frequency of accessing your server, and shortens the service request delay to some degree.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162909.27924433182553618714370947025808:50001231000000:2800:C18AEFB63F55A6B73B3722935F02910790F41C238F6ED73BF64B029B289437C3.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Access key | Access key of the content synchronization URL. This parameter is optional. |
  | Secret key | Secret key of the content synchronization URL. This parameter is optional. |
  | Url | Select an API type and enter the content synchronization URL. |
7. (Optional) Configure subscription links in HUAWEI Assistant TODAY.
  Users can not only subscribe to an ability in HUAWEI Assistant TODAY, but also can click subscription links in other channels to go to the subscription page of the ability. You can configure subscription links in your app, Weibo, WeChat official account, and WeChat applet.
  Subscription link format: **com.huawei.intelligent://service.hag/service_detail?abilityId=*xxxx**
  Example: subscription link for the ability card of HUAWEI Video: **com.huawei.intelligent://service.hag/service_detail?abilityId=09c8f8c1650c478196df7bdb52ac7e00**
  Link configuration method: After the ability is brought online, view the ability ID in HUAWEI Ability Gallery. Use the obtained ability ID to replace *xxxx* at the end of the subscription link. (The ability ID can be found in **Basic information**.)
