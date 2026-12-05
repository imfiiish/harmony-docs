---
title: "如何解析华为CDN场景下manifestUrl对应的xml文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-5
fileName: graphics-accelerate-assetdownload-faq-5
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏资源加速服务"
updated: "2026-11-30 07:05:14"
---
# 如何解析华为CDN场景下manifestUrl对应的xml文件

推荐使用[@ifbear/fast-xml-parser](https://ohpm.openharmony.cn/#/cn/detail/@ifbear%2Ffast-xml-parser)。

执行如下命令行，安装依赖。

```
$ ohpm install @ifbear/fast-xml-parser
```

示例代码：

```
import { XMLParser, XMLBuilder, XMLValidator } from "@ifbear/fast-xml-parser";

const parser = new XMLParser();
let jObj = parser.parse(XMLdata);
```
