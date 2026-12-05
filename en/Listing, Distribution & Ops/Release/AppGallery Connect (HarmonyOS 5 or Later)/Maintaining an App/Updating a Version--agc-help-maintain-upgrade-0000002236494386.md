---
title: "Updating a Version"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-upgrade-0000002236494386
fileName: agc-help-maintain-upgrade-0000002236494386
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Maintaining an App"
updated: "2025-11-05 09:46:14"
---
# Updating a Version

After an app is released, if you need to modify its release countries/regions or modify its package, submit a new version for review in AppGallery Connect. After the app version is approved, the latest app version will be displayed on AppGallery.

#### Before You Start

Prepare the update materials or information, for example, the new app package or visual assets.

#### Creating a New Version

You need to create a new app version before submitting it for review in AppGallery Connect.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Find your app from the list and click the version to be updated.
3. Click Update in the upper right corner. The New version - Draft menu appears in the navigation tree on the left.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174613.34726387370834538400206060770026:50001231000000:2800:84D2E48AC8C9C3418098EB5CBE87EF1CAAF50B358CE003D0E19135660FE4A8F3.png)
  If the last version has not been released, the **Update** button may not exist, and the **Version/Update** menu on the left is unavailable.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174613.19236115075923009085466324329126:50001231000000:2800:30E3BE8CFD06176E8EEB77CF2401FDB1939F8D4FDC89FB1E663C8AAC222CF4BE.png)

#### Updating App Information

To modify the app information, click **App information** on the navigation pane on the left. After the modification is complete, click **Next**.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174613.47498361279892714301162289464671:50001231000000:2800:00FC4DC31EEA6D290B94749D9151A0EA333707542E999BB08A4331346CE8204A.png)

#### Uploading the New App Package

On the **New version - Draft** page, click **Select version** under **App version**. In the displayed dialog box, click **Upload** to upload a local app package.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174613.81791268079254332335227703464153:50001231000000:2800:C6EAC8541DC6B4C11FB8D894EDB3F6121D840412AB0627696D50CB90089A732A.png)

Ensure that the version code of the uploaded app package is not earlier than that of the released version.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.62108564615548268974856438000571:50001231000000:2800:63DFE7AA72A65B002315E5C43D8C7BC180D1FF57ED1DE66B67FE7CD893AA87A7.png)

#### Selecting a Release Type

If the current version is released globally, choose to release the new version globally or by phase.

- For global release, select Full release for Release type.
- To roll out updates through phased release, select Phased release for Release type and set related parameters.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.21504651154956086806240449482777:50001231000000:2800:85A5580607F56D43A70FE51B3080A13D818D4F0466138CD19F08643E016CE76A.png)

#### Updating Other Information for Your App Version

You can also [update other information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-0000002235870050) for your app version.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.34876193120354582760261771505105:50001231000000:2800:60469ED6EB81BF7A7260D9B3735C2816B5698AE1E91588C77BF03E35549D7C20.png)

You cannot change the payment type of a released app directly. To change the payment type of a released app, remove and delete the app, and then release the app with the desired payment type.

#### Submitting Your App for Review

Confirm that all your release information is correct and click **Submit**.

- If the following message is displayed, confirm the version number, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.65538504374674435664186905527223:50001231000000:2800:474565BF13D01CB67E97209CA5D1980F4BB3BB426BB02899486F68F99FC5FAE8.png)
- If the following message is displayed, the version code of the uploaded app package is the same as that of the released version.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.41733595978866238818556377165672:50001231000000:2800:0D80CF0D8C199F578CC64A50E4BA727539C12A735882306B2BFAC47019845168.png)
  - If you do not want to change the version code, click OK. Note that if you do so, users who have already installed this version will not be able to update to the new one. In addition, the version update time displayed on AppGallery is still the release date of the currently available version.
  - If you want to change the version code, click Cancel, and upload the correct app package.
- If any other error codes are displayed, refer to Version Update Error Codes to learn about the causes and solutions.

After your request is submitted, the app status changes to **Reviewing**. The app will be successfully updated if the request is approved.

#### FAQs

#### What can I do if the app package signatures are inconsistent?

After you select an uploaded package in the **Select version** window and click **Submit**, the system immediately verifies the signature consistency. If the signature of the package you just submitted for review is different from that of the released version, a dialog box will be displayed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174614.02759004500720848106426744979184:50001231000000:2800:DDF05E3C403B3CC7FA2CA691F40C8A0598DF547062C23E5DA734C1BB9CBEE7C1.png)

**Package signature verification rules:**

- Before converting an app from phased-release to full-release, the system verifies the app's signature against the version currently available in full-release mode.
- If the version submitted for review is based on the version that has already been released to all users, its signature will be compared against that version.

**If the signatures are inconsistent:**

- If you need to change the app signature due to a lost key or other reasons, click OK to continue submitting the version for review.
- If the signature is inconsistent because you use an incorrect signature or upload an incorrect package, click Cancel or close the dialog box, open the Select version window, and click Upload to upload the app whose signature is the same as that of the released version.
