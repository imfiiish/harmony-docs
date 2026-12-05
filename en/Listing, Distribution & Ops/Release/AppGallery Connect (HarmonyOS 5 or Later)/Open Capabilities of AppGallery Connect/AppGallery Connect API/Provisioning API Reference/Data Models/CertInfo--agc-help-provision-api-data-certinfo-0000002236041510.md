---
title: "CertInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-provision-api-data-certinfo-0000002236041510
fileName: agc-help-provision-api-data-certinfo-0000002236041510
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Provisioning API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# CertInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| id | No | String | Certificate ID. |
| certName | No | String(256) | Certificate name. |
| certType | No | Integer(32) | Certificate type. The options are as follows: **1**: debug**2**: release |
| createTime | No | Integer(64) | Certificate creation time. |
| expireTime | No | Integer(64) | Certificate expiration time. |
| certDownloadUrl | No | String | Certificate download URL. The URL is valid within 5 minutes. |
