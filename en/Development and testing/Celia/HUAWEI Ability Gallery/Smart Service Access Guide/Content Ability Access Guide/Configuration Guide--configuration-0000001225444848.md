---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-0000001225444848
fileName: configuration-0000001225444848
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating a content ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

The following figure shows the process of configuring a content ability.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.66578661840190456700485229342305:50001231000000:2800:C6F72CCCCB8CD5068BD5F41667A4BC74E9363D1E1FEFED07C3C0A42F2A7592B9.png?needInitFileName=true?needInitFileName=true)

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
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console > HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.65447557612086392131863422143572:50001231000000:2800:FD20422744D4947BCF79BB239A83371D281F48658E6D299984D6D3032218DD84.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.91542793100907513260149352190823:50001231000000:2800:9FEB5D79F99D85A47E2919BCA705621EF38FE3A96051C8394DCDA0773252D123.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed.
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.24097688055269629079294010216238:50001231000000:2800:3591B748246FB14E263DC2188E7D2E0D11261CBA7BB1DA0F17C6E10FE9F8BFAB.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.85978362243185288743823425642465:50001231000000:2800:A9A010296AA1D351EC41185DE311977BC11686F974DABC9B74D8A1D356B20419.png?needInitFileName=true?needInitFileName=true)
  (4) Click **Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.43585189309287405815452600659808:50001231000000:2800:671F61E08099E20FDDDD67AA8E132247D18ACC5379DD893402220BCC8DC5FD65.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click **Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162820.16754424332469929586315710969974:50001231000000:2800:6C5E16C3D2352035AFB2230B6305D3DD96B669F7814809572B7E155C24E5E603.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.41113225795002987607179744872540:50001231000000:2800:593C11DFE1EF7AB9EAEC4F4BC170C5D1D8DFFD56AE2311825CFDCB6BF16D19D6.png?needInitFileName=true?needInitFileName=true)
  For details about how to fill the questionnaire, please refer to the guide in the *Cyber Security and Privacy Protection Due Diligence Questionnaire*, which you can download as shown in the figure below.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.52460595036221088153275809072177:50001231000000:2800:AAB93D8767EAE347724189E076ED4A07A16C34660D8EFEB8BF951AEADF6536D9.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.18044497581979591702660416730123:50001231000000:2800:4359ABBD4544D684416E1CB2C43B5DCFF9C35078A95C2C1637EDA320BC0B1698.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information > Review results > Security and privacy**to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.51755158519285431566422416315741:50001231000000:2800:8389E042E001D0722B0F592AD0F56BAFBBD4BF2D8FB2207266FAAF76E80F4FC5.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.30442982461848034663243410027764:50001231000000:2800:F96C24F72CD0CE01E384AB64FEE6589DABA9CD872F15642C0669130CC72831E1.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.29583897747182401019793866097873:50001231000000:2800:6B29F2F7EE38B40C40C8C473748B8256A0F11FAEBDF5BD530788245F7D4FF63B.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.75587577247577241518493211402726:50001231000000:2800:19824FE067831DAE4C6DBBDC7599BC1D5C290317098C1663701DEB241FCCD0A9.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.31839236125113072594827658016291:50001231000000:2800:286E2D4F560A46AE8F131113EA5938D87F99ECCBBECCA1037733C9A42B1DF4C5.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162821.03094846202491141134929365352858:50001231000000:2800:50CE1E6AD70A6E51C71AA4B9096173F35161630232F2880D4F4365E030B18681.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.67620145460738880163660906572604:50001231000000:2800:D2A3E18C242D66CF84545F062495053F1ABD13527BC25DF85D261C087E8DFC3F.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.04394159808780757134557111436540:50001231000000:2800:9C6930E3A61B909812F7721B665099A2F3F95833348B900BD6A3660B6386D1CE.png?needInitFileName=true?needInitFileName=true)
  Basic information
  | Parameter | Description |
  | --- | --- |
  | Intent ID | The intent ID is sent to the corresponding ability through an ability request, and the ability responds based on the intent ID. The ID can contain only letters, digits, underscores (_), and dots (.), and must be unique under an ability. |
  | Intent name | The intent name facilitates intent management and is used only for operations review and intent recognition. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Category | The intent category is related to the ability category selected during ability creation. |
  Trigger modes
  | Parameter | Description |
  | --- | --- |
  | Image recognition | Used in scenarios where image recognition is required. The ability is triggered when users express intents by taking photos or recognizing images on the screen. For example, a user takes a photo of a flower for the purpose of recognizing what type of flower it is. In this trigger mode, select Have CV capacity if you are able to provide the computer vision capability. |
  | Barcode | Used in scenarios where 1D barcode recognition is required. The ability is triggered when users express intents by scanning barcodes. |
  | Keyword | Used in scenarios where search is required. The ability is triggered when users express intents by searching for keywords. For example, a user searches for the keyword encyclopedia. Note: Use commas (,) to separate keywords. |
  | Voice | Used in scenarios where AI Voice or a speaker is required. The ability is triggered when users express intents through voice commands. For example, a user checks the weather using a speaker. If the voice trigger mode is selected, you need to set voice corpus. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.41282782933090522278530014244766:50001231000000:2800:A4B6A92E764CB7F8AB722CE3CF63911F37BBCA083A05BE9F51B2862125BEC692.png?needInitFileName=true?needInitFileName=true)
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
    ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.66238709633563663368286513652566:50001231000000:2800:E98ED8BC55A114E9399D813FFCE6B0B77BC6F67CE36198E4B01997898419948E.png?needInitFileName=true?needInitFileName=true)
    | Parameter | Description |
    | --- | --- |
    | Type | **User reminder**: Remind users of their service changes (for example, flight take-off reminder). **Service entry**: Provide an entry for specified users to enjoy a service they want, for example, the entry of buying airline tickets. **Content recommendation**: Recommend ability-related content to users, for example, recommendation of cheap airline tickets. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
    | Event | Unique name of a pushed event under an associated app (or app ID). |
    | Description | Event push scenario and usage. |
    | Push to specified users | If you select**Yes**, you need to link accounts. For details, please refer to step 5. If account linking is not required, select **No**. |
    | Duration | Duration in which an event card will stay visible on the screen, which is calculated from the event start time. The event start time is carried in the event notification. If it is not carried in the notification, the stay duration is calculated immediately after the notification is received. |
    | Type | Select **Web service**. |
    | New fulfillment/Associate existing fulfillment | Click Configure to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  - Preset event
    ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.48023441835210233511533203975551:50001231000000:2800:43DFF9A1F8E96FA3296FC58085509FE2261532B479DC1DB45DBF9C72EAAD0DBF.png?needInitFileName=true?needInitFileName=true)
    | Parameter | Description |
    | --- | --- |
    | Type | **Account linking guide**: If an ability requires account linking and a user subscribes to the ability but does not link accounts, an event of this type will be pushed from your server to instruct the user to link accounts. **Service setting**: For an ability that is available only after user information is set, after a user subscribes the ability and link accounts, an event of this type will be pushed from your server to instruct the user to set personal information. For example, express delivery abilities require users to set phone numbers. This event is not required if an ability can be used without user information set in advance. **Service introduction**: After a user subscribes to an ability, link accounts (if necessary), and sets personal information (if necessary), an event of this type will be pushed from your server to introduce the ability content to the user. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
    | Event | Unique name of a pushed event under an associated app (or app ID). |
    | Description | Event push scenario and usage. |
    | Duration | The duration cannot be changed for preset events. |
    | Type | Select **Web service**. |
    | New fulfillment | Click Configure to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
    3. Resident intents
    Resident intent cards can be used only in HUAWEI Assistant TODAY. If you need a resident intent card, just creat it, with no need to push events. The card will be always available in HUAWEI Assistant TODAY. It is able to redirect users to your ability or recommend content to users, such as popular recipes and hotels.
    ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.99708926390752844288005703407098:50001231000000:2800:5BBF05BB7C98EBD18EC7988BDA2B313AB0EE86E561A23C957B405F8642B15791.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Web service**, the ability is displayed as a resident card. |
  | New fulfillment/Associate existing fulfillment | Click Configure to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click**Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.58257232162159963190002621668095:50001231000000:2800:2D4EDA9F6FD8B74AA8CCFBEEBAF257544BCAFD7D526E822CF5E08526AC2888F4.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162822.25863545803844073682762168866922:50001231000000:2800:31DA2DA1236643F052A657FE3F1909AC95700198F2B447834D0E5CCD420132B7.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The name can contain a maximum of 50 characters, including characters and digits. |
  | Type | Select Web service. |
  (3) Configure the setting mode.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162823.46100751528140092934939183432457:50001231000000:2800:29024FFF60FC27284A0F27DD92103A6D149BF55C9376E70A98371EB03A42C354.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162823.55090261811278979805796479665898:50001231000000:2800:24D5C8AA8A0444B201A2EBDC19EF506BB9C7C4DECA10F92742C091305364B87B.png?needInitFileName=true?needInitFileName=true)
  Service links
  | Parameter | Description |
  | --- | --- |
  | Link to app | Enter the link URL and app package name, for example, **com.company.module**. Enter the supported minimum app version, which is an integer ranging from 1 to 999999999. |
  | Link to quick app | Enter the link URL. Enter the supported minimum RPK version, which is an integer ranging from 1 to 999999999. Enter the supported minimum version of Huawei Quick App Loader, which is an integer ranging from 1 to 999999999. |
  | Link to HTML5 page | Enter the link URL. |
  (5) Configure the Card.
  The web service mode is supported.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162823.88328691984079081211717877569199:50001231000000:2800:B1696E309C3BC26EB47550D8C04876A66F11434A4958E51C7604D71BB6E09CFE.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162823.26126037462166660280512563226445:50001231000000:2800:71F452AE38F455CAFE5FF1B546DCE190E584CFA6A3AFB1D6C7D52553E3989D3F.png?needInitFileName=true?needInitFileName=true)
5. (Optional) Configure account authorization.
  Account authorization is divided into two parts: **Huawei authorizes developer** and **Developer authorizes Huawei**.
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162823.14088605122451733774156593593871:50001231000000:2800:9EE01B6F367904FE12ACA7E376A70F45D49C8FEA69E779B250E7DA6BEA10115D.png?needInitFileName=true?needInitFileName=true)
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
