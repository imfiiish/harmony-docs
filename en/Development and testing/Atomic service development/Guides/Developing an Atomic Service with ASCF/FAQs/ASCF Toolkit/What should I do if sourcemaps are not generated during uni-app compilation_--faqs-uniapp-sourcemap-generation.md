---
title: "What should I do if sourcemaps are not generated during uni-app compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-uniapp-sourcemap-generation
fileName: faqs-uniapp-sourcemap-generation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:16"
---
# What should I do if sourcemaps are not generated during uni-app compilation?

**Symptom**

During the compilation of a uni-app project, sourcemap files are not generated, which prevents developers from debugging the source code effectively.

**Solution**

For CLI compilation, set the following environment variables:

```
Windows (32-bit): set UNI_SOCKET_HOSTS=0.0.0.0 && set UNI_SOCKET_PORT=9876 && set UNI_SOCKET_ID=1
macOS: export UNI_SOCKET_HOSTS=0.0.0.0 && set UNI_SOCKET_PORT=9876 && set UNI_SOCKET_ID=1
```

The compilation output should then include sourcemaps as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/1MfO_RiYSTyqkZZfTeVrFw/en-us_image_0000002789195662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C1D68AE8FBB20D4D18C39DD3CE3ECA3B6A0E4F78E6FE623896EF431A76C422B)

For HBuilderX compilation, update to the latest IDE version.
