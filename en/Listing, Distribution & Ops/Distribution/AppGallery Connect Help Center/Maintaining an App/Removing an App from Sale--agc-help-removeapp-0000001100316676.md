---
title: "Removing an App from Sale"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-removeapp-0000001100316676
fileName: agc-help-removeapp-0000001100316676
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Maintaining an App"
updated: "2025-11-10 03:30:07"
---
# Removing an App from Sale

If you no longer want to make an app available to users, or if issues occur in your released app version, you can apply to remove the app from AppGallery. After an app is removed from sale, users will not be able to find the app on AppGallery and the app version in AppGallery Connect changes to the **Draft** state. If you want to release the app again, edit the app version in **Draft** state and release the edited version.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113006.87589544239664216265194482967783:50001231000000:2800:B3BA719B773ECB5E2DAA702A320AB0C37C148C58848B3BD50CE9859EE866B9FB.png)

Removing an app will not free up the package name used by the app. A package name can be freed up only after [you delete the app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-deleteapp-0000001146716617).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113006.15696366017774861251280486659793:50001231000000:2800:93AE0A5E16CD5DC4E485F6FD9C38417CE60F0C8A5DC798EE6DF0A6E611F1275F.png)

#### Before You Start

Release an app version to AppGallery. Only released apps can be removed from sale.

#### Submitting an App Removal Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be removed from sale.
3. Click Remove from sale in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113006.52280318344689046855123574329840:50001231000000:2800:1D45B166011F3433F55D240AFFD7AC0CA3EF6501FAC1DE248C28588C2C6E2221.png)
  A released open testing version is removed automatically upon expiration. If you need to remove it in advance, follow instructions [here](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-betatest-removerelease-0000001503531537).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113006.89556484725993656901670651278201:50001231000000:2800:253BF7F263CF6C1C16129E6C03975218224F939606662D6A035974295BFE69AB.png)
4. In the displayed dialog box, enter the removal reason and optional remarks, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113006.61253106468775568343402141331294:50001231000000:2800:46FB34372890F5F838B325D1C809907C02EFB90DFCEB0F81E6FBCD1D4E951B10.png)
5. For a game app, after you click Remove, enter the removal reason and set whether to terminate services in the displayed dialog box.
  - If you select No for Stop services, you need to enter contact information of your customer service and provide a reason for not stopping game services. Click OK to submit the request.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.44968608906525563898083007186042:50001231000000:2800:C125D3341FA7B5E28161211D23F86CEB47F47E3174834EAFB4CCB854AA690BDC.png)
  - If you select Yes, complete the information below, including the time for both termination and notification. Click OK to submit the request.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.02089209209567219769004256176770:50001231000000:2800:040ED7258B62B66DD88D9FE6B69A64DCD3CEACF450A954EE3990EE178126A542.png)
    To ensure player experience when the game services stop, you need to:
    1. Publish a service termination notice and request to remove an app at least 60 days before game service termination.
    2. Disable the top-up function at least 30 days before game service termination to reserve enough time for players to spend their balance.
    3. Set the registration termination time earlier than the server termination time.
    4. Configure the player compensation policy. The following compensations are supported:
    - Item transfer: If you have another game released on AppGallery, you can transfer your players' items to that game. Provide the game name and transfer policy here.
    - In-game compensation: Provide the names and quantity of gifts or items.
    - Refund: Provide a specific refund method and policy.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.47169634873082397463864847133026:50001231000000:2800:2BF0BAE04B4C8C477FAB93D82B9CEED18A0E2C069B92A91E6825F787C8F4A16D.png)
6. After an app removal request is successfully submitted, the app status changes to Removing. Huawei operations personnel will handle your request in 1 to 2 working days.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.94932448299492796115813541828422:50001231000000:2800:5A14DFE2EE1CE106BFEF4EF9BAA680B5E660D0C38CF33DC78D8E6270EFDFD53C.png)
  After the request is approved, the app status changes to **Removed by developer**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.12298548462335816688155774760296:50001231000000:2800:10A07BA85F8BCAD2E20A7424F0C119F2FB1645542565F84F163EF417FA1EAAED.png)

When your request is under review, you can cancel the request or send a review reminder to us.

#### Sending a Review Reminder

1. On the Version information page, click Send review reminder in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.48186432117112141785992525528215:50001231000000:2800:87F93216D30996010E431A3E3797C0AE0554BF965DF45E04EAB2A265FF4F9EFD.png)

1. In the displayed dialog box, click OK.

#### Canceling App Removal

1. On the Version information page, click Cancel removal in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.80172591248781531516617162628103:50001231000000:2800:420BBD68E8D11AAEFB0E613EC00CE9D29443FF42D1E1E6C9057A95210FA57209.png)
2. In the displayed dialog box, click OK.

#### Releasing a Removed App Again

If you want to release a removed app again, modify its app and version information, and click **Submit** on the **Version information** page. After the request is approved, the app will be released again.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.86304078876196179380131083740570:50001231000000:2800:925E1A41E3BF575AD8B9DC58561B4DDD70CC965EC64AB5992CA224C7282F5AF7.png)

Ensure that the app package to be released again is signed with the same signature of the previous version that has been removed. Otherwise, an error will be reported. For details, please refer to [Solution of App Package Signature Inconsistency](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-update-version-0000001146436549#section15339193186).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.13550580507038711196972502162553:50001231000000:2800:62DE8E259503C7FFFE994BC92B0B2442071328797AAC6FF58F96CC7F0FCF29D9.png)

#### Canceling App Release

If your app has been approved for release, but the scheduled release time has not arrived yet, the app is in **Releasing** state. You can also cancel an app release, which does not require manual review.

1. On the Version information page, click Cancel release in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.68956588702221356828208284981023:50001231000000:2800:7F51140022AA8EA8F1F7235D10A7E9DB4EDDE6C07ED04A90799903E08E96E722.png)
2. In the displayed dialog box, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.69538155435559180360553294538754:50001231000000:2800:48E50F422D06C77614A2346015C89774C9E5E983F5D5ADCD6B38258EB8246CA7.png)
  Releasing an app again requires another app release request for review.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.74682312299235502650196912900648:50001231000000:2800:E562E56436B96FCE3297E14E7BDB9AB332F9248EF59F722EB594A401FC4F063B.png)
3. After you canceled the release, the app status changes to Release canceled.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.28563348721288890524800201695174:50001231000000:2800:626DFA75BA7300224B9E670BD7D77F9E55BB24A16C13E0D27A55CD6506AE2D6B.png)

#### Releasing an App Again

For an app version whose status is **Release canceled**, you can modify its information and click **Submit** to release it again. After the request is approved, the app will be released again.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251110113007.31694786077547987339232842137589:50001231000000:2800:CFE6BEB4479E83A314D0D502100BB4254B0C4BD7F3A3FBC7AFC1762AC76DE6F4.png)
