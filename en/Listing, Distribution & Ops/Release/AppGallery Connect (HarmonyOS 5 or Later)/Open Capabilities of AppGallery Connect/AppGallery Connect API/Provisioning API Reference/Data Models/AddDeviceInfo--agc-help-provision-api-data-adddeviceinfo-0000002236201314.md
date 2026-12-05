---
title: "AddDeviceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-adddeviceinfo-0000002236201314
fileName: agc-help-provision-api-data-adddeviceinfo-0000002236201314
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# AddDeviceInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| deviceName | Yes | String(100) | Device name. |
| udid | Yes | String(64) | UDID. |
| deviceType | Yes | Integer(32) | Device type. The options are as follows: **1**: sports watch**2**: smart watch**4**: mobile phone**5**: tablet**8**: Vision**19**: PC/2-in-1 device |
