---
title: "Analytics FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-analyzedata-faq-0000001100319956
fileName: agc-help-analyzedata-faq-0000001100319956
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Checking App Analytics Reports > Android Apps"
updated: "2025-04-03 07:09:37"
---
# Analytics FAQs

#### General FAQs

#### When are app analytics reports updated?

For the China site, reports are updated at about 10:00. For other sites, reports are updated at about 17:00. The update may be occasionally delayed due to unstable environment. For any exceptions, Huawei operations personnel will inform you in advance.

#### In all app analytics reports, is the statistical time of each country/region Beijing time (UTC+08:00) or the local time?

The data collection time of each country or region is the time of the corresponding site. For example, if the data of the UK is reported to the Germany site, the time of the Germany site is used.

#### In all app analytics reports, by what dimension is data reported?

Data is reported by service region, that is, the country or region that the user has set under **Me** > **Settings** on AppGallery. For example, if a user is located in China, but has set **Country/Region** to **Russia**, their data will be regarded as being reported from Russia.

#### Overview

#### On the **Overview** page, does **In-app purchase amount** indicate the amount before or after revenue sharing?

The parameter indicates the amount before revenue sharing, that is, the original order payment amount.

#### On the **Overview** page, why does the number of uninstalls exceed the number of new downloads?

The number of uninstalls indicates all uninstalls detected by AppGallery from devices, including uninstalls of apps from other app stores. In future updates, uninstalls of apps on AppGallery will be available.

#### Distribution Analysis

#### In the **Downloads & installs** report, what do the **Total** and **Percentage** axes in the chart indicate?

The **Total** axis on the left displays indicators that are measured by integer, such as **New downloads** and **Total downloads**.

As shown in the following figure, after you select **New downloads**, the value range is displayed on the **Total** axis and each point on the line in the chart indicates the number of new downloads on the current day. For example, the number of new downloads on May 9, 2020 is 481.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250403143955.49158326266422443056657446988079:50001231000000:2800:3E091A415C96749829F1C39CCA6C0ECB37BEB8CF7AACA435AF09045989273B76.png)

The **Percentage** axis on the right displays indicators that are measured by percentage, such as **CTR** (click-through rate) and **Installation success rate**.

As shown in the following figure, after you select **CTR**, the **Percentage** axis displays the percentage range, and each point on the line in the chart indicates the CTR on the current day. For example, the CTR on May 9, 2020 is 50.02%.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250403143955.41503887972833103073185296834488:50001231000000:2800:C527973DF01A27D2CD21632A0B17C700C603EB6525C65FEFBB9EAA7850F33C10.png)

#### How are apps of the same category classified in the **Downloads & installs** report under **App analytics**?

Apps are categorized based on the level-2 category that you have set during app release. In the future, apps may be categorized based on the level-3 category.

#### Which time zone is used for data filtering in the **In-App Purchases** report under **App analytics**?

In the **In-App Purchases** report, the time used for filtering is the local time, but the data stored on the server is saved by the server time, that is, the time of the site for data storage.

#### Why is the **Payment amount** indicator in the **In-App Purchases** report under **App analytics** inconsistent with that in the revenue data of the financial report?

The statistical dimension in the **In-App Purchases** report is cash and coupon. The transaction amount in the financial report is only the cash amount, which is less than the amount in the **In-App Purchases** report.

#### In the **Downloads & installs** report under **App analytics**, why does the number of successful updates exceed the number of new downloads after an APK update?

The number of successful updates refers to the number of times that users updated the app through AppGallery. All updates from AppGallery are counted, even if the app was downloaded from another channel, for example, Google Play Store.
