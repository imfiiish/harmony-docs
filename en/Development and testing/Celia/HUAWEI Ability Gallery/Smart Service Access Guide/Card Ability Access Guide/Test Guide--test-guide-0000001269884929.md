---
title: "Test Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/test-guide-0000001269884929
fileName: test-guide-0000001269884929
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Test Guide

Before releasing a card ability, test its functions and content and make sure that all of them pass the test.

This document describes the test preparations, procedure, items, and standards for card abilities, and provides some FAQs.

#### **1. Preparations**

- Complete the ability configuration in HUAWEI Ability Gallery.
- Install the card development tool IDE on your PC. For details about how to download the IDE, please refer to Installing Huawei Quick App IDE. To use it, please refer to My First Quick App.
- Install Huawei Quick App Loader on your Huawei phone. Obtain the installation package and manually install it on your phone.
- Download the HUAWEI Ability test tool from HUAWEI AppGallery and install it on your Huawei phone.
- The HUAWEI Ability test tool supports ability testing in dark mode. To test an ability in this mode, you need to enable the phone's dark mode. Only Huawei phones running EMUI 10.0 or later supports the dark mode.
  Go to **Settings** > **Display & brightness** and enable **Dark mode**.
- Import the quick app RPK file and card JS file to the internal storage/hag_test/{{packageName}} directory on your phone. If the card and its associated quick app are packaged separately, import the RPK file of the associated quick app to your phone.

Import the file in either of the following ways:

Method 1: In Huawei Quick App IDE, go to **Tools** > **Run HAG Assistant**. Then the RPK file and card JS file will be automatically imported.

Method 2: Manually import the RPK file to the **internal storage/hag_test/{{packageName}}** directory on your phone.

```
C:\Users\HAGTEST>adb shell
HWALP:/ # cd /sdcard/hag_test
HWALP:/sdcard/hag_test # ls -l
total 6
drwxrwx--x 2 root sdcard_rw 3488 2019-02-19 16:37 com.huawei.cloudtwopizza.storm.subwaytips.modul
```

The RPK file and card JS files can be found in the RPK folder.

```
HWALP:/sdcard/hag_test # cd com.huawei.cloudtwopizza.storm.subwaytips.module/
HWALP:/sdcard/hag_test/com.huawei.cloudtwopizza.storm.subwaytips.module # ls -l
total 336
-rw-rw---- 1 root sdcard_rw 319493 2018-09-03 19:30 com.huawei.cloudtwopizza.storm.subwaytips.module.rpk
-rw-rw---- 1 root sdcard_rw 6925 2019-02-19 16:34 pushCard.js
-rw-rw---- 1 root sdcard_rw 3630 2019-02-19 16:34 subwayremind.js
-rw-rw---- 1 root sdcard_rw 6397 2019-02-19 16:34 transferCard.js
```

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.22956944772162453345479359099102:50001231000000:2800:30EF25C980AC1BF258F0E3D9ADDB97B5C6F49DD02BA5540B22A2D369C7CC1F04.png?needInitFileName=true?needInitFileName=true)

The JS file name of a card must be the same as the card ID defined in **manifest.json**.

#### **2. Procedure**

1. **Prepare for the test.**
  Before the test, ensure that the configured intent has been associated with a fulfillment. Otherwise, the test cannot be performed.
  Association method: Go to **Configure** > **Intent** > **Edit user intent** > **Fulfillment**and select **New fulfillment**or **Associate existing fulfillment**.
  Sign in to HUAWEI Ability Gallery, go to **Test** and click the **Prepare for testing** button to release the ability in test state.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.15903942493151020838172570714680:50001231000000:2800:02752AB41A43E2C1E34C6035CCE34443158BFD472E7FF1E9270E0C11D8868DE2.png?needInitFileName=true?needInitFileName=true)
2. **Perform a simulation test.**
  (1) Go to **Simulation test**. You can see the QR code for simulation test.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.22626073590598512890353043989018:50001231000000:2800:D9BDBF602F9868392DF39A2621102611E3FE4B9A59B327207C1700CF9DED50C6.png?needInitFileName=true?needInitFileName=true)
  (2) Start the HUAWEI Ability test tool and scan the QR code for simulation test. The intent list is displayed.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.82159644921102646683772394524208:50001231000000:2800:EA039E8AB62096712E3856BE4F0730C7499AA4397D8E139D1CE4ADA9B3D16612.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.87278043994313582321265313915454:50001231000000:2800:246AFB93EB03C9E3F7D31B68B1187B82CF5F663D2DCDF5A4D61E647E41426245.png?needInitFileName=true?needInitFileName=true)
  (3) For a user intent ability, the tool displays different test results based on the triggering mode.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.90508521951214411447036971597415:50001231000000:2800:117DDD2A4023D3B61D8625A4A5722749B65EE7F20EE33250777F0D27BF49DFD9.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.14853148020351694815960516680966:50001231000000:2800:9B10201134FE9AC1FFF1DD45BFF7A6DE020A3E4F153ECB63BA64627F5FC9E260.png?needInitFileName=true?needInitFileName=true)
  (4) For an event intent ability:
  a. Test service subscription and account binding.
  b. Push related events to test the card.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.22003164458884322409001216135872:50001231000000:2800:90BA99591FC1C81FBE561A129735EF602A1FB2B4805619C9D02405D506511D39.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162845.55938927649239168571034845405553:50001231000000:2800:3505904551FE51CFF6D1AFC891CE51B4AB23B4D31942D3361B941BB6FA4EC016.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.17998122658726452184297125846148:50001231000000:2800:273A619DC54C600F58FD400D2E92070B08A023C44849A46FC6443910BA53D49E.png?needInitFileName=true?needInitFileName=true)
  Privacy Statement:
  Developers can only use test account (HUAWEI ID) to test the ability.
  (1) When you use the HUAWEI Ability test tool to perform a test, we will collect and process your account information (including the HUAWEI ID, profile picture, and OpenID).
  (2) We will use your device information (including the HUAWEI Ability test tool version and package name, Huawei Quick App Loader version, system language and country/region, and device model and system version) and ability usage information (including the debugging token, user intent, keyword, slot, and expression), but all of the information is not associated with personal identifiers.
  (3) Your HUAWEI ID data is stored in the country or region where the ability registration site is located (for example, the data at the European site is stored in Germany, Singapore site in Singapore, Russia site in Russia, and China site in the Chinese mainland).
  (4) You can use your HUAWEI ID for ability subscription and OpenID for HUAWEI ID binding. The subscription relationship is deleted immediately when you unsubscribe from the ability or deregister the HUAWEI ID, or is automatically deleted 30 days after the ability is released in test state. The HUAWEI ID binding will be deleted immediately after you unbind the HUAWEI ID from a third-party account or deregister the HUAWEI ID.
  (5) For a resident intent ability, test service subscription and card query.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.55804074710057976953098836283798:50001231000000:2800:55B543F54384E00425A6E3C027101AFD6D40A2AF9C971C26780063A92F47618E.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.70396479996773810859290416804620:50001231000000:2800:F4163CCCAF2BEFEF72D7669DC64C413DE78C8EE934F4B5A41E2D7230C4D92F35.png?needInitFileName=true?needInitFileName=true)
  **Perform a test on a real device**
  You can conduct a real-device test on an event-triggered ability or a resident intent ability that you want to release in HUAWEI Assistant.
  After releasing the ability in test state on the console, you can view the ability effect on a Huawei phone.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.07906231543353304929771532915414:50001231000000:2800:590794B66C9752A08FE8046703BAD53BBFDC7BE7F55706A1524DC316911B0086.png?needInitFileName=true?needInitFileName=true)
  1. **Test procedure**
  (1) Sign in on a Huawei phone using your developer account and perform the test.
  Swipe right on your Huawei phone to access HUAWEI Assistant and sign in using the developer account that the ability belongs to on the console of HUAWEI Developers. (Note that you cannot sign in using your personal HUAWEI ID.)
  Find the target ability in **Moments** and subscribe to it.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.41024285810396292681209897977673:50001231000000:2800:3BFA39344A27CE1CC44EFA7961E109792024AEF51BC576E43B37B80D9ADACF75.jpg?needInitFileName=true?needInitFileName=true)
  (2) Go back to HUAWEI Assistant and you can see the effect of the released ability.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.98050381690964916626294215534890:50001231000000:2800:3C03FC9E1E5036376901CF853F8431073B9602DE3D0EFD6938AB33FD76EAFB57.jpg?needInitFileName=true?needInitFileName=true)
  After the sign-in is successful, use the Huawei phone to test the functions and content. If the results meet the description in the "Test Items for the Event-Triggered Ability" section in **3 Test Items**, the testing is successful.
  **2. Real-device test trustlist**
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.21787436661852447325540843361669:50001231000000:2800:626B6058B077300D768F4FE91760B199306B6BA5DBE02E805E5781E7D9EF90BB.png?needInitFileName=true?needInitFileName=true)
  You can add 10 HUAWEI IDs as test users for each ability. The phone number or email address you enter here are only used by HUAWEI Account to obtain the UID of an ID for test purpose and will not be saved by the Huawei server.

#### **3. Test Items**

Use the HUAWEI Ability test tool to test an ability. If all test items are up to standard, the ability can be released.

| Test Type | Test Item | Procedure | Expected Result |
| --- | --- | --- | --- |
| Function | Whether the ability can be triggered as expected | Simulation test: After binding the HUAWEI ID, tap the search button to go to the search result page and trigger the event related to card push. This item only needs to be tested for event intent abilities. (For event intent abilities and resident intent abilities) Real device test: Push related events. | The card is displayed as designed on the search result page. |
| Function | Whether you can be redirected to the details page | On the search result page, tap the card or a button on the card. | The details page in the app is displayed. |
| Function | Whether you can directly go back to the search result page | Tap the back button at the bottom of the phone to exit the details page in the app. | You directly go back to the search result page. |
| Content | Whether page hijacking happens (such as splash ad and app home page) | On the search result page, tap the card or a button on the card. | There is no page hijacking. You directly go to the details page in the app. |
| Content | Whether the content on the details page to which you are redirected matches the ability | On the search result page, tap the card or a button on the card. | The content on the details page that is redirected to matches the ability. |
| Performance | RPK size | Use a common check tool to check this item. | The RPK size cannot exceed 2 MB. |
| Performance | Traffic consumption | Use a common check tool to check this item. | No traffic consumption when the screen is turned off. |
| Security and privacy | Whether viruses exist and whether user data is requested | Use a common check tool to scan the JS script. | No virus exists. Requests involving user data must be HTTPS requests. |
| If account binding or unbinding is involved, you still need to test the following items: |  |  |  |
| Function | Whether the HUAWEI ID binding and unbinding, HUAWEI ID sign-in, third-party account login, and account change work properly | Simulation test: After the QR code is scanned successfully, subscribe to the ability in the HUAWEI Ability test tool. Then bind the HUAWEI ID, sign in to it, and unbind it. (For event intent abilities and resident intent abilities) Real-device test: After the sign-in is successful, subscribe to the ability in HUAWEI Assistant. Then bind the HUAWEI ID, sign in to it, and unbind it. | The HUAWEI ID binding and unbinding, HUAWEI ID sign-in, third-party account login, and account change work properly |

| Scenario | Prerequisites | Procedure | Expected Result |
| --- | --- | --- | --- |
| App redirection | The app has not been launched. (If the app has been launched, kill its process.) | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |
| 2. Tap the back button of the system. | 2. You can directly return to the card. |  |  |
| The app has been launched but the page displayed is not the landing page matching the ability. | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |  |
| 2. Tap the back button of the system. | 2. You can directly return to the card. |  |  |
| Quick app redirection | The quick app has not been launched and the deep link is used for the first redirection. (If the quick app has been launched, kill its process.) | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |
| 2. Tap the back button of the system. | 2. You can directly return to the card. |  |  |
| The quick app has been launched but the displayed page is not the landing page matching the ability. The deep link is used for redirection. | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |  |
| 2. Tap the back button of the system. | 2. You can directly return to the card. |  |  |

#### **4. FAQs**

**[Q1]An event is pushed successfully, but the event-related card cannot be found in HUAWEI Ability. What should I do?**

1. Check whether the query time is within the validity period of the event.

2. Check whether the effective time and expiration time passed to the event push API use the UTC time.

3. HUAWEI Ability queries the ability data in test state. The expiration time of events in test state and that of events in formally released state are calculated in different ways.

The rules for calculating the event expiration time are as follows:

Test state:

Expiration time 1 = Effective time passed to the event notification API + Stay time specified in HUAWEI Ability Gallery

Expiration time 2 = Current time + 3 days (72 hours)

Actual expiration time: The smaller value between expiration time 1 and expiration time 2 is used.

Formally released state:

Expiration time 1 = Effective time passed to the event notification API + Stay time specified in HUAWEI Ability Gallery

Expiration time 2 = Expiration time passed to the event notification API

Actual expiration time: The smaller value between expiration time 1 and expiration time 2 is used

**[Q2]I click a card in HUAWEI Ability to go to the app, but only an empty screen appears. What should I do?**

Check whether your HUAWEI Ability version is 2.3.0. It can only redirect you to Huawei Quick App Loader, which is able to load only local quick apps.

Copy the quick app RPK file to **Internal storage space/hag_test/{package}/{package}.rpk**on your phone, in which **package**must be the same as the value of **package**specified in the **manifest.json**file. If the directory does not exist, create it manually.

**[Q3]The card is displayed abnormally in HUAWEI Ability, and an error message is displayed, indicating that the file does not exist. What should I do?**

Copy the card JS file to **Internal storage space/hag_test/{package}/{card ID}.js**on your phone. In this directory, set **card ID**to the card ID in **widgets**

in the **manifest.json**file. If the directory does not exist, create it manually.

**[Q4]An error message "Permission denied with the request resource" is displayed when I query an ability in HUAWEI Ability. What should I do?**

The test QR code has expired (the validity period is 7 days). Release the ability to the test state again to generate a new QR code.

**[Q5]The deep link of the app ability released in HUAWEI Ability Gallery starts With****hap://app/****, but starts With****hwfastapp://****in the HUAWEI Ability test tool. Why?**

The HUAWEI Ability Gallery server automatically converts the protocol into **hwfastapp://**.

**[Q6]The quick app redirected to from a card cannot be opened from Quick App Center. Why?**

The redirection URL must be a URL starting with **hwfastapp://**.
