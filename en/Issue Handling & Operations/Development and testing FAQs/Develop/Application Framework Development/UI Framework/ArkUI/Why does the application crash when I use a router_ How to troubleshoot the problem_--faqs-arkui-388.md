---
title: "Why does the application crash when I use a router? How to troubleshoot the problem?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-388
fileName: faqs-arkui-388
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Why does the application crash when I use a router? How to troubleshoot the problem?

**Scenario 1**: A cyclic dependency occurs

**Symptom**

When **ohos.router** is used for redirection between page A in HAR1 and page B in HAR2, the application crashes due to mutual reference.

**Possible Causes**

When a router is used for redirection, cyclic dependency occurs due to mutual reference of HARs. As a result, the applications crashes.

**Solution**

Avoid cyclic dependency through dependency management during design. For example, you can use **Navigation** or **HMRouter** to manage routes. For temporary solutions, use the lazy mode to avoid cyclic dependency.

**Scenario 2**: The UIContext is not found

**Symptom**

**pushUrl** of the router crashes, and the error message "Error message: lnternal error.UI execution context not found. Error code: 100001." is displayed.

**Possible Causes**

When a router is used for redirection in an unclear context, for example, in a callback function called by native or other similar scenarios, the application crashes.

**Solution**

Use the router in a **UIContext**.

```
this.getUIContext().getRouter().pushUrl({
  url: 'login/UserNameLoginPage'
}, () => {
  this.getUIContext().getRouter().clear();
})
```

**Scenario 3**: Incorrect obfuscation usage

**Symptom**

**router.replace()** runs properly in debug mode but crashes in release mode.

**Possible Causes**

Check whether the obfuscation usage is correct. The correct example is as follows:

```
-enable-property-obfuscation
-enable-toplevel-obfuscation
-enable-filename-obfuscation
-enable-export-obfuscation
-keep
./src/main/ets/startup/\*\*
```

- Check whether the enable field in the build-profile.json5 file is set to true.
- Determine the build mode of the submodule.
- Check whether the enable field exists in the export or import class.
- Check whether the attributes in HAR are kept.

**Conclusion**

Scenario 1: **-keep filepath** does not affect the **-enable-filename-obfuscation** feature, the file name is still obfuscated.

Scenario 2: Attributes in HAR are set in **-keep**, but **-keep** cannot retain the HAR file.

**Suggestion**

Scenario 1: Configure obfuscation by using **-keep-file-name**, which supports name wildcards.

Scenario 2: In the **obfuscation-rules.txt** file, use **-keep ./oh_modules/har-name** to retain the corresponding HAR fille of the **oh_modules** folder.

For details about the usage of obfuscation, see [Common Issues with ArkGuard in Source Code Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-questions).
