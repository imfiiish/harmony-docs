---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-guide-0000001269764949
fileName: configuration-guide-0000001269764949
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide > Content Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating a content ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

The following figure shows the process of configuring a content ability.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.90148269287787301874821871235534:50001231000000:2800:3DED7A46C5167AB05B508E9D93D2E29F636578DF933C5281A136FD1889D6A1FE.png?needInitFileName=true?needInitFileName=true)

#### **2. Configuration Procedure**

Configuration procedure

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
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console** > **HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.45540340131777163971711759826202:50001231000000:2800:035CDB9C39F6A9D9FC6AC0A842EC7C7890EF9CBD05DDD3303ED2981F775ADC34.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.04589276343336244154164762813962:50001231000000:2800:0B13D51F774959F48E2057EFB8C18199BD6D12570704347E8C2CCB76EBE38638.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed.
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.47107464116943645194559682063347:50001231000000:2800:18680019DA8380906035AFED687707BE091B099C05790B6E8AB0716193AB25B9.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.11637824120461076660548235441534:50001231000000:2800:D5BA0F17C402731DA714CA5B8D86488DEC0EF6C7FB75A5F1C5FCD6B79BC5EF30.png?needInitFileName=true?needInitFileName=true)
  (4) Click **Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162853.96116829013548819128827542831956:50001231000000:2800:839082F9DB2FD5444E8D825D404E7628EFC136C32262081E062C5D85B7AD3E92.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click **Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.73905679003293848269270031969687:50001231000000:2800:B501BC8DF9C9A34F09584D3F4334A8F5821A082F181A7284AB50773B526F8328.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.73829985454020556908102555461987:50001231000000:2800:6B1092402F96C19EDFA8A0DA2C5DA3E2F02358455F339CF6C7F8D438395EC7D7.png?needInitFileName=true?needInitFileName=true)
  For details about how to fill the questionnaire, please refer to the guide in the *Cyber Security and Privacy Protection Due Diligence Questionnaire*, which you can download as shown in the figure below.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.62518565136832772103767525172221:50001231000000:2800:B1BE0034254CE1E4F4261892A8FD1F781F8056F160B0449C4ABE01F6CE30B44A.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.54228185676950894640663738817462:50001231000000:2800:959C3651BBDA80AE6D69926ADF072405E0B0A1CB8FC56745A5FFFA6B950C6C57.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information** > **Review results** > **Security and privacy** to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.91342295330966584905631913126629:50001231000000:2800:5014CF8AD7678A8AD2443CD206D1D69024AF624FD98CC1C2B627BC9C5826AAAC.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.06690555870156026119670029258757:50001231000000:2800:BC038F17B47B927A472E00219FBD2458A70C1B736A2ED923D4DC26BE12552EB5.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.24943203488990275863366280463887:50001231000000:2800:313B679EE71C472838736CCA6FBBE5AE9BE1C48BC9664B07455A0FB51644504F.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.68338064752560380582551468557298:50001231000000:2800:EEBC589C332533C26F88FC54866A8E9E891B52A7242EAD0CAD2C9B624BA406C1.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162854.76981218718885196389754992738606:50001231000000:2800:3E6EC2DB5C40935A6273F8969A72962142FD1ADE14125E49257158B30443DFAB.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.92751073751574900413354283186031:50001231000000:2800:57E73D8FAEC57440A3CCB9A1C87FD088293BED0C9F558A15416787A93E8799F2.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.44299269556006816243943556666253:50001231000000:2800:030E2FF00DF1C8DCA962B862BFBF20D17015D88C49421F07E5CCB9FC3E924863.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.34482380276879314516883347093716:50001231000000:2800:E5DFF623F1C047B714984E23A8D34D9734F72A8E6935CCB661CA8F4E2E815780.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.95091227322615634946986762608744:50001231000000:2800:4CA2EEF4A38C5CD64AB52F08110B6B841A1951E039A00160605FD3925F05FBBD.png?needInitFileName=true?needInitFileName=true)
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
  (1) Click **Add event intent**. The configuration page is displayed.
  - Custom event
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.51019416461672923192659626977865:50001231000000:2800:7EE24189CF42E8F0B24D6C9D21A003677A40C7E7B05E65A0FF816988796FB64A.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Type | **User reminder**: Remind users of their service changes (for example, flight take-off reminder). **Service entry**: Provide an entry for specified users to enjoy a service they want, for example, the entry of buying airline tickets. **Content recommendation**: Recommend ability-related content to users, for example, recommendation of cheap airline tickets. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
  | Event | Unique name of a pushed event under an associated app (or app ID). |
  | Description | Event push scenario and usage. |
  | Push to specified users | If you select **Yes**, you need to link accounts. For details, please refer to step 5. If account linking is not required, select **No**. |
  | Duration | Duration in which an event card will stay visible on the screen, which is calculated from the event start time. The event start time is carried in the event notification. If it is not carried in the notification, the stay duration is calculated immediately after the notification is received. |
  | Type | Select **Web service**. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  - Preset event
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.28080839172285361265920321162933:50001231000000:2800:A26A1EA112BB6AA544D5A3057F2499A0738C0FCED6B2C0ABD023755384D3BDED.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Web service**, the ability is displayed as a resident card. |
  | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment**to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click **Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.96558168617186867716580403969696:50001231000000:2800:278080EED60BCD3E2A541412DC2D767C5418C1F45E495D4450DE86C46C319100.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162855.35024631468191579993017635853281:50001231000000:2800:72F208A2DDEC40D87CBB30F7BD1313CB105576AC5CAD0008EC28D347E7FB79D6.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The name can contain a maximum of 50 characters, including characters and digits. |
  | Type | Select **Web service**. |
  (3) Configure the setting mode.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.28894608203198762927242787975429:50001231000000:2800:695802A2DC594EAF424BFE4AB9F214358BDEFE79AC9209A738F22079EA816CAF.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.88235041600957273865555189165030:50001231000000:2800:629A57692E6AA18FD3D0515B1B9CEBD083CD25F64EAB83E30DD52B9BA1DE37F2.png?needInitFileName=true?needInitFileName=true)
  Service links
  | Parameter | Description |
  | --- | --- |
  | Link to app | Enter the link URL and app package name, for example, **com.company.module**. Enter the supported minimum app version, which is an integer ranging from 1 to 999999999. |
  | Link to quick app | Enter the link URL. Enter the supported minimum RPK version, which is an integer ranging from 1 to 999999999. Enter the supported minimum version of Huawei Quick App Loader, which is an integer ranging from 1 to 999999999. |
  | Link to HTML5 page | Enter the link URL. |
  (5) Configure the Card.
  The web service mode is supported.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.87598770593799155765304010204200:50001231000000:2800:EC7B80EADB73FD307011DF76717A304AD8D1ECB9EDFC3C3C61FC6545847BFEB4.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.01415113009750879515347379850654:50001231000000:2800:A9A1EBE69AADA72B3BF027B216D4F472E7A8B6F85EFBD878E1159C538D7E767B.png?needInitFileName=true?needInitFileName=true)
5. (Optional) Configure account authorization.
  Account authorization is divided into two parts: **Huawei authorizes developer** and **Developer authorizes Huawei**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.35975045414281333536039853080385:50001231000000:2800:CD369AF09F2BA650721B4B8614C0251D8F198D2F023EAE1B55121207C01F01CA.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162856.35335685068900737994956995062652:50001231000000:2800:1D3BB54C3CCB0E926CB5C2A00DA38C491C0F9CAB96A783EB9D7A4D365AC5C4A0.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Access key | Access key of the content synchronization URL. This parameter is optional. |
  | Secret key | Secret key of the content synchronization URL. This parameter is optional. |
  | Url | Select an API type and enter the content synchronization URL. |
7. (Optional) Configure subscription links in HUAWEI Assistant TODAY.
  Users can not only subscribe to an ability in HUAWEI Assistant TODAY, but also can click subscription links in other channels to go to the subscription page of the ability. You can configure subscription links in your app, Weibo, WeChat official account, and WeChat applet.
  Subscription link format: **com.huawei.intelligent://service.hag/service_detail?abilityId=*xxxx**
  Example: subscription link for the ability card of HUAWEI Video: **com.huawei.intelligent://service.hag/service_detail?****abilityId=09c8f8c1650c478196df7bdb52ac7e00**
  Link configuration method: After the ability is brought online, view the ability ID in HUAWEI Ability Gallery. Use the obtained ability ID to replace *xxxx* at the end of the subscription link. (The ability ID can be found in **Basic information**.)
