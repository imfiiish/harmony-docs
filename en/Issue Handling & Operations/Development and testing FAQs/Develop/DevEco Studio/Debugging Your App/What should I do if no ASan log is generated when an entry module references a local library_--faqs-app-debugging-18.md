---
title: "What should I do if no ASan log is generated when an entry module references a local library?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-18
fileName: faqs-app-debugging-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:29"
---
# What should I do if no ASan log is generated when an entry module references a local library?

**Symptom**

When an entry module references a local library and the ASan option is selected, no ASan log is generated.

**Solution**

When an entry module references a local C++ library, set **arguments** to **-DOHOS_ENABLE_ASAN=ON** in the **build-profile.json5** file of the library module, so that the .so file is compiled in ASan mode.

```
{
  // ...
      "arguments": "-DOHOS_ENABLE_ASAN=ON",
      // ...
    }
  },
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/C62ULOtATnO80MmhKT2H0w/en-us_image_0000002194318360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=490A6FAD3EA3ED3548216AB965656162F336D6B4F4E21DCA0158514418D25BC8)
