---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-acl-overview-0000002394052270
fileName: agc-help-acl-overview-0000002394052270
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing ACL Permissions"
updated: "2026-07-16 01:36:20"
---
# Overview

ACL permissions are **system_basic** permissions that can be requested across levels by ordinary apps through the ACL mechanism. They are also known as restricted permissions. For details about each ACL permission, use cases, and recommended solutions, please refer to [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions).

If your app or atomic service needs to use ACL permissions, perform the following operations:

**Step 1:** **[Request ACL permissions.](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138)**

Request ACL permissions in AppGallery Connect, which will review the use cases of your app or atomic service to determine whether the requested permissions can be granted.

**Step 2:** **[Add ACL permissions to the profile.](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473)**

Once the ACL permissions are approved and granted to your app or atomic service, create a profile used for signing. The profile will contain all the ACL permissions that your app or atomic service has obtained.

**Step 3: [Declare permissions in the package configuration file.](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions)**

Add the permissions to the package configuration file.

All permissions declared in the package must be added to the profile. If the permissions used in your app or atomic service exceed the scope you requested, or the functions and scenarios that use the permissions are beyond the scope specified when you requested the permissions, debugging and release of your app or atomic service will be affected.
