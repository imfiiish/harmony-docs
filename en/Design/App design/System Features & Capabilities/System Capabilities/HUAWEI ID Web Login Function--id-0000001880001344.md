---
title: "HUAWEI ID Web Login Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/id-0000001880001344
fileName: id-0000001880001344
lang: en
section: "Design > App design > System Features & Capabilities > System Capabilities"
updated: "2026-01-27 09:43:04"
---
# HUAWEI ID Web Login Function

Design the HUAWEI ID login experience complying with the design specifications to help users log in to all applications in the HarmonyOS ecosystem using existing HUAWEI IDs. The following benefits are provided for the design that complies with the specifications:

**(1) Easy to use:**

The key information and operations on the login page are highlighted, which reduces the understanding cost of users.

**(2) Consistent experience:**

You must provide consistent and familiar login experience across multiple applications and devices.

**(3) Developer-friendly:**

**1. Customizable items**: When using the login button provided by HUAWEI ID, you can adjust the size, rounded corners, and position of the button.

**2. Selectable login components:** Two login types are provided for HUAWEI ID. You can call the proper login component as required.

#### Overview

#### Usage Principles

**Comply with the following rules when using a HUAWEI ID for login:**

**(1) It is recommended that users be required to log in only when logins are valuable.**

Allow users to have sufficient time and opportunities to experience the application before deciding whether to register with or log in to the application. It is prohibited to force users to register with or log in to the HarmonyOS applications before they start to understand basic functions of these applications. For an application involving the specific industry with national requirements, it can be used only after registration or login.

**(2) Users should have the right to reject login.**

When a HarmonyOS application calls the account login function, the application must provide a clear cancel or reject button. It is not allowed to force users to log in to the application. If a user refuses to log in, the user can be prompted to log in again after showing the intention to authorize the HarmonyOS application.

**(3) The login with HUAWEI ID function must be displayed as the first option on the login page.**

#### Introduction to Login Components

**HUAWEI ID provides two login components.**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.41673248124650844828786803646231:50001231000000:2800:5FF0F5B81F2B62F6BFDDD5B7DB194D8A5F658273D0C1D46767A763CFB42AF443.png)

#### HUAWEI ID Instant Login Button

To customize the login page of an application, you can use the **HUAWEI ID instant login** button provided by HUAWEI ID for user login.

#### Login Experience Process

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174255.43041104822985583789376234768180:50001231000000:2800:1FA7F5976359FCD12B1CACA7E3F14602EE07DBC8F9BD5F771285E08EF45105BF.png)

#### Usage Specifications

When the **HUAWEI ID instant login** button is called, the page must contain the following mandatory items. You are advised to use the login page layout shown in the figure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174255.89763955499870790747702941289094:50001231000000:2800:1D8D7FAF4F02A757F8175BDF0F78262E901BB8D3B55A911D738606F3FB0268D5.png)

**Application icon/Brand logo**

(1) Application icon: Application icons or logos can be used to strengthen brand recognition.

**Content area:**

(2) [Mandatory] Anonymous user mobile number: It is transferred by the developer and obtained from the HUAWEI ID-associated information.

(3) [Mandatory] Mobile number bound to HUAWEI ID: It is transferred by the developer. The value is a fixed string and cannot be changed.

**Operation area:**

(4) [Mandatory] **HUAWEI ID instant login**: The button must be the first login option. Use the buttons provided by HUAWEI ID. (For details, see [Visual Specifications](#section5247732132316) in the next section.) The selected button color should have a certain contrast with the background color of the interface.

(5) Other login buttons: If you want to add buttons of other login methods, place them under the **HUAWEI ID instant login** button.

(6) [Mandatory] Privacy statement and user agreement: [HUAWEI ID User Authentication Agreement](https://privacy.consumer.huawei.com/legal/id/authentication-terms.htm?code=CN&language=en-US) must be displayed. Other agreements can be displayed as required, with the option for users to view the details.

#### Visual Specifications

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174256.05813244818346884296022098506098:50001231000000:2800:B4E95F0EE3F7860E2078A649CB3B196A12861ABF7ED66A9A2B11CEB7040BA82D.png)

(1) **Items that cannot be customized:**

**A. Text:** **HUAWEI ID instant login** must be clearly displayed.

**B. Button layout:** The text in the button is centered.

(2) **Customizable items:**

**A. Font weight:** configurable.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174256.78518828331221040701235677236717:50001231000000:2800:C906AC06A45764CE820FB93CE550C2280B2C76B6159AABB870B5BDB5D2F1E8E2.png)

**B. Text font:** configurable. (The default font is the same as the system font.)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174256.68673621554937164668221577713068:50001231000000:2800:B8B5A559492D2E100D7C81DF7CDC1AB97CC23747C40C8DA1438134CF487E438A.png)

**C. Rounded corner of the button**: configurable. Rounded corners are used by default for phones, tablets, and PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174256.88035605723837806441289772613688:50001231000000:2800:EBFD9F8064D7EED270E88EECD418E4ADD35661944EDDB0970610FDA4463EE042.png)

**D. Button height and font size:** The button height ranges from 28 vp to 60 vp. The font size is 30% to 50% of the button height (rounded off to an integer) and should be within the range of 12 fp to 30 fp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174257.17358637436885157410390748898009:50001231000000:2800:0817CE44871F9A0871ED3A8620F6BA4D8E8EC0FE96FFF580F3F6F77CDB4452DE.png)

**E. Button width:** The minimum value is 150 vp. Ensure that the distance between the text and the safe margin of the button is at least 16 vp, and that the text can be completely displayed without being truncated.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174257.48311929592719444098074002133148:50001231000000:2800:F218062AFF7511D3164AE75925B38F7682240270D25D39961A91D85B39FA95A8.png)

**F. Safe spacing between a button and the screen edges:** The minimum value is 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174257.69985701794936493765516752455100:50001231000000:2800:1EE6BFC4C23B09BEDF97AACC2083B941A9521311BF71D909E9B29E5F4ADBF8D4.png)

**G. Button style:** Adjust the button style based on the application requirements.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174257.27556489122720780693989953630654:50001231000000:2800:4F94AF8CCC9971F83AD9A53FAC88CFA6D5C346478AF5AE4B1D99E17DADBA969C.png)

#### Log in with HUAWEI ID Button

To customize the login page of an application, you can use the **Log in with HUAWEI ID** button provided by HUAWEI ID for user login.

#### Login Experience Process

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174257.35373490619479972750011454975512:50001231000000:2800:DA3949CC6BE81E32E2A7C9E667100A37F39814EAA50D2F2C25559B570666F3F6.png)

#### Usage Specifications

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174258.23914039439418724264224807209901:50001231000000:2800:41CF2A742A44C6F7F5AC41E90CA04E53C950FF8ABCD319F922D924E04FED5609.png)

(1) **Only the following styles provided by HUAWEI ID are available:**

Buttons with text, buttons with logo and text, and buttons with logo.

(2) **The Log in with HUAWEI ID button must be placed as the first option on the third-party account login page.**

If an application also integrates other third-party accounts (not the application account), the **Log in with HUAWEI ID** button must be placed at the top of all third-party account login buttons to prevent the **Log in with HUAWEI ID** button from being scrolled or hidden.

(3) **The selected button color should have a certain contrast with the background color of the interface.**

(4) **Ensure that the UI layout is appropriate.**

When there are multiple login buttons on a page, you can adjust the size, rounded corners, and positions of the buttons to ensure the consistency and aesthetics of the page layout.

#### Visual Specifications

To customize the login page of an application, you can directly call the **Log in with HUAWEI ID** button from multiple login button styles provided by HUAWEI ID and **enjoy the following benefits**:

- The button content is in an ideal proportion when you change the style.
- Buttons can automatically adapt to the dark mode.
- The button style complies with Huawei specifications.

If the login page of an application requires a custom style, you can customize the **Log in with HUAWEI ID** button based on the following specifications.

Three styles are provided for the login button: **buttons with text, buttons with logo and text, and buttons with logo.**

**Style 1: text-only buttons**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174258.40505258086338077021551449391375:50001231000000:2800:CE4C3C8A452C82383BE5621CE3633ECB99C2AB9E08AAF9C3E7CC7A0106A607AD.png)

(1) **Items that cannot be customized:**

**A. Text:** **Log in with HUAWEI ID** must be clearly displayed and cannot be modified.

**B. Button layout:** The text in the button is centered.

(2) **Customizable items:**

**A. Font weight:** configurable.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.43685838789523289037590166552864:50001231000000:2800:FA377ADC4A049149A0A6E0B1F756115DBF069C94FE7264F144220BF030FCB995.png)

**B. Text font:** configurable. (The default font is the same as the system font.)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.86394014357351940744971301461993:50001231000000:2800:A5D56A658B8F104FD8BC795B66B4111B9F135C6C999B2C070595395C32088D24.png)

**C. Rounded corner of the button**: configurable. Rounded corners are used by default for phones, tablets, and PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.87469219629767062784624301243185:50001231000000:2800:890AFBE199C84110B83597A8C9FEBC5D797C8CEA78582438A45148B408970EB0.png)

**D. Button height and font size:** The button height ranges from 28 vp to 60 vp. The font size is 30% to 50% of the button height (rounded off to an integer) and should be within the range of 12 fp to 30 fp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.91895207492411335059052519810713:50001231000000:2800:0ED31485160F29B6B61FD98422E2937B03BC45598BAF36D43E9A6105D2AA6049.png)

**E. Button width:** The minimum value is 150 vp. Ensure that the distance between the text and the safe margin of the button is at least 16 vp, and that the text can be completely displayed without being truncated.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.37766312014603978149558836453390:50001231000000:2800:390161ABA61352080CC7853FE7A74D614C7D9F8D01AD345B89979D0E481FD293.png)

**F. Safe spacing between a button and the screen edges:** The minimum value is 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174259.26091952908758155165201213647060:50001231000000:2800:28E1EF1283502A2DDA347881BDAE0A398B786518BBC7BA3BD98D6D0539FBE834.png)

**G. Button style:** Adjust the button style based on the application requirements.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.28726205175930390079871510942199:50001231000000:2800:385F1179E8771F67993941682560978CFC06143002AE173158473DB717B1BB52.png)

**H. Large font rules**

The text can be zoomed in to a maximum of 3.2 times, and the rounded corners of buttons remain unchanged.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.68643429030783922026357922401019:50001231000000:2800:4C3B32D7F5D4EE707525B522CF01477984B233A512215A735A682188709D4312.png)

Default layout specifications.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.32714638174630051795467775194359:50001231000000:2800:349F1A1A8CD3098859DDC9236EBDF4DBAE37D07FCADB9F406B540DEAB2F862A8.png)

Long line break rule.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.50685976131632844728326075460528:50001231000000:2800:B7F6A0D92502D70823DE1F78FEB5629D1E64A6D2374E5DD3F510C35D0A12D0DE.png)

**I. Multi-language rules**

Bidirectional and mirroring principles

The writing direction of languages such as Arabic, Persian, Urdu, and Hebrew is from right to left, which is opposite to the writing direction of mainstream languages (such as English) in the world. Due to the influence of the writing direction, the perception of the left and right logic of users speaking right-to-left (RTL) languages such as Arabic is completely opposite to that of users speaking left-to-right (LTR) languages such as English. For example, users are accustomed to using the right side as the start and the left side as the end. To support RTL languages and provide the user-friendly design for users speaking RTL languages, the application needs to meet the special requirements of the RTL in interactive elements such as text, interface layout, gesture operations, animations, and icons during localization in addition to common translation and regional feature adaptation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.91860952251610463789965802218673:50001231000000:2800:97C955EE80D96D02B4E270D9C9C7AE15E84E7398547F082A7378DDD343056508.png)

**Style 2: buttons with logo and text**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.98210492799483149197032272686718:50001231000000:2800:939326B3D940B1FCCD672B9A10B1ED4D5A78818EF64116F9E9E0B281622424B4.png)

For illustrations with logos, see [Design Resources - Log in with HUAWEI ID](https://developer.huawei.com/consumer/en/design/resource/#section-2). Do not create custom HUAWEI logos. When creating a custom **Log in with HUAWEI ID** button, **comply with the following specifications**:

(1) Do not crop the HUAWEI logo.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174300.08041521377918952056222885956376:50001231000000:2800:34FE28CAF931DDEB3FA7E37D2CE4B213C7D31C49B6B92AC6D3E8243D6DA308E0.png)

(2) Match the height of the logo with the height of the button.

(3) Do not add vertical paddings.

**The login button must comply with the following specifications:**

(1) **Items that cannot be customized:**

**A. Text:** **Log in with HUAWEI ID** cannot be modified.

**B. Font weight:** bold (Medium).

**C. Text font:** The system font is used by default.

**D. Logo size:** It is related to the font size (f) of the button text. The logo size is 1.5 × f (rounded off to an integer).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.10312481590961143344683130188120:50001231000000:2800:4FA28F7962D82C29C9D79B171CECEC354CB7DE18AE9ABC696782AA91DAEAC09C.png)

**E. Button layout:** The content area is displayed in the middle of the button.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.24303528814807405858408861698718:50001231000000:2800:9B0A805A6CDE9422A8372F35744E21759A4DE09C39F09488344F068F36320DAC.png)

**F. Button color:** Only the fixed color combinations provided by HUAWEI ID can be used.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.01790145690553831047430713851963:50001231000000:2800:91BD2B64770A9B1E8C0BE809D471F5FC372B80CDBCFB40A0DC5697D16722022B.png)

**G. Button polymorphism:** Set button polymorphism based on the following rules. When the button is in loading state, the icon color is the same as the text color (Huawei red is used as an example).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.81776149917698261810846683828349:50001231000000:2800:A5F7FEE008AAA3E889105A2401C1C82D1BF34595A0F16EF7189538A545A25D81.png)

(2) **Customizable items:**

**A. Rounded corner of the button**: configurable. Rounded corners are used by default for phones, tablets, and PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.15039057018389497860283752830038:50001231000000:2800:26009524531DEC0899390CA60B7FBAA9DD3EDF37D0E64386C7777623B38C3CC7.png)

**B. Button height and font size:** The button height ranges from 28 vp to 60 vp. The font size is 30% to 50% of the button height (rounded off to an integer) and should be within the range of 12 fp to 30 fp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.90718011727050753933164970496224:50001231000000:2800:08CE2577EEE6DBFA4A325211BE806052B1400FEA0A01A9D01069DAC52E2BF509.png)

**C. Button width:** The minimum value is 150 vp. Ensure that the distance between the text and the safe margin of the button is at least 16 vp, and that the text can be completely displayed without being truncated.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174301.42718949556648662671033988863336:50001231000000:2800:5DEB67EA60092D93271CD6B299B3AD091CD8EBA8B84263A4E76375439A114203.png)

**D. Distance between the logo and the text:** The value ranges from 4 vp to 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.34595901668040031338264209404554:50001231000000:2800:1BE716E4EEF69842C09C87EF452A33C285D438CE355523828BF3D166FFCFE25D.png)

**E. Safe spacing between a button and the screen edges:** The minimum value is 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.80079311059293034423389760126089:50001231000000:2800:7A37FC423771105B7B57B63D741BBCD1F6DA7BA11379E462B50D7F4B34288821.png)

**F. Large font rules**

The text can be zoomed in to a maximum of 3.2 times. The logo does not scale with the font size, and the rounded corners of buttons remain unchanged.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.73225860443281005670521385140245:50001231000000:2800:7114C100F9A5B72DAD3D81154E0CBA2A92C5941F5B9D0FED63F8BF849A5C8B73.png)

Default layout specifications.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.10177021914792378466423969693921:50001231000000:2800:0B1C096EE1C4896F87164CB388EBE86C39D0D10277A340A142DE97EF121C7744.png)

Long line break rule.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.87857155518246526929843548777338:50001231000000:2800:56D26E0046BBD2A338D5DDD853583AAE21DA1CC55F633ADC51A831DF3DEDA8B5.png)

**G. Multi-language rules**

Bidirectional and mirroring principles

The writing direction of languages such as Arabic, Persian, Urdu, and Hebrew is from right to left, which is opposite to the writing direction of mainstream languages (such as English) in the world. Due to the influence of the writing direction, the perception of the left and right logic of users speaking RTL languages such as Arabic is completely opposite to that of users speaking LTR languages such as English. For example, users are accustomed to using the right side as the start and the left side as the end. To support RTL languages and provide the user-friendly design for users speaking RTL languages, the application needs to meet the special requirements of the RTL in interactive elements such as text, interface layout, gesture operations, animations, and icons during localization in addition to common translation and regional feature adaptation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.82153341403899417853006829587135:50001231000000:2800:085F73FDE2F36624DA8706FDBEBA7569A5F78BAF7A71B926B2E0A5AE481632B9.png)

**Style 3: logo-only buttons**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174302.15638093582844207824000929232098:50001231000000:2800:B2E76C5A01C2C5F999F5C75F08A9FD727ED0DC84D7A01FFEEB88D10FD4F5E7A9.png)

For illustrations with logos, see [Design Resources - Log in with HUAWEI ID](https://developer.huawei.com/consumer/en/design/resource/#section-2). Do not create custom HUAWEI logos. When creating a custom **Log in with HUAWEI ID** button, **comply with the following specifications**:

(1) Do not use the HUAWEI logo alone as a button.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.37866231795057443827736054550684:50001231000000:2800:F46037895841F105080FA2089A014419B638A85AC20CF5F8E18348D5E3AA7A78.png)

(2) Do not crop the HUAWEI logo.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.48645127349376117836103469562213:50001231000000:2800:FAACB0ADC43CBBC11EADA4DF42B2AA2417449A2E0A8BFC25C0C97B0B87927C56.png)

(3) Match the height of the logo with the height of the button.

(4) Do not add vertical paddings.

**The login button must comply with the following specifications:**

(1) **Items that cannot be customized:**

**A. Button layout:** The HUAWEI logo is displayed in the middle of the button.

**B. Button aspect ratio:** The fixed aspect ratio of a button with logo is 1:1.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.15902227811165242955859161914687:50001231000000:2800:BA0F7D2FD687F328CD4E6609E6DE3BD39699FFBED14225ACAD7F80EF16C43B8E.png)

**C. Button color:** Only the fixed color combinations provided by HUAWEI ID can be used.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.50886186241489569421339303556956:50001231000000:2800:01C1B6CF96ECD2E7597C82E9563E125ED3E46001470F020BE3F6531F3DC4080D.png)

**D. Button polymorphism:** Set button polymorphism based on the following rules (Huawei red is used as an example).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.85060175499801431526967094717800:50001231000000:2800:B295F4561E9365C239ED6FE43E8611EBA5BFB32CC5CD681A9D90EAAF344A03B4.png)

(2) **Customizable items:**

**A. Logo size:** The logo height is 40% to 64% (rounded off to an integer) of the button height. The minimum size is 16 vp × 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.45286406720686041613923010010868:50001231000000:2800:AF9BA93332FB2A3E58B8E465799FB2BD17AA20D73A0C5B1AB6FE26EF5AB5E3F6.png)

**B. Rounded corner of the button**: configurable. Rounded corners are used by default for phones, tablets, and PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174303.41309263116089808165232677526406:50001231000000:2800:B9C2635BDD79719631400667D0591FB8313A5A95232F972279C860F311A77C55.png)

**C. Button height:** The value ranges from 28 vp to 60 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174304.48793693775320854793223662671685:50001231000000:2800:407F150179321FD337216E439F9259E5170C49708D3D45BA120DFB11BF0E807A.png)

**D. Safe spacing between a button and the screen edges:** The minimum value is 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174304.45200512806258547306685517006692:50001231000000:2800:12C2A9D033554775DCBC53FAFC579C8E7E0683F57C878B570E261CB4B2B0162F.png)
