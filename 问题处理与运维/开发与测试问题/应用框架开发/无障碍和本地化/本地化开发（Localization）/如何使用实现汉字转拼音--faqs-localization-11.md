---
title: "如何使用实现汉字转拼音"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-localization-11
fileName: faqs-localization-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 无障碍和本地化 > 本地化开发（Localization）"
updated: "2026-10-27 03:20:22"
---
# 如何使用实现汉字转拼音

可以通过Transliterator将汉字转成拼音。

参考代码如下：

```
import { i18n } from '@kit.LocalizationKit';

let transliterator = i18n.Transliterator.getInstance('Any-Latn');
let res: string = transliterator.transform('中国'); // res = 'zhōng guó'

// Remove voice parts
let voiceRemovedTransliterator = i18n.Transliterator.getInstance('Latin-ASCII');
let res2 = voiceRemovedTransliterator.transform(res);
console.info('去除声部后拼音为：',res2);
```

**参考链接**

[Transliterator](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-i18n#transliterator9)
