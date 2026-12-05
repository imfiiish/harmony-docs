---
title: "Test Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/test-guide-0000001269764965
fileName: test-guide-0000001269764965
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > App Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Test Guide

Before releasing an app ability, test its functions and content and make sure that all of them pass the test.

The HUAWEI Ability test tool helps you test the ability on a phone. This document describes the test procedure, items, and standards of app abilities.

#### **1. Preparations for the Test**

- Complete the app ability configuration in HUAWEI Ability Gallery.
- Download the HUAWEI Ability test tool from HUAWEI AppGallery and install it on your Huawei phone.
- Install the native app that is associated with your ability through a deep link.
- Ensure that the language and country or region set on your phone are within the scopes configured for the ability release
- If the redirection destination is a quick app, manually import the RPK to the/sdcard/hag_testdirectory on your phone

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

1. Prepare for the test.
  Before the test, ensure that the configured intent has been associated with a fulfillment. Otherwise, the test cannot be performed.
  Association method: Go to**Configure** >**Intent**> **Edit user intent** >**Fulfillment** and select **New fulfillment** or**Associate existing fulfillment**.
  Sign in to HUAWEI Ability Gallery, go to **Test** and click the **Prepare for testing** button to release the ability in test state.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.67032424528100369557698884757020:50001231000000:2800:56B5D7EF45FD3DC569AA9DB667F68C970127F79D21E5E7E20BA64C7FF64ADCF2.png?needInitFileName=true?needInitFileName=true)
2. Perform a simulation test.
  (1) Go to **Simulation test**. You can see the QR code for simulation test.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.93678329188671216671222507020955:50001231000000:2800:C6D068C8A38C98AD6BD2B8D3BF0063F1000272D64693F7F02674CBFEE89BDEFB.png?needInitFileName=true?needInitFileName=true)
  (2) Start the HUAWEI Ability test tool and scan the QR code for simulation test. The intent list is displayed.
  Redirect parameters please refer to [APK link Settings](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-guide-0000001225444840#EN-US_TOPIC_0000001225444840__p8060118).
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.16896855897035167404461679873466:50001231000000:2800:68287F559EAD3DD9F6320A41E55DA3C127FBF53BD64BF37F86A88F78AEC02F80.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.21678981338277544318592141323177:50001231000000:2800:307B75DD23C06CB1E986C8DE9B02080DD6AA42E53F34D37C307B2210515AC904.png?needInitFileName=true?needInitFileName=true)
  (3) For a user intent ability, enter keywords to test it.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.20227453056628458479966966096302:50001231000000:2800:C8B9A521D3CCD62647C8EF621E5C233512EA9A84CE1749B9E019C31944BAF147.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.97121315774867716937662411987352:50001231000000:2800:457A2D50DD0B465A3BC22C3D4EF1806AB5C983F5C6C492420C5C6BE17D120EC8.png?needInitFileName=true?needInitFileName=true)
  (4) For a resident intent ability, test service subscription.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.18087696977650733698970107180848:50001231000000:2800:A7F1452156F8CF6840BE6F875687390482894ED3481F78656C0FD244E28EAA8A.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162917.99711076747165227790357196919384:50001231000000:2800:1D209AFA1F8FB7A9980CCC5C98DC7D3CF1498C3D6F93D818EB8B768496DEAF55.png?needInitFileName=true?needInitFileName=true)
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162918.22604676357141766920839416278392:50001231000000:2800:FD07133662307B04C7F176E15BDBA1C7C981B073BB080A19FBF0D144A95632BB.png?needInitFileName=true?needInitFileName=true)
  When you are redirected to a quick app from an app ability, a dialog box will be displayed for you to select whether to use Quick App Loader or Quick App Center.
  To redirect to an online quick app, install Quick App Center.
  To redirect to a local quick app, install Quick App Loader and manually import the quick app package to the**/sdcard/hag_test**directory on the mobile phone.
  Use the HUAWEI Ability test tool to test an ability. If all test items are up to standard described in section 3 **Test Items**, the ability can be released.

#### **3. Test Items**

The following table describes the test standards.

**Table 3-1** App ability test items

| Test Type | Test Item | Procedure | Expected Result |
| --- | --- | --- | --- |
| Function | Whether the ability can be triggered as expected | After the QR code scanning is successful, select the intent of the ability in the HUAWEI Ability test tool, enter the keyword configured in HUAWEI Ability Gallery, and tap **SEARCH**. | The ability icon, name, deep link, and redirection button are displayed on the search result page. ↵ |
| Function | Whether you can be redirected to the details page | On the search result page, tap the card or a button on the card. | The details page in the app is displayed. |
| Function | Whether you can directly go back to the search result page | Tap the back button at the bottom of the phone to exit the details page in the app. | You directly go back to the search result page. |
| Content | Whether the ability content matches the keyword | Check the content after the ability is triggered. | The ability content matches the keyword. |
| Content | Whether there is a splash ad in the app | On the search result page, tap the card or a button on the card. | No splash ad is displayed in the app. |
| Content | Whether the content on the details page to which you are redirected matches the ability | On the search result page, tap the card or a button on the card. | The content on the details page that is redirected to matches the ability. |
| Performance | Traffic consumption | Use a common check tool to check this item. | No traffic consumption when the screen is turned off. |
| Security | Whether viruses exist and whether user data is requested | Use a common check tool to scan the JS script. | No viruses or requests for user data |

| Scenario | Prerequisites | Procedure | Expected Result |
| --- | --- | --- | --- |
| App redirection | The app has not been launched. (If the app has been launched, kill its process.) | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |
| 2. Tap the back button of the system. | 2. You can directly return to the icon. |  |  |
| The app has been launched but the page displayed is not the landing page matching the ability. | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |  |
| 2. Tap the back button of the system. | 2. You can directly return to the icon. |  |  |
| Quick app redirection | The quick app has not been launched and the deep link is used for the first redirection. (If the quick app has been launched, kill its process.) | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |
| 2. Tap the back button of the system. | 2. You can directly return to the icon. |  |  |
| The quick app has been launched but the displayed page is not the landing page matching the ability. The deep link is used for redirection. | 1. Switch to the test tool and tap to redirect to the app. | 1. The expected landing page is displayed and matches the ability. |  |
| 2. Tap the back button of the system. | 2. You can directly return to the icon. |  |  |
