---
title: "Personal Data Processing Statement"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-personal-data
fileName: performance-analysis-kit-personal-data
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit"
updated: "2026-12-02 11:52:52"
---
# Personal Data Processing Statement

This document describes the processing of personal data where Huawei acts as the data processor and the developer acts as the data controller for end-user data. It covers the following:

- A list of personal data processed by Huawei.
- Guidance on how developers can help end users exercise control over their data.

#### List of Personal Data Processed by Huawei

Last modified: April 17, 2026

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| Fault logs | Fault logs generated when faults such as memory leaks occur during app use, which are used to identify the causes of faults. | Fault logs are stored on the server for no more than one month and are automatically deleted after the retention period expires. |
| Device information (including the product model, version number, app UUID, app name, app version number, and other information) | - Used to record whether the app has consented to or opted out of fault log collection. - Used to help identify the cause of a fault when a fault occurs in the app. | Device information is stored on the server for no more than six months and is automatically deleted after the retention period expires. |

#### Guidance on How Developers Can Help End Users Exercise Control Over Their Data

- How to delete end-user data
  Fault logs are stored for no more than one month, and device information is stored for no more than six months. Server data is automatically deleted after the applicable retention period expires.
- How to export end-user data
  Not applicable.
