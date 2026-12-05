---
title: "How do I export native APIs from multiple xxx.d.ts files?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-63
fileName: faqs-ndk-63
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:02"
---
# How do I export native APIs from multiple xxx.d.ts files?

**Question**

The C++ library is large and a large number of APIs need to be exposed. Can I split the C++ library into multiple .d.ts files and export the APIs?

**Answer**

The **types** field in **oh-package.json5** can specify only one value. To solve the problem, you can define all the APIs in a file and then re-export them from your main file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/na2jnzrESDKh-AeJNxH0yA/en-us_image_0000002194318472.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=D256CFB562EEA3E527CE00E48F69A5C732A0FCE86E9D3DAFA5B96C94C541AFAF)

Do as follows:

Declare all the native APIs in the **index1.d.ts** file, and then use the **index.d.ts** file to re-export the APIs to ArkTS.

Export APIs from the **index1.d.ts** file.

```
export const sub: (a: number, b: number) => number;
```

Re-export the APIs in the **index.d.ts** file.

```
export {sub} from './index1'
export const add: (a: number, b: number) => number;
```
