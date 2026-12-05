---
title: "What Can I Do If an API of Cloud Storage Fails to Be Called, the App Log Displays ''state':65', and the Upload Process Log Displays '404 Not Found'?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-faq-6
fileName: cloudfoundation-faq-6
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Foundation Kit FAQs > Cloud Storage"
updated: "2026-12-02 11:49:34"
---
# What Can I Do If an API of Cloud Storage Fails to Be Called, the App Log Displays ""state":65", and the Upload Process Log Displays "404 Not Found"?

**Problem**

When a specified cloud storage instance is initialized, an API (for example, **uploadFile**) of Cloud Storage fails to be called, and the following error messages are displayed:

- The app log displays ""state":65".
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/2EHq1b5OQxWoh7H7GryCOg/en-us_image_0000002800270290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=732898C101B5560C9A69A524FAD6943F5D93836EE19340D4DABC373ABECCF74C)
- The upload process log displays "404 Not Found". (You can set the **No filters** mode and search with keyword **C01C50**.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/ZgNv7hukRl2RRn039j_Kyg/en-us_image_0000002828550253.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E57E43ED45D98D83FB4B9571EDBA2D5DF5977D414A62A545EA1D1B6CF723B302)

**Solution**

This issue occurs because the specified storage instance does not exist on the cloud or the passed storage instance name is incorrect.

Ensure that the storage instance exists on the cloud and the passed storage instance name is the same as that on the cloud.
