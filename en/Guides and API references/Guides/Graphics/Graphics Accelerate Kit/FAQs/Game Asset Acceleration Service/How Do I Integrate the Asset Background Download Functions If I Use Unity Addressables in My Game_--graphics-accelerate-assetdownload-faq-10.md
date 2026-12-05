---
title: "How Do I Integrate the Asset Background Download Functions If I Use Unity Addressables in My Game?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-10
fileName: graphics-accelerate-assetdownload-faq-10
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# How Do I Integrate the Asset Background Download Functions If I Use Unity Addressables in My Game?

The Addressables asset loading mechanism determines whether assets have been downloaded based on Addressables cache files. If an asset has not been downloaded, the asset background download functions can be used to download the asset to the cache directory of Addressables. The integration procedure is as follows:

- In the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) lifecycle function for downloading the game asset:
  1. Download the Addressables asset index hash file from the remote server and compare it with the local Addressables hash file.
  2. If the hash values are different, it indicates the presence of assets for hot update. Prepare for the asset update by downloading the Addressables asset index file **catalog.json** from the remote server.
  3. Parse the key fields in the remote **catalog.json** file and local **catalog.json** file based on the catalog parsing rules (as implemented in **ContentCatalogData.cs** within the Addressables source code), compare these fields, and then obtain the list of assets to be downloaded.
  4. Convert the list of assets to be downloaded into the [AssetDownloadConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadconfig) object and return it to the system.
  5. Save the **catalog.json**, **catalog.hash**, and **GroupData.json** files to the Addressables target directory. The following directory is for your reference:
    ```
    /data/app/el2/<USERID>/base/<PACKAGENAME>/haps/entry/files/com.unity.addressables
    ```
- In the [onBackgroundDownloadSucceeded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadsucceeded) lifecycle function for downloading the game asset:
  Move downloaded asset files to the Addressables cache directory based on the Addressables cache file rules. The cache directory is as follows:
  ```
  // Cache directory: {Cache root directory}/{Asset name}/{Asset hash value}
  /data/app/el2/<USERID>/base/<PACKAGENAME>/haps/entry/files/TuanjieCache/Shared/feda8eb785f66e8cbfd86bda86dd111e/d73e91fc7611459d41ea88e823492c08
  ```
