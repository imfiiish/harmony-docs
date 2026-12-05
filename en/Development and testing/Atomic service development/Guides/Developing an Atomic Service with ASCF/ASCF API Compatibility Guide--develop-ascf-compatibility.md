---
title: "ASCF API Compatibility Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-ascf-compatibility
fileName: develop-ascf-compatibility
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF"
updated: "2026-11-19 02:50:08"
---
# ASCF API Compatibility Guide

#### Compatibility

To mitigate cross-platform compatibility inconsistencies and enable efficient migration and development in the mini-program ecosystem, ASCF implements an enhanced version management policy. As the ASCF runtime capabilities continue to evolve, some APIs may behave differently across versions. You are advised to implement proper compatibility handling during integration. Existing features in older versions remain stable. New versions provide enhanced capabilities and optimizations while retaining backward compatibility.

You can follow the approaches described below for compatibility handling.

#### Setting the Minimum Runtime Version

To address the feature differences between earlier and later runtime versions, you can set a minimum required runtime version.

1. Open the **oh-package.json5** file in the **entry** directory of your project.
2. Change the minimum dependency version of the ASCF runtime.
3. Open the command terminal in the root directory of the project and run the following command to update dependencies:
  ```
  ohpm i
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/GIHS4MVkS-6-KV14KSznmA/en-us_image_0000002818315055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FAF32AA8A1D02C2FF6C186D47054B423B55E1BF65C78A3AF0996BDBF7AC2301)

After setting the minimum runtime version, you need to adapt to differences in some APIs. For example, for the [has.chooseMedia](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-video#haschoosemedia) API, the **duration** property returned is measured in milliseconds in ASCF runtime versions earlier than 2.0.1, and in seconds for version 2.0.1 and later.

```
  has.chooseMedia({
    count: 1,
    mediaType: ['video'],
    sourceType: ['album'],
    success: (res) => {
      // If the minimum runtime version is set to ^2.0.0, the duration of the selected video is measured in seconds.
      const videoDuration = res.tempFiles[0].duration;
      console.info('chooseMedia success, videoDuration:', videoDuration);
    }
  });
```

#### Version Compatibility Differences

| Difference | Versions Earlier Than 2.0.1 | 2.0.1 and Later Versions | Impact Scope |
| --- | --- | --- | --- |
| Video duration: **duration** | Unit: millisecond | Unit: second | [has.chooseMedia](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-video#haschoosemedia) [has.chooseVideo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-video#haschoosevideo) [has.getVideoInfo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-video#hasgetvideoinfo) |
| Return value of **MapContext.toScreenLocation** | Unit: px | Unit: vp | [MapContext.toScreenLocation](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-map#mapcontexttoscreenlocation) |
| Custom request header: **header** | The **data** is parsed based on the first **content-type** value. | The **data** is parsed based on the last **content-type** value. | [has.request](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-request#hasrequest) |
| TLS encryption protocol | The TLS 1.2 encryption protocol is not supported. | The TLS 1.2 encryption protocol is supported. | [has.request](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-request#hasrequest) |
| Return value for listening for privacy statement change events | The value is a JSON string and needs to be deserialized. | The value is of the object type. | **has.onPrivacyStateChanged** |
| Safe area on the portrait screen: **safeArea** | The safe area includes the bottom navigation bar. If you need to calculate the height for avoiding the bottom navigation bar, use the **indicatorHeight** field. | The safe area does not include the bottom navigation bar. | [has.getWindowInfo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-system-info#hasgetwindowinfo) [has.getSystemInfoSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-system-info#hasgetsysteminfosync) [has.getSystemInfo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-system-info#hasgetsysteminfo) |
| **iconPath** property of a marker | By default, the image is displayed in its original size. | By default, the image can be scaled based on the current screen density. | [map component](https://developer.huawei.com/consumer/en/doc/atomic-references/components-map#marker) |
| Default padding style | The left and right padding values are **0**. | If **size** is set to **mini**, the left and right padding values are **8px**. If **size** is set to **default**, the left and right padding values are **14px**. | [Button component](https://developer.huawei.com/consumer/en/doc/atomic-references/components-button) (when **open-type** is set to **getPhoneNumber**, **share**, **liveActivity**) |
