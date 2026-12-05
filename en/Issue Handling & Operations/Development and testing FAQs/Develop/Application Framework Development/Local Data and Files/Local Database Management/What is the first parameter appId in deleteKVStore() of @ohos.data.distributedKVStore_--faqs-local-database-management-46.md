---
title: "What is the first parameter appId in deleteKVStore() of @ohos.data.distributedKVStore?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-46
fileName: faqs-local-database-management-46
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:47:00"
---
# What is the first parameter appId in deleteKVStore() of @ohos.data.distributedKVStore?

**appId** specifies the bundle name of the application. To obtain the value of **appId**, call [bundleManager.getBundleInfoForSelf()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself) to obtain **BundleInfo**. The value of **appId** is contained in the **signatureInfo** attribute of the **BundleInfo** object.
