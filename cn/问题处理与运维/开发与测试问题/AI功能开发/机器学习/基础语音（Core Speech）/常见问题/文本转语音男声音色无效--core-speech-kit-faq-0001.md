---
title: "文本转语音男声音色无效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/core-speech-kit-faq-0001
fileName: core-speech-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 基础语音（Core Speech） > 常见问题"
updated: "2026-11-11 10:32:40"
---
# 文本转语音男声音色无效

**Q：文本转语音功能中男声音色调用失败，日志如下：**

```
[{"language":"zh_CN","person":21,"style":"interaction-broadcast","status":"GA","gender":"Male","description":"中文 凌飞哲男声"}]
```

**A**：原因分析："status":"GA"表示该音色未下载，导致文本转语音功能无法使用。

可参考：[VoiceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hms-ai-texttospeech#voiceinfo)的status参数：

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| status | string | 否 | 是 | 音色模型状态 'GA'：音色可下载。 'INSTALLED'：音色已下载。 'EOM'：音色不可用。 起始版本：5.1.1(19) |

其中'GA'表示音色可下载；

需下载该音色资源，参考：[textToSpeech.downloadVoice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hms-ai-texttospeech#texttospeechdownloadvoice)。
