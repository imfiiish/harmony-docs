---
title: "Quality Reports"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-quality-report-0000001146718721
fileName: agc-help-quality-report-0000001146718721
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Checking App Analytics Reports > Android Apps"
updated: "2025-04-03 07:09:37"
---
# Quality Reports

#### Installation Failures

#### Overview

Sign in to AppGallery Connect and click **App analytics**. Click an app, and go to **Quality analysis** > **Installation failures**.

The **Installation failures** report provides data such as **Affected devices**, **Failed installations**, and result code counts, and supports report download.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250403143954.24226338747685085229223134707896:50001231000000:2800:4BE3AAE0173BD0634489D6C82CDDEED1D10ED8F9416732C1A9F77F279C1A871A.png)

- Click View by and choose whether to display the detailed data of your app by Device model, Download type, Country/Region, or App version.
- Click Add filter to filter installation failure data by device model, download type, country/region, or app version.
- Select a period in the upper right corner to query only data in the specified period. You can select a preset period (such as Last 7 days) or customize a period (no longer than 180 days).
- Select an indicator (such as Affected devices or Failed installations) from Indicator to view the line chart or bar chart of the indicator. You can also drag the time bar at the bottom to adjust the time range.

#### Indicators

| Indicator | Description |
| --- | --- |
| Result code | Result code returned when the installation failed. For details, please refer to [Android official source code](https://github.com/aosp-mirror/platform_frameworks_base/blob/master/core/java/android/content/pm/PackageManager.java) (INSTALL_FAILED_* part). |
| Cause | Cause of the installation failure. |
| Affected devices | Number of devices on which installation failed within the period. |
| Rate of affected devices | Rate of devices on which installation failed within the period. |
| Failed installations | Number of installation failures within the period. |
| Rate of failed installations | Rate of installation failures within the period. |
