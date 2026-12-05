---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-faq
fileName: enterprisespace-faq
lang: en
section: "Guides and API references > Guides > Application Services > Enterprise Space Kit"
updated: "2026-12-02 11:48:19"
---
# FAQs

#### What Should I Do If Compilation Fails?

**Symptom**

The "install failed due to grant request permissions failed" message is displayed, indicating that compilation fails as the signing certificate does not have the required permissions.

**Solution**

1. Ensure that the permissions are correctly configured in your app signature by referring to [Access Control Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/access-token-overview).
2. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### Apps in the Background Cannot Be Started or Are Terminated When I Switch to Another Workspace

**Symptom**

Apps in the background are frozen by the system when the workspace is switched. As a result, the apps cannot be started or are terminated.

**Possible Causes**

To prevent enterprise data leakage, apps in the background cannot access data in the foreground when the workspace is switched.

**Solution**

Call the [setLockdownExemptionApps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#setlockdownexemptionapps) API to add the apps to the exemption list to ensure that the apps can run properly in the background and will not be frozen.

#### In HarmonyOS 7.0 and earlier versions, in multi-user scenarios, the non-first user cannot create a domain account before enabling the workspace feature.

**Symptom**

In multi-user scenarios, if a non-first user creates a domain account and becomes an enterprise user before enabling the workspace feature, two enterprise workspaces will be created. In addition, the created enterprise workspace does not have the permission to send files outbound when the file transfer app is opened.

**Solution**

In HarmonyOS 7.0 and earlier versions, the enterprise digital workspace supports only the first workspace as the enterprise workspace. The non-first user cannot sign in to the domain account and enable the workspace feature to create two enterprise workspaces. If the non-first workspace is an enterprise workspace, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.
