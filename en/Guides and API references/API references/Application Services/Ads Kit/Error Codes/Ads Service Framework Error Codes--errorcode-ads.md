---
title: "Ads Service Framework Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads
fileName: errorcode-ads
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > Error Codes"
updated: "2026-12-02 11:54:47"
---
# Ads Service Framework Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 21800001 Internal System Error

**Error Message**

System internal error.

**Description**

An internal system error occurs (for example, failure to register or delete a JavaScript object of a Web component).

**Possible Causes**

Failed to connect to the OAID service.

**Procedure**

1. Restart the device and try again.
2. If the problem persists, contact technical support through Qidian QQ: 800183590 or the [manual customer service link](https://webpage.qidian.qq.com/qidian/chatv3/pc.html?linkType=1&env=ol&kfuin=2885820057&fid=365&key=646c4489e237ea477e85483a1791dfaa&cate=1&type=16&ftype=1&_type=wpa&qidian=true&waitTime=10005&clickid=ad71nq.wg8a2n.l1fu39si&callImType=1&delayTime=10&roleValue=1&roleData=474&translateSwitch=0&source=0&isLBS=0&isSsc=0&isCustomEntry=0&im_jump_from=v2_1) for troubleshooting. If the preceding methods fail to resolve the problem, submit it through [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354358694993&keyWord=Ads Kit)..

#### 21800003 Ad Loading Failure

**Error Message**

Failed to load the ad request.

**Description**

This error code is reported if loading the ad fails.

**Possible Causes**

1. The server does not have proper ad filling. Whether a device returns an ad depends on factors such as the ad floor price setting, user negative feedback blocking, or algorithm decisions. Therefore, it cannot be guaranteed that every request is filled.

**Procedure**

1. Check the network status.
2. Check whether the ad request parameters meet the requirements based on the API reference.
3. If a single device still cannot obtain an ad after multiple requests, test with multiple devices. If the problem persists, contact technical support through Qidian QQ: 800183590 or the [manual customer service link](https://webpage.qidian.qq.com/qidian/chatv3/pc.html?linkType=1&env=ol&kfuin=2885820057&fid=365&key=646c4489e237ea477e85483a1791dfaa&cate=1&type=16&ftype=1&_type=wpa&qidian=true&waitTime=10005&clickid=ad71nq.wg8a2n.l1fu39si&callImType=1&delayTime=10&roleValue=1&roleData=474&translateSwitch=0&source=0&isLBS=0&isSsc=0&isCustomEntry=0&im_jump_from=v2_1) for troubleshooting. If the preceding methods fail to resolve the problem, submit it through [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354358694993&keyWord=Ads Kit)..

#### 21800004 Ad Display Failure

**Error Message**

Failed to display the ad.

**Description**

This error code is reported if displaying the ad fails.

**Possible Causes**

The network connection is abnormal.

**Procedure**

Check the network status.

#### 21800005 Ad Data Parsing Failure

**Error Message**

Failed to parse the ad response.

**Description**

This error code is reported if ad data is failed to be parsed.

**Possible Causes**

Key attributes are missing or the structure of the ad response data is incorrect.

**Procedure**

Check the ad response data.
