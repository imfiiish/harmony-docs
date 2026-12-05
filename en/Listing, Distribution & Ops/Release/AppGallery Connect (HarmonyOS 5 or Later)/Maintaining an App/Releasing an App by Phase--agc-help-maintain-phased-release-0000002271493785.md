---
title: "Releasing an App by Phase"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-phased-release-0000002271493785
fileName: agc-help-maintain-phased-release-0000002271493785
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Maintaining an App"
updated: "2025-11-05 09:46:19"
---
# Releasing an App by Phase

You can roll out the updates of an app already released in full mode by phase. In this way, you can implement a gradual rollout of your new version to a specific percentage of your users, which you can increase over time, to solicit feedback. This helps minimize risks of full release.

#### Before You Start

- Your app or atomic service that adopts phased release must have a version available to all users.
- Atomic services can be released by phase only in the Chinese mainland.
- Phased release supports the following device types: mobile phones, tablets, PCs/2-in-1 devices, Vision devices, sports watches, and smart watches.

#### Submitting a Phased Release Request

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select an app or atomic service to be updated from the app list. The app details page is displayed.

1. Go to Distribute > Release app > Version information and click Update in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174617.90645408627766084308336642713335:50001231000000:2800:5DEAA5F376E596B9139E54A2038A02D9FD9E546F2470DD6683EBBD8729733BC5.png)
2. Click New version - Draft on the left.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174617.48538309469822016361809123163905:50001231000000:2800:6ADA839DB12194B34C2EA4A108A5F562B7F3F4E78C92861F654E8A924F406AC9.png)

1. To modify the app information, click App information on the navigation pane on the left or click the app information link in the operation area on the right. After the modification is complete, click Next.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174617.47461425558205715385197059263859:50001231000000:2800:79E6C9B4E7130AE89AAA120109B80A537382BE90BEF56DC9D75EBC0539A56815.png)

1. On the displayed New version - Draft page, click Select version under App version. In the displayed window, upload or select a package.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.35265882450895882651130443441026:50001231000000:2800:3BA583EEA6A29C2DDC16A5B7737AC101A8047C9B5284E0A358CC5021CFD1FC95.png)
  - To update the package, click Upload to upload a new package.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.65313355908313478503500968301493:50001231000000:2800:3B2F9BC13321C0DC8B66A8F49B3651C4665F59EE906DF30B96025E645D466CBE.png)
  - If you do not need to update the app package, select a package from the list and click Select.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.68493287932019659647117023305407:50001231000000:2800:44DE1BCF81DBC5350E06BC7EB510C3F4928503E5A7B7C9E66D2D033FAD8C0CC0.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.50077525351771380787157712502409:50001231000000:2800:3C92BFDEC361D6B4151AEF70666E6B88A5DA06EDE0F7A07869D3AFD94A6A9FDB.png)
    Ensure that the version code of the package you upload is not earlier than that of the released version. Otherwise, the uploaded package cannot be selected for use. You can click **Upload** to submit the correct package.

1. In the Release type information area, set related parameters.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.29234665928963971516922598788526:50001231000000:2800:85F50AA376117C306CC510AC9528AC76EFF8350572C66C5C8F4A431C3C2D2760.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | Select **Phased release**. |
  | Effective | Period of the phased release. The start time cannot be earlier than the current time, the end time must be later than the start time, and the effective period cannot exceed 365 days. When the period ends, the version released by phase will be automatically released to all your app users. However, the automatic full release will not take place when phased release is suspended. |
  | Release percentage | Percentage of the number of devices that can access a version after its release. Once the version takes effect, it is randomly distributed according to this percentage. For example, if you set the value to 50%, only 50% of the devices can access this version within its validity period. This percentage does not change. The value must be greater than 0 and less than 100, and contains up to two decimal places. For the same phased release version, you are advised to increase the percentage of each update gradually. |
  | Description | Remarks of the phased release, such as new features in the release, with 1 to 500 characters. The remarks are not displayed to users or Huawei reviewers, but only recorded on the **Version information** page for your reference. |

1. Configure other information, click Submit, confirm your version number, and click OK. After your request is submitted, the app version status changes to Reviewing.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.94083901802155550259176480381262:50001231000000:2800:BB4AE24D2E7477A521F72FA6CF3F01461A8101A602A150FE770852167F7C0DBB.png)

#### Waiting for Release After Phased Release Approved

If your phased release request has been approved but the start time has not arrived yet:

- The version status under Version information in the navigation tree on the left changes to Releasing.
- The buttons for Updating Phased Release Information and Canceling Phased Release are displayed in the upper right corner of the Version information page.
- The release type on the Version information page is Phased release, and the status is Releasing by phase.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.07401884142695921230699707376151:50001231000000:2800:45F8773D93F7F4F1784E2FCF664E5B90FE979808964285FD2BC4A5014B6BEC86.png)

If the phased release is effective:

- The version status under Version information in the navigation tree on the left changes to Released (phased).
- The buttons for Updating Phased Release Information, Suspending Phased Release, Canceling Phased Release, and updating the app are displayed in the upper right corner of the Version information page.
- The release type on the Version information page is Phased release, and the status is Releasing.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.48805505766821127969029018460171:50001231000000:2800:93ED250DEC49DFDD466A0A8CE41D2BC0E458AB396E284CACD568C9E87D714F5D.png)

#### Suspending Phased Release

When the phased release is effective, you can do as follows to suspend it:

1. In the upper right corner of the Version information page, click Suspend phased release.
2. Read the content in the displayed dialog box and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.43278935373531474359445851233029:50001231000000:2800:1D493C24591A3BBFCD9E472BAE20B4918BF978AD10463CAE0D9B54B7B8FC8239.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.12053491987425757565899935554442:50001231000000:2800:7C7266D447C30FDA7D1F8CFC4F77B61E377E2218BD8B821E8140841B4665243E.png)
  - No manual review is required if you want to suspend phased release.
  - After phased release is suspended, no users in the release scope can find the app version on AppGallery.

#### Restoring Phased Release

After phased release is suspended, you can do as follows to restore it:

1. In the upper right corner of the Version information page, click Restore phased release.
2. In the displayed dialog box, modify the parameters and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.50589490752364327792159215377412:50001231000000:2800:FD5BFA0E70D5575D95709FAEFF47FB1C9255DB6843E041DB1CC985B6A4A18E14.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | You can select either type: **Full release**: Your app will be released to all users based on the release countries or regions. If you choose this release type, the other three parameters will not be displayed.**Phased release**: Your app will be released by phase. |
  | Effective | The start time cannot be changed.The end time can be changed. Ensure that the effective period of phased release does not exceed 365 days. |
  | Release percentage | The value can be changed. For the same phased release version, you are advised to increase the percentage of each update gradually. |
  | Description | The value can contain 1 to 500 characters and can be changed. |
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.43494002688649912629092412069591:50001231000000:2800:DEE38DD4C35D38875AAB67388624E6CE24F73EFF5128747A559FA09322079599.png)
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
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.08485314455779747467482256668029:50001231000000:2800:87653CE64A6E98FF5BF7A0301CDE944384BEE5DB14D129915BB325D5798DA822.png)
  | Parameter | Description |
  | --- | --- |
  | Release type | You can select either type: **Full release**: Your app will be released to all users based on the release countries or regions. If you choose this release type, the other three parameters will not be displayed.**Phased release**: Your app will be released by phase. |
  | Effective | Start time:If the start time has arrived, it is dimmed and cannot be changed.If the start time does not arrive yet, it can be changed. Ensure that the effective period of phased release does not exceed 365 days. The end time can be changed. Ensure that the effective period of phased release does not exceed 365 days. |
  | Release percentage | The value can be changed. For a version released by phase, the release percentage must increase with each phase. |
  | Description | The value can contain 1 to 500 characters and can be changed. |
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.73113289067677435684663921655524:50001231000000:2800:729504EEA570C5B506A2FFBD8233AF2F67B396D16C0D774325D5B49562B17106.png)
  - No manual review is required if you want to update phased release information.
  - After phased release information is updated, both new and existing users in the release scope can find the app version on AppGallery.

#### Canceling Phased Release

After your phased release request is approved, you can perform the following operations to cancel it:

1. In the upper right corner of the Version information page, click Cancel phased release.
2. Read the content in the displayed dialog box and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174618.23181818523403701515237938476686:50001231000000:2800:4EB2A6E73E64FCE4327E8239D651171549DA2787CEB1473E7DC915F8A1DA65A8.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174619.81283614001383659837219914795185:50001231000000:2800:6F8CC16496B1C5B4B489B4FFEBFD51850934AAACA33478AB95B1F8A9EA130C05.png)
  - No manual review is required if you want to cancel phased release.
  - After phased release is canceled, no users in the release scope can find the app version on AppGallery.

#### Checking the Phased Release History

You can view the phased release history in the **Release type information** area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174619.75487639043376916177438720522800:50001231000000:2800:8F90E8C2EA12D6F7EF04698AE034B0C9195BD01ADC3933BD541A5DC9E2602040.png)

#### Changing Phased Release to Full Release

#### Automatic Way

After the effective period of phased release ends, the version will be automatically released to all users.

#### Manual Way

You can click **Restore phased release** or **Update** in the upper right corner, and set **Release type** to **Full release** in the displayed dialog box to release the version in full mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174619.46466573609702691998857753536176:50001231000000:2800:9BFC0FAF8F6ED6B601F60A2E0D5DA9295255D566FD0E23E2B66999F29AEE23D0.png)

After a version is changed from phased release to full release, account holders, administrators, and app administrators will receive an email and an SMS notification. Developers outside the Chinese mainland will receive only an email.

#### Updating a Phased Release Version

On the phased release page, you can click **Update** in the upper right corner to update a phased release version. Do not click a full release version for update. The information in the **Release type information** area is the same as that in [Submitting a Phased Release Request](#section1252218167912).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174619.86577752249710579340082198660968:50001231000000:2800:546BB1E01B89BBBC675EA4AA4B784E0712EB7A2B3E1574AFBA84E954AF39CD4F.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174619.31375532072814987545735653988508:50001231000000:2800:D2EB8EB7150717708AE296718D0B50D4FCAA2ABFEBEDA569710E6314CD6091FF.png)

- An app can have only one released version for phased release.
- A phased release version can only be updated to a later phased release version. A full release version can be updated to a later phased release version or a full release version.
- If you need to update the full release version, change the phased release version to full release, or cancel the phased release first.

#### Rolling Back a Phased Release Version

Phased release versions do not support the rollback function.

#### Removing a Phased Release Version

- After phased release is canceled, the phased release version is removed immediately, without requiring manual review.

- After a full release version is approved for removal, its corresponding phased release version will also be removed.
