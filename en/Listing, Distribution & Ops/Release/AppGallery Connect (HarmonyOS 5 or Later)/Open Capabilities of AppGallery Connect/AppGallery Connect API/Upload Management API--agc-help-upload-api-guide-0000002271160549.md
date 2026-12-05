---
title: "Upload Management API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-guide-0000002271160549
fileName: agc-help-upload-api-guide-0000002271160549
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API"
updated: "2025-09-24 05:44:08"
---
# Upload Management API

After completing app information, you need to prepare related app files, such as the APP package, app icon, introduction image, and video file. Through the Upload Management API, app files can be uploaded from one server to another. Therefore, compared with app file upload in AppGallery Connect, uploading through the Upload Management API is faster and is not restricted by the network where your device is located.

**The upload process is as follows:**

1. Obtain the file upload URL.
  Before uploading a file, call the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294).
2. Upload the file.
  Call the [file upload API](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-file-0000002271160621) to upload the file to Huawei file server.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250924134408.13481028323464679126203931169903:50001231000000:2800:85EBEE5B581049646AFDFF156F9E5DA86410C5B3D64B5BF6948FC74578380760.png)

If the file size exceeds the upper limit allowed by the API, call the API for uploading a chunk.

**The chunk upload process is as follows:**

1. Call the API for initializing chunk information.
2. Call the API for obtaining chunk upload URLs using objectId and nspUploadId.
3. Call the API for uploading a chunk to upload the chunks to the obtained upload URLs.
4. After all chunks have been uploaded, call the API for merging chunks.
