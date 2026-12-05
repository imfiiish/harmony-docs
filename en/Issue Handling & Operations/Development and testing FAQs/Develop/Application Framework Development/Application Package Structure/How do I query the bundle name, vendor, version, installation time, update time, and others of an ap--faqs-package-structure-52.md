---
title: "How do I query the bundle name, vendor, version, installation time, update time, and others of an application package?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-52
fileName: faqs-package-structure-52
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# How do I query the bundle name, vendor, version, installation time, update time, and others of an application package?

Call **bundleManager.getBundleInfoForSelf()** to obtain the information about an application package, including the bundle name, vendor, and version information. Refer to the code snippet below.

```
import { bundleManager } from '@kit.AbilityKit';

// Apply to obtain BundleInfo and applicationInfo
let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION;

try {
  bundleManager.getBundleInfoForSelf(bundleFlags, (err, data) => {
    // Get the bundle name of the application itself
    const bundleName = data.name;
    // Get the version number of the application (versionCode)
    const versionCode = data.versionCode;
    // Get the version name of the application (versionName)
    const versionName = data.versionName;

    if (err) {
      console.error(`getBundleInfoForSelf failed: ${err.message}`);
    } else {
      console.info(`get bundleName successfully: ${bundleName}`);
      console.info(`get versionCode successfully: ${versionCode}`);
      console.info(`get versionName successfully: ${versionName}`);
      console.info(`getBundleInfoForSelf successfully: ${JSON.stringify(data)}`);
    }
  });
} catch (err) {
  console.error(`getBundleInfoForSelf failed: ${JSON.stringify(err)}`);
}
```

**Reference**

[bundleManager.getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself-1)
