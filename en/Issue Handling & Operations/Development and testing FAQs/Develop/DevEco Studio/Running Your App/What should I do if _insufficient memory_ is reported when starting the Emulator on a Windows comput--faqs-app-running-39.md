---
title: "What should I do if 'insufficient memory' is reported when starting the Emulator on a Windows computer?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-39
fileName: faqs-app-running-39
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if "insufficient memory" is reported when starting the Emulator on a Windows computer?

**Symptom**

When the Emulator is started, the system displays a message indicating that the memory of the Windows computer is insufficient.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/NMkKoQSITRO9KmKbjhD1Ig/en-us_image_0000002427651109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EDA61E68A17A1EF8594EADC92D85F221545C37A6BCB6F6C4C1C86D18B5A2317)

**Solution**

1. Open Task Manager and choose the Details tab, right-click the table header and choose Select columns and select Commit size. Click the Commit size column to sort the processes, and close some processes with high commit size.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/84IJ1YJLT76-mmSuU5S6IQ/en-us_image_0000002394051450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC5753DD7AD05E04FE87D1D020508ED7FEF16D1BBD76F0F1F166200355F8C7B5)
2. Choose Task Manager > Performance > Memory and ensure that the remaining committed memory size is greater than the RAM size set for the Emulator.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/DLAHAFHNTmiY12S9n2SLIQ/en-us_image_0000002394211314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=83FAC4E589A3A44739B80C220ED01755515D868713DD597CC25310A7FDBCCFAF)
