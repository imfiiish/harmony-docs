---
title: "Release Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/release-guide-0000001270004757
fileName: release-guide-0000001270004757
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Release Guide

This document describes how to release an card ability.

#### **1. Ability Release**

Click **Release** on the navigation bar. On the page that is displayed, click **Release** to release an ability.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.81136670787878379655599141200377:50001231000000:2800:F1A1D0C3DB2B751E42A7E659C41A17B9F8541F24AEB66BC8EC71D06C51C27B7F.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.76128098872559040583409089022524:50001231000000:2800:6F11185FEB60E2E4657A4984D3B53B505ED38211FD719200D6F2D038987DCC69.png?needInitFileName=true?needInitFileName=true)

1.**Release** is displayed if your ability has not been released. Otherwise,**Upgrade** is displayed.

2. If you click **Save**, only the country and region information will be saved.

#### **2. Ability Upgrade**

Upgrade an ability in HUAWEI Ability Gallery.

1. Upgrade the RPK package.

a. Go to **Configure** > **Fulfillment**, re-upload the RPK package, and click **Save**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.91531178523330692484759492277517:50001231000000:2800:27872EDCED2087C3AAEB4F60AA7A56AA289D1C6BE070D1B4388BCC8FDF9C1AD6.png?needInitFileName=true?needInitFileName=true)

b. Go to **Test** and test the upgraded PRK package.

c. Go to **Release**, select the ability to be upgraded, and click **Update** in the upper right corner.

2. Upgrade ability information.

a. Go to **Configure**, modify information about the ability to be upgraded, and click Save.

b. Go to **Test** and test the ability.

c. Go to **Release**, select the ability to be upgraded, and click **Update** in the upper right corner.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162846.64178088221667748168580709176952:50001231000000:2800:0FC96E5F1B7FE14ED0D4D301EBCDF0F325723BA512044B37E214A68810C33D83.png?needInitFileName=true?needInitFileName=true)

#### **3. Checklist Before Ability Submission**

Before submitting your ability on the console, ensure that:

1. Basic ability information, including the name, description, version description, category, and icon, meets the requirements.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.62952559216067456576610337582287:50001231000000:2800:924337A7CB512D1E720AFF3229543B4A6020DED3FA614BDF31C5B4415B3E08DE.png?needInitFileName=true?needInitFileName=true)

a. The name of a card in SmartCare must contain the app name, but the name of an instant service in Global Search cannot contain an app name.

Example:

**Huawei Video** as the name of a card in SmartCare and **Follow TV Series** as the name of an instant service in Global Search

b. The icon must be placed on a square bottom plate.

c. The ability description must contain brief introduction of the functions and usage of your ability.

For details, please refer to [Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-release-0000001270004733#EN-US_TOPIC_0000001270004733__li3706553161210)

2. The ability intent, triggering mode, information configuration, and ability display meet the requirements.

For details, please refer to [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817)

3. If your ability has been submitted and rejected due to problems found in the previous test review, all problems have been rectified.

Pay attention to the following when you use the test tool:

You need to use HUAWEI Ability Test Tool to scan the test QR code and enter an intent as a keyword to search for desired information, and check the associated app after the jump.

For details, please refer to [App Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-guide-0000001270084925#EN-US_TOPIC_0000001270084925__p8060118).

#### **4. Version Management**

Go to **Version**. The version management page is displayed.

You can select an earlier version and perform rollback.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.18493947663593281995114043367729:50001231000000:2800:9FE89B980CE810F0407066E5A5ECDB8CECBB523533FC14E376EFC12C9A43D9CA.png?needInitFileName=true?needInitFileName=true)

#### **5. Ability Management**

(1) To view the review result and comments, go to **Ability information** > **Review comment**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.40420500689907232705462894556570:50001231000000:2800:06EDE6CAD9A411D5A0B612A99E57C494C40082AE971F915E516C19A4098E88CB.png?needInitFileName=true?needInitFileName=true)

(2) You can edit, delete, withdraw, or remove an ability on the home page of HUAWEI Ability Gallery.

Click **Remove** to remove a released ability.

Click**Withdraw** to withdraw an ability review request.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.27944769612833071736649197261781:50001231000000:2800:B1462E23D3830FE6E395BDFA6A06304B3251B41A6ECE8BBE8E8607308ECEF1BC.png?needInitFileName=true?needInitFileName=true)
