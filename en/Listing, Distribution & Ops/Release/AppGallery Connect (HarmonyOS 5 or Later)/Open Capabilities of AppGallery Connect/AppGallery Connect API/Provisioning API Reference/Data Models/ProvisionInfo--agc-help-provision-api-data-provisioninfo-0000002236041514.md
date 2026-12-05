---
title: "ProvisionInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-provisioninfo-0000002236041514
fileName: agc-help-provision-api-data-provisioninfo-0000002236041514
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# ProvisionInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| id | No | String(32) | Profile ID. |
| provisionName | No | String(256) | Profile name. |
| provisionType | No | Integer(32) | Profile type. The options are as follows: **1**: debug**2**: release |
| certName | No | String(100) | Certificate name. |
| deviceList | No | List<[DeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-deviceinfo-0000002271000697)> | List of associated debugging devices. |
| aclPermissionList | No | List<String> | List of restricted ACL permissions. The array can contain no more than 1000 elements. NOTE: This parameter is available only to apps that have passed the review of **restricted ACL permissions**. For details about how to request restricted ACL permissions, please refer to step 4 in [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278). |
| aclPermissionAuditState | No | Integer(32) | Restricted ACL permission review status. NOTE: This parameter is available only to apps that have passed the review of **restricted ACL permissions**. For details about how to request restricted ACL permissions, please refer to step 4 in [Requesting a Debug Profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278). |
| provisionDownloadUrl | No | String | Profile download URL. |
| updateTime | No | Integer(64) | Profile update time. |
| expireTime | No | Integer(64) | Profile expiration time. |
| appId | No | string | App ID. |
