---
title: "Configuring GMS/HMS Restrictions in the Multi-APK Version Release Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-gmshmsdependency-0000001110334192
fileName: agc-help-gmshmsdependency-0000001110334192
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing a Multi-APK Version"
updated: "2024-10-12 01:16:11"
---
# Configuring GMS/HMS Restrictions in the Multi-APK Version Release Scenario

When releasing a multi-APK app that supports one device type, you can configure whether each APK version has restrictions on GMS/HMS. Based on your configurations, the system will read GMS Core or HMS Core capabilities of a device to determine whether to distribute the APK to the device.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241010165254.80499156341933550925232277686995:50001231000000:2800:CA300289AA4D70398D6009ECAB96785CBF2F7CE505F0F42EF45A0321A299259C.png?needInitFileName=true?needInitFileName=true)

Currently, GMS/HMS restrictions can only be configured for mobile phone APKs.

#### Before You Start

[Release a multi-APK app that supports one device type](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-multiapk-singledevice-0000001099854864), configure other filter criteria for each APK, and complete app information for release in AppGallery Connect.

#### Configuring GMS/HMS Restrictions

Click **Manage packages** to upload multiple APKs and configure the GMS/HMS restrictions.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241010165254.11760188636900099215720924925327:50001231000000:2800:7206447717764010215322AA670DC4EB3F54423C1FB1E263DEFBFEF523563731.png?needInitFileName=true?needInitFileName=true)

**GMS/HMS restrictions** has the following options:

- Both/Not involved: Works on all Huawei phones.
- GMS devices only: Works on GMS or GMS+HMS Huawei phones, for example, models earlier than Huawei Mate 30.
- HMS devices only: Works on HMS Huawei phones, for example, Huawei Mate 30 and later models.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241010165254.14472075898793105743021778943484:50001231000000:2800:86969DAA693B980D075E5E26346363FA155A00F5E7CC17D8FCD28F5BF0C1547D.png?needInitFileName=true?needInitFileName=true)

- When multiple APKs are distributed only based on GMS/HMS restrictions, the distribution scopes of the APKs may overlap. For example, one APK supports only GMS Huawei phones, and the other APK supports all Huawei phones. You can also set different version codes for the APKs. Devices within the overlapping range will receive the APK with the highest version code. Otherwise, if the devices supported by each APK overlap and the version codes are the same, you cannot submit the APKs for review.
- If you select GMS devices only, the system will display a message indicating that your app cannot be released for Mate 30 or Mate 30 Pro. If you select HMS devices only, the system will display a message indicating that your app can be released only for Mate 30 and later models. Click OK.
