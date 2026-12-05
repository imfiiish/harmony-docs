---
title: "About Exporting and Importing a Key in Ciphertext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-wrap-key-overview
fileName: huks-wrap-key-overview
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Exporting and Importing a Key in Ciphertext"
updated: "2026-12-02 11:53:32"
---
# About Exporting and Importing a Key in Ciphertext

Since API version 20, the capability of exporting and importing a key in ciphertext is added to HUKS so that keys can be retained after an application is uninstalled.

When an application is uninstalled, the keys stored in HUKS are cleared. This capability allows you to export keys in ciphertext before uninstalling the app and import the encrypted keys after reinstalling the app. In this way, the keys can be retained after the app is uninstalled.

- The capability of exporting and importing a key in ciphertext is supported only on mobile phones, tablets, PCs/2-in-1 devices, and wearables.
- To export a key in ciphertext, you must allow key export in ciphertext when generating the key.
- The encrypted key can be imported only to the same application on the same device.
- The capability of exporting and importing a key in ciphertext is supported for Group Key Overview. If a common key is exported and a group key is specified during import, the TUI PIN needs to be authenticated. In other cases, the key can be directly imported.
