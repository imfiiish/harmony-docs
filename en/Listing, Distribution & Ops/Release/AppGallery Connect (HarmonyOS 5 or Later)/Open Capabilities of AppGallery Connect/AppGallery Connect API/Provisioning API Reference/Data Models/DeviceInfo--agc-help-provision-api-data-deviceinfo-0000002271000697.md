---
title: "DeviceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-deviceinfo-0000002271000697
fileName: agc-help-provision-api-data-deviceinfo-0000002271000697
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# DeviceInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| id | No | String(32) | Device ID. |
| deviceName | No | String(256) | Device name. |
| udid | No | String(64) | UDID. |
| deviceType | No | Integer(32) | Device type. The options are as follows: **1**: sports watch**2**: smart watch**4**: mobile phone**5**: tablet**8**: Vision**19**: PC/2-in-1 device |
| createTime | No | String(100) | Time when a device was created. UTC format: *yyyy-MM-dd*'T'*HH:mm:ss.SSSZZ* Example: **2024-06-14 11:55:28.676** |
