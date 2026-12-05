---
title: "AI中英文语义分词功能"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/natural-language-kit-faq-0001
fileName: natural-language-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 自然语言理解（Natural Language） > 常见问题"
updated: "2026-10-27 03:14:35"
---
# AI中英文语义分词功能

**Q：使用分词功能，中文是正常分词的，英文分词异常，英文分词是简单按照空格分词，如下：**

```
let result = await textProcessing.getWordSegment('Storage specifications refer to capacity before formatting. Actual formatted capacity will be less.');
```

返回结果：

```
[{"word":"Storage","wordTag":"n"},{"word":" ","wordTag":"w"},{"word":"specifications","wordTag":"d"},{"word":" ","wordTag":"w"},{"word":"refer","wordTag":"v"},{"word":" ","wordTag":"w"},{"word":"to","wordTag":"pba"},{"word":" ","wordTag":"w"},{"word":"capacity","wordTag":"n"},{"word":" ","wordTag":"w"},{"word":"before","wordTag":"p"},{"word":" ","wordTag":"w"},{"word":"formatting","wordTag":"a"},{"word":".","wordTag":"wj"},{"word":" ","wordTag":"w"},{"word":"Actual","wordTag":"a"},{"word":" ","wordTag":"w"},{"word":"formatted","wordTag":"n"},{"word":" ","wordTag":"w"},{"word":"capacity","wordTag":"n"},{"word":" ","wordTag":"w"},{"word":"will","wordTag":"nrf"},{"word":" ","wordTag":"w"},{"word":"be","wordTag":"vshi"},{"word":" ","wordTag":"w"},{"word":"less","wordTag":"rzs"},{"word":".","wordTag":"wj"}]
```

**A**：[Natural Language Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/natural-language-introduction)（自然语言理解服务）提供[分词](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/natural-language-getwordsegmentation)能力，可以将一段文本切分成独立的词语单元，识别出句子中的每个词汇。支持的语言：简体中文、英文、繁体中文。中文会一定程度上进行语义上分词，目前英文分词仅支持以空格进行分词。
