---
title: "Card Jump Development Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-jump-0000001225604796
fileName: card-jump-0000001225604796
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Card Jump Development Guide

Huawei quick app engine provides the system.router module for cards to call to perform page routing operations. The module supports a series of APIs such as router.push. For details, see [Router](https://developer.huawei.com/consumer/en/doc/development/quickApp-References/quickapp-api-router). The router.push(OBJECT) interface provides the capability of jumping to a page in an app. This interface is used to jump to a specified HTTP/HTTPS page, quick app, or app based on the transferred URI. The following describes the scenario of jumping to an app. See the [input parameters of the push interface](https://developer.huawei.com/consumer/en/doc/development/quickApp-References/quickapp-api-router).

#### **1. Jumping to an App**

To implement the jump to an app, you must have configured the intent-filter for receiving deep links, and obtained the corresponding page link. For details about the deep link, see [Create Deep Links to App Content](https://developer.android.com/training/app-links/deep-linking).

It is difficult to determine whether the target app is installed on the current device or whether the installed app version supports deep link receiving. Therefore, protection logic needs to be added before app redirection. If no app meets the requirements, a card can jump to HUAWEI AppGallery to guide app installation. The following is sample logic:

1. If the minimum engine version is 1050 or later, you can call the app.getPackageInfo(OBJECT) interface to obtain the information about the target app on the device and determine whether the target app supports deep links.
2. If the minimum engine version is earlier than 1050, you can call the pkg.hasInstalled(OBJECT) interface to check whether the target app is installed, but cannot obtain the target app version. The CP may determine whether to jump to the app.
3. If the target app supports deep links, call the push interface and enter the link configured for the target app in the uri field for jump.

The format of the data returned by the getPackageInfo interface is as follows:

The parameters returned upon success are as follows：

| Parameter | Type | Description |
| --- | --- | --- |
| versionName | String | App version name. |
| versionCode | number | App version number. |
| signatures | List | App signature list. The signature belongs to the data publisher and is encrypted using SHA-256. |

The parameters returned upon a failure are as follows：

| Error Code | Description |
| --- | --- |
| 200 | Common error. |
| 202 | Parameter error. |
| 1000 | The app is not installed. |

Sample code:

// Add the following configuration to the <script> on the page where the interface will be called.

import app from '@system.app' or var app = require("@system.app")

import router from '@system.router' or var router = require("@system.router")

import pkg from '@system.package' or var pkg = require("@system.package")

```
// Add the following configuration to the <script> part on the interface call page.
import app from "@system.app"; //or var app = require("@system.app")
import router from "@system.router"; //or var router = require("@system.router")
import pkg from "@system.package"; //or var pkg = require("@system.package")
// Check whether the app of a correct version has been installed. Otherwise, the system guides the user to the app details page on HUAWEI AppGallery.
try {
  app.getPackageInfo({
    packageName: "com.xxxx", // Target app package name.
    success: function(data) {
      // The app has been installed, but the version is incorrect. The system guides the user to HUAWEI AppGallery for installation.
      if (data.versionCode < deeplinkEnableVersionCode) { // deeplinkEnableVersionCode: Target app required min versioncode.
        router.push({ uri: "appmarket://details?id=pkgName" });
      }
    },
    fail: function(errormsg, errorcode) {
      // The app is not installed. The system guides the user to HUAWEI AppGallery for installation.
      router.push({ uri: "appmarket://details?id=pkgName" });
    }
  });
} catch (error) {
  // Use the following logic when the engine version is earlier than 1060.
  pkg.hasInstalled({
    package: "com.xxxx",
success: function(data) {
// The interface is called successfully. The CP can determine whether to perform app redirection based on the site requirements.
      console.log("handling success: " + data.result);
    },
    fail: function(data, code) {
      // The app is not installed. The system guides the user to HUAWEI AppGallery for installation.
      router.push({ uri: "appmarket://details?id=pkgName" });
    }
  })
      };
```

#### **2. Jumping to a Quick App**

The target quick app has been released to AppGallery, and the corresponding page link has been obtained. For details about the deep link, see [Create Deep Links to App Content](https://developer.android.com/training/app-links/deep-linking).

Before the jump, check whether the version of the quick app engine on the current device meets the minimum version requirement of the target quick app. If the version does not meet the requirements, jump to the HTML page or continue to jump to the quick app center to guide user upgrade. The following is sample logic:

1. Call the device.getInfo interface of the engine to obtain the value of platformVersionCode of the device and compare it with the minimum engine version of the target quick app.
2. If the engine version number on the device is earlier than the minimum engine version number required by the quick app, jump to the low-priority HTML5 link.

Sample code:

```
   try {
                device.getInfo({
                    success: function (deviceInfo) {
                        if (deviceInfo.platformVersionCode < quickApp.minPlatformVersion) {
                            // Jump to the web page or other low-priority links.
                        } else {
                            router.push({
                                uri:  quickApp.url
                            });
                        }
                    },
                    fail: function (ret) {
                        resolve(-1);
                    }
                })
            } catch (error) {
                resolve(-1);
            }
```

#### **3. Jumping to an HTML5 Link**

Sample code:

```
  router.push({
                                uri:H5Url
                            });
```
