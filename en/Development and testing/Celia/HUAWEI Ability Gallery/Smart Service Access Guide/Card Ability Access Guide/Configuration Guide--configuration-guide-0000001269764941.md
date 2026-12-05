---
title: "Configuration Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/configuration-guide-0000001269764941
fileName: configuration-guide-0000001269764941
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Configuration Guide

After creating a card ability using HUAWEI Ability Gallery, make necessary configurations for subsequent testing and release.

#### **1. Configuration Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.50188935567631288591677061460639:50001231000000:2800:B678B3BE7B4C18F30206A3703219280DBDEFE99EA91AF4C79826A56D894DCB11.png?needInitFileName=true?needInitFileName=true)

#### **2. Configuration Procedure**

| No. | Step | Description |
| --- | --- | --- |
| 1 | Create an ability. | Create an ability and set required parameters such as the ability name and category. |
| 2 | Configure ability information. | Configure information such as ability description and icons displayed to users. |
| 3 | Add an intent. | Intents of card abilities are classified into user intents, event intents, and resident intents. l User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather. l Event intents: event notifications that you sent to HUAWEI Ability Gallery. When receiving an event intent, HUAWEI Ability Gallery checks whether the event name matches the configured one. If so, the event-related card is displayed to the user when he/she accesses Smart Service. l Resident intents: If a card is defined as a resident intent and a user subscribes to the ability, the card will exist in HUAWEI Assistant TODAY until being covered by another card. |
| 4 | Add a fulfillment. | Configure fulfillments and select a custom card. Configure service links. |
| 5 | (Optional) Configure account authorization. | Account authorization is configured only for event intents, and is used for pushing events to Huawei users. |
| 6 | (Optional) Configure content data synchronization. | After you configure content data synchronization, HUAWEI Ability Gallery starts a timer to periodically obtain and save data from your server. |

#### **3. Configuration Example**

1. Create an ability.
  (1) Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), go to **Console** >**HUAWEI Ability Gallery**, and select the corresponding site.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.03030016744997957309910171752056:50001231000000:2800:DB6167C543EA8495F4B0FEC2D29F4C969B343A6B1D47E1FC92E59FB2D5868D75.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.47245519157357090420820178701351:50001231000000:2800:DB3F1208165D7BF8D037822202383C42FFF6CA11A7C5471BBEF61AABFA31885B.png?needInitFileName=true?needInitFileName=true)
  If you want to use different servers for provision of service when configuring an ability, you can configure different server addresses for different sites.
  In addition, you still need to consider the compliance with relevant laws and policies when selecting a country/region or site for service distribution and a regional operations center for service review. Services must comply with the review standards of the local region, including but not limited to the laws and regulations of the country where the services are distributed.
  (3) Sign the *Huawei Ability Gallery Service Agreement*.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.88768054340686888818487363796325:50001231000000:2800:8BA6AB4E993B9F46DB4BCB331C13EADB447F5280C46EE60D7759F26D1ABAE184.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.52667919202923119802879204903610:50001231000000:2800:6B4AED568194C6271BC1056B5480AAEEF5AD6823DB5A1BB7C5FC699C50FBB15A.png?needInitFileName=true?needInitFileName=true)
  (4) Click **Agreements and questionnaire** to view signed agreements and fill in the cyber security and privacy protection due diligence questionnaire.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.63520288543364286089537936962570:50001231000000:2800:674FEA5DF058CBAD29A80E3FED2E2988613F492FE37703C0310251DA3142EFC9.png?needInitFileName=true?needInitFileName=true)
  Steps for submitting the cyber security and privacy protection due diligence questionnaire:
  a. Click **Cyber Security and Privacy Protection Due Diligence Questionnaire**.
  b. Fill in the questionnaire. If you need instructions, download the questionnaire and check the instructions in it.
  You can download the questionnaire and fill it in offline or click **Fill in the questionnaire** to fill it in online.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.71864682375523321187615180319432:50001231000000:2800:D76B41F71DE52739AECD594C0A06826628E15F929CCA0DF5AE2A298F4C801436.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.80371864448423388653644870516896:50001231000000:2800:6F8A1F85F81539025454DFC53EB2DF28059DF5C3299EC84B539420234BF45EDD.png?needInitFileName=true?needInitFileName=true)
  For details about how to fill the questionnaire, please refer to the guide in the *Cyber Security and Privacy Protection Due Diligence Questionnaire*, which you can download as shown in the figure below.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.25051410695120416109622497726586:50001231000000:2800:7D745E39FE00F9E66D944268430B8618F745547AFAE2E8E5B0600C4F75830FD7.png?needInitFileName=true?needInitFileName=true)
  c. Submit the questionnaire.
  If you fill in the questionnaire offline, click **Upload scanned copy** and click **Submit**.
  If you fill in the questionnaire online, click **Submit**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.44933438447446188111603848148849:50001231000000:2800:9134EB732B6BB6041BFEBB2144DE48E84301A7497EC0E43634DAF47B5A7C98D3.png?needInitFileName=true?needInitFileName=true)
  d. Go to **Ability information**> **Review results**> **Security****and privacy** to view detailed review results.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162842.99223831634254972941182468008265:50001231000000:2800:538FE148A442A6545600F1AD8E2FE5B41DE4F064196CA3BC96259671CEC743AF.png?needInitFileName=true?needInitFileName=true)
  (5) Return to the home page and click **Create ability**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.62835138451739568303474324451645:50001231000000:2800:DDA494891EA4281182CB2B6505A49C1CDC0DE312A176681DD99B5AB6F0736663.png?needInitFileName=true?needInitFileName=true)
  (6) Select a custom model to create an ability. Enter the ability name, select an ability category and the default language, and click **Create**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.15334440870396073010076339004376:50001231000000:2800:CE9B5AE6033D9DF8336CC232FBFCB1D790399487A72BAF7938B9FA99D5324E5B.png?needInitFileName=true?needInitFileName=true)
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.14013835192371362009365631688794:50001231000000:2800:CEEAA12064BEAD3BCFBC3A263008918D3A87B62587C93B065159C6514B3F8C17.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Ability name | The name you specified when creating an ability is automatically filled in here, which reflects ability content and is different from the app name. |
  | EventTokenID | ID of the event to be pushed, which is used for authentication during event triggering and account linking. The value of **EventTokenID** can be an app ID. |
  | Version | Ability version, which is defined by you. |
  | Description | Ability version description, including version updates and modifications. If version upgrades are involved, enter changes in different versions. |
  | Age rating | Age range of users to which the ability is available. |
  (2) Select release countries or regions. Select countries or regions where the ability is to be released.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.77598256045828260405897331602591:50001231000000:2800:FE15A0EF51E0F2E8DD2AC9A1571F30F4B9F9EAA8F1946837516664559180D673.png?needInitFileName=true?needInitFileName=true)
  (3) Enter ability display information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.77137681750194195456886217821633:50001231000000:2800:53549407B0323DB36A5EB268204E62F805341F83CAEF81A80156BA377C51C829.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Import | Ability display information can be imported in batches. You can download the batch import template and enter the ability display information in multiple languages in the template. Depending on the language set for the website, Chinese or English Excel template will be downloaded. The content supports 79 languages. The English version needs to be submitted for translation. |
  | Language | The language you specified when creating an ability is automatically filled in here. |
  | Ability name | The name you specified when creating an ability is automatically filled in here. The name is displayed to users. |
  | Other names | Other names of the ability, which are used to trigger the ability by voice command. Other names for the ability which users can say in order to trigger it by voice command. For example, you can add HUAWEI Movies as an alternative name for HUAWEI Video Movies. Up to 10 different names can be added for an ability in each language. |
  | Short description | One-sentence description of the ability to help users understand what it does. |
  | Full description | Detailed description of an ability, including the detailed function description and usage instructions (including the ability entry and triggering mode). |
  | Developer name | The developer name will be displayed in the card promotion area. If you are an enterprise user, you are required to use the official name of your company. |
  | Small icon/Large icon | Ability icons to be displayed in the ability list. The small icon is mandatory. The large icon is mandatory in the link fulfillment scenario. Icon requirements: square corners and opaque background. The dimension of the small icon is 72 x 72 px, and that of the large icon is 160 x 160 px. PNG, JPG, and JPEG formats are supported. |
  | Preview images | Images for an ability, which will be displayed on the ability details page in HUAWEI Assistant TODAY. Dimension: 1080 x 1920 px Format: PNG, JPG, or JPEG Quantity: 3 The template of [Preview Images Design.zip](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20201021143431.76487053122382209890476653090614:50511124060545:2800:8449AC4702A75256F78675BFD15BAD4E426B5216914AE57A58E0F1BA04803801.zip?needInitFileName=true) |
3. Add an intent.
  Intents of card abilities are classified into user intents, event intents, and resident intents. At least one of them must be configured.
  1. User intents: goals or tasks that users want to achieve, such as taking a taxi and querying the weather. If your user's intent matches the intent you configure here, HUAWEI Ability Gallery will provide the user with the required ability.
  (1) Click **Add user intent**. The configuration page is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.81597589384273473104235130522233:50001231000000:2800:859BB828B2EAE0AD9B3E62274F2E6BC4DA7326447C7FD3B5F7F1D20C48ACF54E.png?needInitFileName=true?needInitFileName=true)
  (2) Enter the basic information, trigger mode, and fulfillment of the user intent.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.46298547903649848217975596521525:50001231000000:2800:6BC1D6E1C4B5CE930E34F68536C88AF71E5CB7F840F59655DBB4AD26C866F0CB.png?needInitFileName=true?needInitFileName=true)
  Basic information
  | Parameter | Description |
  | --- | --- |
  | ID | The intent ID is sent to the corresponding ability through an ability request, and the ability responds based on the intent ID. The ID can contain only letters, digits, underscores (_), and dots (.), and must be unique under an ability. |
  | Intent | The intent name facilitates intent management and is used only for operations review and intent recognition. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Category | The intent category is related to the ability category selected during ability creation. |
  Trigger modes
  | Parameter | Description |
  | --- | --- |
  | Image recognition | Used in scenarios where image recognition is required. The ability is triggered when users express intents by taking photos or recognizing images on the screen. For example, a user takes a photo of a flower for the purpose of recognizing what type of flower it is. In this trigger mode, select **Have CV capacity** if you are able to provide the computer vision capability. |
  | Keyword | Used in scenarios where search is required. The ability is triggered when users express intents by searching for keywords. For example, a user searches for the keyword encyclopedia. Note: Use commas (,) to separate keywords. |
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162843.96059583277568981376726899570828:50001231000000:2800:AC437F7AE810F89783E59C8872E5E73229628D0ED7BFB30C142970C94B993A28.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Keyword | Keywords can be configured in multiple languages. The languages that can be selected are the same as those supported for presentation information. When a user changes a language for ability presentation information, the keyword information in that language needs to be changed accordingly, and the system checks whether keywords are configured for at least one language. |
  Intent fulfillments
  | Parameter | Description |
  | --- | --- |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Custom card**, you can use the Huawei IDE tool to develop a card, define the data processing and display logic, and upload the card. The ability is displayed as a card. |
  | New fulfillment/Associate existing fulfillment | Click**Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  2. Event intents: event notifications that you sent to HUAWEI Ability Gallery. When receiving an event, HUAWEI Ability Gallery checks whether the event matches that already configured. For details, please refer to [Interaction Model Design for Card Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-0000001225604792#EN-US_TOPIC_0000001225604792__p8060118).
  Events fall into two categories: custom events and preset events.
  (1) Click
  Add event intent
  . The configuration page is displayed.
  - Custom event
    ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.12034016916425874651597310149360:50001231000000:2800:FFDD907F333A3E9408D2BB6B5A9E38C2C72925169B508A6AB0F33B606449A668.png?needInitFileName=true?needInitFileName=true)
    | Parameter | Description |
    | --- | --- |
    | Type | **User reminder**: Remind users of their service changes (for example, flight take-off reminder). **Service entry**: Provide an entry for specified users to enjoy a service they want, for example, the entry of buying airline tickets. **Content recommendation**: Recommend ability-related content to users, for example, recommendation of cheap airline tickets. For details, please refer to [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
    | Event | Unique name of a pushed event under an associated app (or app ID). |
    | Description | Event push scenario and usage. |
    | Push to specified users | If you select **Yes**, you need to link accounts. For details, please refer to step 5. If account linking is not required, select **No**. |
    | Duration | Duration in which an event card will stay visible on the screen, which is calculated from the event start time. The event start time is carried in the event notification. If it is not carried in the notification, the stay duration is calculated immediately after the notification is received. |
    | Type | Select **Custom card**. |
    | Add\Associate fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  - Preset event
    ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.14688630126628519369869325086140:50001231000000:2800:4D5D84A506F843A598A4DED5337E92160DEA69768D8D65DD2D5FDF153CCD4EE0.png?needInitFileName=true?needInitFileName=true)
    | Parameter | Description |
    | --- | --- |
    | Type | **Account linking guide**: If an ability requires account linking and a user subscribes to the ability but does not link accounts, an event of this type will be pushed from your server to instruct the user to link accounts. **Service setting**: For an ability that is available only after user information is set, after a user subscribes the ability and link accounts, an event of this type will be pushed from your server to instruct the user to set personal information. For example, express delivery abilities require users to set phone numbers. This event is not required if an ability can be used without user information set in advance. **Service introduction**: After a user subscribes to an ability, link accounts (if necessary), and sets personal information (if necessary), an event of this type will be pushed from your server to introduce the ability content to the user. For details, please refer to[Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118). |
    | Event | Unique name of a pushed event under an associated app (or app ID). |
    | Description | Event push scenario and usage. |
    | Push to specified users | This parameter is not displayed for account linking events and ability setting events. The default value is Yes. Ability introduction event: If you select Yes, you need to link accounts. For details, please refer to step 5. If account linking is not required, select No. |
    | Duration | The duration cannot be changed for preset events. The default value is 336 hours. |
    | Type | Select **Custom card**. |
    | New fulfillment/Associate existing fulfillment | Click **Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
  3. Resident intent: Resident intent cards can be displayed in HUAWEI Assistant TODAY. If you need a resident intent card, just creat it, with no need to push events. The card will be always available in HUAWEI Assistant TODAY. It is able to redirect users to your ability or recommend content to users, such as popular recipes and hotels.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.04511592125288533709266346444889:50001231000000:2800:13C5A00AD469672EF02DD265DB93848784CE3C132C4E1821496B689677800605.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Intent | The intent name facilitates intent management. The intent name must be unique under an ability and is carried during fulfillment configuration. |
  | Type | By configuring intent fulfillments, you can associate intents with your ability. If you select **Custom card**, the ability is displayed as a resident card. |
  | New fulfillment/Associate existing fulfillment | Click**Configure** to configure a new fulfillment. You can also click **Associate existing fulfillment** to associate an existing fulfillment. |
4. Add a fulfillment.
  (1) Click **Add**.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.00885977484668556800892973665847:50001231000000:2800:3D07E561048F6608EDD9383B90FBA149EFCA988CE6156F70CCFCF89082696C04.png?needInitFileName=true?needInitFileName=true)
  (2) Configure basic information and setting mode.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.52312614827980024305485036583909:50001231000000:2800:71DA94D2DCE84B26ED03ED8ACA057AFCCB32C4F2946D881AC3BBE2EE068392A0.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Name | The name is used for fulfillment management. No setting restrictions are specified and the name cannot be empty. |
  | Type | Select**Custom card**. |
  | Supported devices | Select devices to which your ability is applicable. Different devices have different requirements on the card size or landing page. The options are **Mobile phone/Tablet**, **Smart screen**, and **Head unit**. |
  | Setting mode | If you create an ability for the first time, upload the card package. The package size cannot exceed 2 MB. Under the same ability, only one card package can be uploaded for or associated with a device. If an ability has been created on the platform and a card package has been uploaded to AppGallery: a. You can upload a card package again from the local host. If you want to upload the card package later, you must upload it from the local host. b. Select a card package associated with an app on AppGallery. Ensure that your card package is approved and released on AppGallery. Otherwise, the subsequent service test and release phases cannot be proceeded. |
  (3) Configure ability redirection information.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.64782111616162936230655904627450:50001231000000:2800:8D3AD9DD0B9AAAB4303A3B350AB8B4C8AC2AAEF306108ED364EFBBDDB51BE1CB.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Link to app | This configuration is used for the **Go to service** function in HUAWEI Assistant TODAY. If you need to jump to an app, toggle on the button. |
  | Link URL | Enter the link URL. |
  | App package | Enter an app package name, for example,**com.company.module**. |
  | Min. app version supported | Enter an integer ranging from 1 to 999999999. If the configuration is incorrect, the redirection may fail. How to obtain: Check the **versionCode** field in the **AndroidManfest.xml**file. |
  | Link to quick app | To jump to a quick app, toggle on the button. |
  | Link URL | Enter the link URL. |
  | RPK package | Enter an RPK package name, for example, **com.company.module**. |
  | Min. RPK version supported | Enter an integer ranging from 1 to 999999999. If the configuration is incorrect, the redirection may fail. How to Obtain: Check the **versionCode** field in the **manifest.json** file. |
  | Min. version of quick app engine | Enter the supported minimum version of Huawei Quick App Loader, which is an integer ranging from 1 to 999999999. |
  | Link to HTML5 page | To jump to an HTML5 page, toggle on the button. |
  | Link URL | Enter the link URL. |
  (4) Select a card.
  | Parameter | Description |
  | --- | --- |
  | Card | Select a card from your card package. When the fulfillment is associated with an intent, the card will be used to fulfill the intent. |
5. Configure account authorization.
  **Huawei authorizes developer**
  You can link your account to HUAWEI IDs so that you can push event notifications to Huawei users.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.86531276417490097086896894302035:50001231000000:2800:BB989A76E382FAEC0764CE7101289206CD5F335AF202EF2C50FE77B5167C6D84.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Sign-in mode | **Quick app sign-in**: This mode is used only to maintain quick apps and apps that have been bound to cards and brought online. **Custom sign-in**: This sign-in mode is recommended. |
  | Quick app sign-in | In this mode, you need to enter the sign-in address. |
  | Custom sign-in | **Instruction receiving URL**: used by HUAWEI Ability Gallery to synchronize Huawei user information to your server. After processing the information, your server needs to return a URL for the user to sign in to your ability. |
  | **Access key**: used for accessing the instruction receiving URL. |  |
  | **Secret key**: used for accessing the instruction receiving URL. |  |
6. (Optional) Configure content data synchronization.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162844.62933060289514763451800863115776:50001231000000:2800:DAFF26490D3CFEDFE627DA4816998E713C52F4D871CA44B44971DFAFC4425A8D.png?needInitFileName=true?needInitFileName=true)
  HUAWEI Ability Gallery periodically obtains and saves specified data from your server, so that the data can be used to provide abilities for users. This greatly reduces the frequency of accessing your server, and shortens the service request delay to some degree.
  | Parameter | Description |
  | --- | --- |
  | Access key | Access key of the content synchronization URL. This parameter is optional. |
  | Secret key | Secret key of the content synchronization URL. This parameter is optional. |
  | Url | Select an API type and enter the content synchronization URL. |
