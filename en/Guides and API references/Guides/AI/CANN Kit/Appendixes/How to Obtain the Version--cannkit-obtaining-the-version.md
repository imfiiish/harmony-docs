---
title: "How to Obtain the Version"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-obtaining-the-version
fileName: cannkit-obtaining-the-version
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Appendixes"
updated: "2026-12-02 11:46:39"
---
# How to Obtain the Version

You can use either of the following methods to obtain the CANN Kit version.

- Method 1: Use HDC commands.
  If your mobile phone is directly connected to a 2-in-1 computer, run the following command to obtain the **const.hiai.vendor.hiaiversion** attribute:
  ```
  hdc shell param get const.hiai.vendor.hiaiversion
  ```
- Method 2: Use the open API of CANN Kit. For details, see [HMS_HiAI_GetVersion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiai_getversion).
