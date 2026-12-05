---
title: "How do I reference an externally compiled .so library file in a HAR or HSP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-6
fileName: faqs-package-structure-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:20"
---
# How do I reference an externally compiled .so library file in a HAR or HSP?

1. Depending on the device type, place the .so library file in the corresponding directory of the HAR or HSP: libs/arm64-v8a for the arm64-v8a type, libs/armeabi-v7a for armeabi-v7a type, and libs/x86_64 for the x86 emulator type.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/7UQAIUeLSce4RCf88CVr5Q/en-us_image_0000002194158696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=F05C2ABE4C69A7EE275495899FE5D118EBDA6891EADA4AA7B32D47C70212F9DF)
2. Link the .so library file in the CMakeLists.txt file in src/main/cpp. For example: target_link_libraries (entry PUBLIC libxxx).
