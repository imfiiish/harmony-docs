---
title: "Test Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/test-guide-0000001269884937
fileName: test-guide-0000001269884937
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide > Content Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Test Guide

Before releasing a content ability, test its functions and content and make sure that all of them pass the test.

#### **1. Preparations**

- Complete the ability configuration in HUAWEI Ability Gallery. Download the HUAWEI Ability test tool from HUAWEI AppGallery and install it on your Huawei phone.
- l Install the native app or quick app to which your ability redirects on your phone.
- The HUAWEI Ability test tool supports ability testing in dark mode. To test an ability in this mode, you need to enable the phone's dark mode. Only Huawei phones running EMUI 10.0 or later supports the dark mode.
  Go to **Settings**> **Display & brightness** and enable **Dark mode**.
- If the redirection destination is a quick app, manually import the RPK to the /sdcard/hag_test directory on your phone.

```
C:\Users\HAGTEST>adb shell
HWALP:/ # cd /sdcard/hag_test
HWALP:/sdcard/hag_test # ls -l
total 6
drwxrwx--x 2 root sdcard_rw 3488 2019-02-19 16:37 com.huawei.cloudtwopizza.storm.subwaytips.module
```

```
HWALP:/sdcard/hag_test # cd com.huawei.cloudtwopizza.storm.subwaytips.module/
HWALP:/sdcard/hag_test/com.huawei.cloudtwopizza.storm.subwaytips.module # ls -l
total 336
-rw-rw---- 1 root sdcard_rw 319493 2018-09-03 19:30 com.huawei.cloudtwopizza.storm.subwaytips.module.rpk
-rw-rw---- 1 root sdcard_rw 6925 2019-02-19 16:34 pushCard.js
-rw-rw---- 1 root sdcard_rw 3630 2019-02-19 16:34 subwayremind.js
-rw-rw---- 1 root sdcard_rw 6397 2019-02-19 16:34 transferCard.js
```

#### **2. Procedure**

1. **Prepare for the test.**
  Before the test, ensure that the configured intent has been associated with a fulfillment. Otherwise, the test cannot be performed.
  Association method: Go to **Configure** > **Intent** > **Edit user intent** > **Fulfillment** and select **New fulfillment** or **Associate existing fulfillment**.
  Sign in to HUAWEI Ability Gallery, go to **Test**and click the **Prepare for testing**button to release the ability in test state.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.16551442327643374033241925049265:50001231000000:2800:F426BB9C13F4023431FAB0D47A1BA7017C42C3BC541B61B6658AFE0EC85CC62D.png?needInitFileName=true?needInitFileName=true)
2. **Test an ability.**
  **1. Simulation test**
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.91629178757890976231327036850891:50001231000000:2800:59835FB3B271C26C0F2B25AACC20A14728811528A748B27FB923B9F3DC198908.png?needInitFileName=true?needInitFileName=true)
  (1) Start the HUAWEI Ability test tool and scan the QR code for simulation test. The intent list is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.88272023769194632685470050433404:50001231000000:2800:316EFE80ABBE883CC87817C792F061F1CF06B1AD57A2778353448B4A2E0A6508.png?needInitFileName=true?needInitFileName=true)
  (2) To test whether a user intent ability can be triggered by keywords, perform operations shown in the following figures:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.39817640414712752178668241954508:50001231000000:2800:7780D3DB92BBBC46E8D2A26ECCB5EE974E8F1EA250723DBB495A36E5E44BFE40.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.02595059816022404218567135411956:50001231000000:2800:399EAD355F021E0156C75EE0C02FEED47C14D2EA6CC0541A84B4FA7009AD4FC2.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.07711601360799030831277920907419:50001231000000:2800:CD299A7EB5B37F242F266072E8D1DB708EEABFEDE6BE805281AB37007A183940.png?needInitFileName=true?needInitFileName=true)
  **2. API test**
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.45095794455537420636308811702447:50001231000000:2800:81A81458F93A32F9467C30B495547A62A6B8D7CAEC8E59C55F2B4FDAF20CDC6D.png?needInitFileName=true?needInitFileName=true)
  | Parameter | Description |
  | --- | --- |
  | Session mode | Select **Single-round** or **Multi-round**. |
  | Intent | Select a configured intent from the drop-down list box. |
  | APIKey | Enter an API key. For details, please refer to the schema structure definition in the Content Ability Development Guide. |
  | Utterance | Enter the original voice text for a common user to express an intent, for example, "I want to listen to My Heart Will Go On from Celine Dion." A maximum of 1000 characters are supported. This parameter takes effect only when the **Voice texts** **or** **photos** option is selected under**Personal data permission**. |
3. **Use the HUAWEI Ability test tool to test an ability. If all test items are up to standard described in section 3 Test Items, the ability can be released.**
  **3. Perform a test on a real device.**
  You can conduct a real-device test on an event-triggered ability or a resident intent ability that you want to release in HUAWEI Assistant.
  After releasing the ability in test state on the console, you can view the ability effect on a Huawei phone.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.83938455443211674573286439116413:50001231000000:2800:AE9D94043F77F709E88C0D359E55C60038EC1C59BAAD7126CB8F48791034219D.png?needInitFileName=true?needInitFileName=true)
  **1. Test procedure**
  (1) Sign in on a Huawei phone using your developer account and perform the test.
  Swipe right on your Huawei phone to access HUAWEI Assistant and sign in using the developer account that the ability belongs to on the console of HUAWEI Developers. (Note that you cannot sign in using your personal HUAWEI ID.)
  Find the target ability in **Moments** and subscribe to it.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.88509811961083696586962552929985:50001231000000:2800:964132A8F248C162F90C0EB9DD1584FCDBA7DA4AAB7DB2E0AB9618A4A040A0AF.jpg?needInitFileName=true?needInitFileName=true)
  (2) Go back to HUAWEI Assistant and you can see the effect of the released ability.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162857.75933208257000320711437901409719:50001231000000:2800:302BAD76067AF2B976639740E2B2032A0BFD834EB8DAF3E4E6B7C59A1B371DC4.jpg?needInitFileName=true?needInitFileName=true)
  After the sign-in is successful, use the Huawei phone to test the functions and content. If the results meet the description in the "Test Items for the Event-Triggered Ability" section in**3 Test Items**, the testing is successful.
  **2. Real-device test trustlist**
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162858.11693679508921948139612527788652:50001231000000:2800:C520E4710C82643D0031BA58DC555BDC8BE6CA277FE742C65CC75F61528D8425.png?needInitFileName=true?needInitFileName=true)
  You can add 10 HUAWEI IDs as test users for each ability. The phone number or email address you enter here are only used by HUAWEI Account to obtain the UID of an ID for test purpose and will not be saved by the Huawei server.

#### **3. Test Items**

Use the HUAWEI Ability test tool to test an ability. If all test items are up to standard, the ability can be released.

| Test Type | Test Item | Procedure | Expected Result |
| --- | --- | --- | --- |
| Function | Whether the ability can be triggered as expected | After the QR code scanning is successful, set required parameters, and tap **SEARCH**. | The data structure returned is correct. |
| Performance | Traffic consumption | Use a common check tool to check this item. | No traffic consumption when the screen is turned off. |
| Performance | Response time | Use a common check tool to check this item. | The delay of the developer's API is less than 150 ms, and that of the E2E API is less than 250 ms. |
| Performance | Stability | Use a common check tool to check this item. | The transactions per second (TPS) of the developer's API is greater than 2000, and the API call success rate is greater than 99.99%. |
| Performance | Compatibility | Use a common check tool to check this item. | API compatibility: No compatibility problem is allowed after the release. |
| Performance | Security | Use a common check tool to check this item. | The API must use HTTPS, and support the standard OAuth2.0 or AK/SK authentication mode. |
| For a content ability that is provided through a general category card, you still need to test the following items: |  |  |  |
| Function | Whether you can be redirected to the details page | On the search result page, tap the card or a button on the card. | The details page in the app is displayed. |
| Function | Whether you can directly go back to the search result page | Tap the back button at the bottom of the phone to exit the details page in the app. | You directly go back to the search result page. |
| Function | Whether the content on the details page to which you are redirected matches the ability | On the search result page, tap the card or a button on the card. | The content on the details page that is redirected to matches the ability. |
| Function | Whether page hijacking happens (such as splash ad and app home page) | On the search result page, tap the card or a button on the card. | There is no page hijacking. You directly go to the details page in the app. |
| For an event-triggered ability, you still need to test the following items: |  |  |  |
| Function | Whether the ability content matches the trigger event | On the search result page, tap the card or a button on the card. | The ability content matches the trigger event. |
| If account binding is involved, you still need to test the following items: |  |  |  |
| Function | Whether the HUAWEI ID binding and unbinding, HUAWEI ID sign-in, third-party account login, and account change work properly | After the QR code is scanned successfully, subscribe to the ability in HUAWEI Ability. Then bind the HUAWEI ID, sign in to it, and unbind it. | The HUAWEI ID binding and unbinding, HUAWEI ID sign-in, third-party account login, and account change work properly. |
