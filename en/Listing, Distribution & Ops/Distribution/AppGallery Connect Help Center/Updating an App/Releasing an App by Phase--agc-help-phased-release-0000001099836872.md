---
title: "Releasing an App by Phase"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-phased-release-0000001099836872
fileName: agc-help-phased-release-0000001099836872
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Updating an App"
updated: "2026-01-07 09:58:13"
---
# Releasing an App by Phase

You can roll out the updates of an app already released in full mode by phase. In this way, you can implement a gradual rollout of your new version to a specific percentage of your users, which you can increase over time, to solicit feedback. This helps minimize risks of full release.

#### Before You Start

- Your app or atomic service that adopts phased release must have a version available on the entire network.
- Phased release supports only the following app package types and device types.
  | Package Type | Device Type |
  | --- | --- |
  | APK | Mobile phoneVR product |
  | AAB | Mobile phone |
  | RPK | Mobile phone |
  | APP | Mobile phoneTabletPC/2-in-1 deviceVisionSports watchSmart watch |

#### Submitting a Phased Release Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select an app or atomic service to be updated from the app list. The app details page is displayed.

1. Go to Distribute > Release app > Version information and click Update in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.78108213050024333300492604822433:50001231000000:2800:BA4B4B1C89C447442F4BA3ED3D9A36B48E2653B65E9D58A5BA4E4099C7E640ED.png)
2. Click New version - Draft on the left.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.02921439934737238596956769690393:50001231000000:2800:0A311FFBF7C9F69F6CCD1AC5AC7ED4AEA4C57D143369CA9BAF2E32F81AC6645E.png)

1. If you need to modify app information, click App information in the navigation tree on the left or click app information on the right. Click Next. The New version - Draft page is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.73664755498272365374053070362310:50001231000000:2800:2BEAF3A221DD5C178B88A729D7C260F2057856115C0B46B5BD8B627035A18E32.png)

1. In the Open testing area, set Use testing version to No.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.96255730265811870986006202499353:50001231000000:2800:CFFE25A2AA96964B1EF7C222DE1F46C52710A37CF79B06B640A60D5FB6790EAA.png)
  For details about how to release an open testing version, please refer to [Releasing an App of the Open Testing Version](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-betatest-release-0000001071228673).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.87304737019692507785966621311360:50001231000000:2800:B1397662674598684591FA923A3A84AD8AEDE07051B5B8A25D736BFCB8672DBF.png)
2. In the App version area, click Manage packages (for HarmonyOS apps or atomic services, click Select version). In the dialog box that is displayed, upload or select a package.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.57359091644115654236852888344772:50001231000000:2800:AE11A28A058DC8AC5ED13272E72EBC96800A5C11189F12D02CBF46305F791C9F.png)
  - If you need to update the app package, click Upload to upload a new package.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.96559899134684657222802887492147:50001231000000:2800:9867D71740AA8DD6D6657A58B72976F3A666595219218953376013669A2C830A.png)
  - If you do not need to update the app package, select a package from the list and click Select.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.49022407240007161652990477191871:50001231000000:2800:349AB59C8D0833F47104ACAB8835392514E9050E2723FD56CDF94CE4BAB90A66.png)
    Ensure that the version code of the package you upload is not earlier than that of the released version. Otherwise, the uploaded package cannot be selected for use. You can click **Upload** to submit the correct package.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.40955945571616062061223731031229:50001231000000:2800:92910B798402E6BD637BF202DBEF6B43AF75C79B033D62F5577ECC54D38A3135.png)

1. In the Release type information area, set related parameters.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.81350845278231071343726386126405:50001231000000:2800:3BDFD5C6B20A3FF68E706F43D39A7703A7454C45DDD274577C9524B1B850C3E9.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | Select **Phased release**. |
  | Effective | Period of the phased release. The start time cannot be earlier than the current time, and the end time must be later than the start time. The effective period cannot exceed 30 days for an Android app, and cannot exceed 365 days for a HarmonyOS app. When the period ends, the version released by phase will be automatically released to all your app users. However, the automatic full release will not take place when phased release is suspended. |
  | Release percentage | Percentage of the number of devices that can access a version after its release. Once the version takes effect, it is randomly distributed according to this percentage. For example, if you set the value to 50%, only 50% of the devices can access this version within its validity period. This percentage does not change. The value must be greater than 0 and less than 100, and contains up to two decimal places. For the same phased release version, you are advised to increase the percentage of each update gradually. |
  | Description | Remarks of the phased release, such as new features in the release, with 1 to 500 characters. The remarks are not displayed to users or Huawei reviewers, but only recorded on the **Version information** page for your reference. |

1. Configure other information, click Submit, confirm your version number, and click OK. After your request is submitted, the app version status changes to Reviewing.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.32903466767532472330931386991985:50001231000000:2800:6938BCF4ECB01F7EDA42946993AF5D323635D093978F2E2EC4021ACD313E2329.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.55745161903416259565912292622866:50001231000000:2800:52D0DCCB920FCA2A739082D214BCC98AAFFA2CA98871D0CDE44C05DF8AE75536.png)
  A version released by phase cannot be forcibly updated.

#### Waiting for Release After Phased Release Approved

If your phased release request has been approved but the start time has not arrived yet:

- The version status under Version information in the navigation tree on the left changes to Releasing.
- The buttons for Updating Phased Release Information and Canceling Phased Release are displayed in the upper right corner of the Version information page.
- The release type on the Version information page is Phased release, and the status is Releasing by phase.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175812.88560956778077440201232457696429:50001231000000:2800:7CE5D9CBC2D5356D9372E3E422527B3A69AD7FA9557F96CDA6112D654120E647.png)

If the phased release is effective:

- The version status under Version information in the navigation tree on the left changes to Released (phased).
- The buttons for Updating Phased Release Information, Suspending Phased Release, Canceling Phased Release, and updating the app are displayed in the upper right corner of the Version information page.
- The release type on the Version information page is Phased release, and the status is Releasing.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.65156670397246542285755449648598:50001231000000:2800:E13A07B8D4B6745DAA87B932E745FD56B5F1179364B14A2C7799CDDD4FF9E57A.png)

#### Suspending Phased Release

When the phased release is effective, you can do as follows to suspend it:

1. In the upper right corner of the Version information page, click Suspend phased release.
2. Read the content in the displayed dialog box and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.12247348618152132980802764146578:50001231000000:2800:C1843D497EF3525C3C01CC4F53DE669716EE00C905F69FACF2ABD8DFBFE85308.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.76973900479985285272328863674933:50001231000000:2800:95FBBDF55A22703408382CBF4D554A381C322C8B626638322EB84AAFD413A2EC.png)
  - No manual review is required if you want to suspend phased release.
  - After phased release is suspended, no users in the release scope can find the app version on AppGallery.

#### Restoring Phased Release

After phased release is suspended, you can do as follows to restore it:

1. In the upper right corner of the Version information page, click Restore phased release.
2. In the displayed dialog box, modify the parameters and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.25522708171550204958881800825657:50001231000000:2800:21F3567599DDBF1BD0291A920DABA26EAE4F539A56E4EE08A44E2305F0B854C5.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | You can select either type: **Full release**: Your app will be released to all users based on the release countries or regions. If you choose this release type, the other three parameters will not be displayed.**Phased release**: Your app will be released by phase. |
  | Effective | The start time cannot be changed.The end time can be changed. Ensure that the entire effective period does not exceed 30 days for an Android app and 365 days for a HarmonyOS app. |
  | Release percentage | The value can be changed. For the same phased release version, you are advised to increase the percentage of each update gradually. |
  | Description | The value can contain 1 to 500 characters and can be changed. |
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.47594906594758148553927998571837:50001231000000:2800:AD5A5018917263DFBDF86E204C45A8F31493C364786F40EEF34B2C75506E50A3.png)
  - No manual review is required if you want to restore phased release.
  - After phased release is restored, all users in the release scope can find the app version on AppGallery.

#### Updating Phased Release Information

#### Use Cases

You can update phased release information in the following scenarios:

- Your phased release request has been approved but the start time has not arrived yet.
- Phased release is effective.

#### Procedure

You can perform the following operations to update phased release information:

1. In the upper right corner of the Version information page, click Update phased release.
2. In the displayed dialog box, modify the parameters and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.45654193845182900801460183696684:50001231000000:2800:A006CEE194022C1AA6894775F6B82B01B7FB18D83433A03D2F2911EAAFCE5575.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | You can select either type: **Full release**: Your app will be released to all users based on the release countries or regions. If you choose this release type, the other three parameters will not be displayed.**Phased release**: Your app will be released by phase. |
  | Effective | Start time:If the start time has arrived, it is dimmed and cannot be changed.If the start time does not arrive yet, it can be changed. Ensure that the entire effective period does not exceed 30 days for an Android app and 365 days for a HarmonyOS app. The end time can be changed. Ensure that the entire effective period does not exceed 30 days for an Android app and 365 days for a HarmonyOS app. |
  | Release percentage | The value can be changed. For a version released by phase, the release percentage must increase with each phase. |
  | Description | The value can contain 1 to 500 characters and can be changed. |
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.64873885756191131554994298163080:50001231000000:2800:E105216DF9645998B4D021AD685CB16DC5DC63472DDF6134AD0E19BA24B06FD7.png)
  - No manual review is required if you want to update phased release information.
  - After phased release information is updated, both new and existing users in the release scope can find the app version on AppGallery.

#### Canceling Phased Release

After your phased release request is approved, you can perform the following operations to cancel it:

1. In the upper right corner of the Version information page, click Cancel phased release.
2. Read the content in the displayed dialog box and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.94157747404416296140036202883854:50001231000000:2800:CCC3D1D2C74C6E9B0256A8C04E41FFDCB173C26157113162ABE748F9D14FD087.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.56781902961116222940282701087457:50001231000000:2800:9EB6C58B416A48F35DA71E07A9B9C9ADBCBCE377A1FEEF73E688703E772E1C49.png)
  - No manual review is required if you want to cancel phased release.
  - After phased release is canceled, no users in the release scope can find the app version on AppGallery.

#### Checking the Phased Release History

You can view the phased release history in the **Release type information** area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.42396584840448809295726662671048:50001231000000:2800:6FA8C46ACC3AB7A086183E09911300720ED9C7B682455369CE962B6D41905D1F.png)

#### Changing Phased Release to Full Release

#### Automatic Way

After the effective period of phased release ends, the version will be automatically released to all users.

#### Manual Way

You can click **Restore phased release** or **Update** in the upper right corner, and set **Release type** to **Full release** in the displayed dialog box to release the version in full mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.76567965368559771913194827462262:50001231000000:2800:02176605FE43C9E25C1FE32EE6515AA2C7AE73A5E0858F9B54DDDE0AA06F8DE5.png)

After a version is changed from phased release to full release, account holders, administrators, and app administrators will receive an email and an SMS notification. Developers outside the Chinese mainland will receive only an email.

#### Updating a Phased Release Version

On the phased release page, you can click **Update** in the upper right corner to update a phased release version. Do not click a full release version for update. The information in the **Release type information** area is the same as that in [Submitting a Phased Release Request](#section1252218167912).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.42905343460874157732862050728664:50001231000000:2800:76FB7B79068F15D65B486BAE62FD18F0B4E34DC5E375B1A28E0B213FB55DB8B8.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260107175813.24291274824090766375256221166768:50001231000000:2800:5FE7108F13624F044E47DDF468A4D6E6CD681699BFCB9B718DEA4DFCCF0F9A20.png)

- An app can have only one released version for phased release.
- A phased release version can only be updated to a later phased release version. A full release version can be updated to a later phased release version or a full release version.
- If you need to update the full release version, change the phased release version to full release, or cancel the phased release first.

#### Rolling Back a Phased Release Version

Phased release versions do not support the rollback function.

#### Removing a Phased Release Version

- After phased release is canceled, the phased release version is removed immediately, without requiring manual review.

- After a full release version is approved for removal, its corresponding phased release version will also be removed.
