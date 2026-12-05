---
title: "How Do I Parse XML Files Corresponding to manifestUrl in the Huawei CDN Scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-5
fileName: graphics-accelerate-assetdownload-faq-5
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:20"
---
# How Do I Parse XML Files Corresponding to manifestUrl in the Huawei CDN Scenario?

You are advised to use [@ifbear/fast-xml-parser](https://ohpm.openharmony.cn/#/en/detail/@ifbear%2Ffast-xml-parser).

Install this package as a dependency.

```
$ ohpm install @ifbear/fast-xml-parser
```

Sample code:

```
import { XMLParser, XMLBuilder, XMLValidator } from "@ifbear/fast-xml-parser";

const parser = new XMLParser();
let jObj = parser.parse(XMLdata);
```
