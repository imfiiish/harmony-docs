---
title: "文本转语音textToSpeech中onData未触发如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-core-speech-8
fileName: faqs-core-speech-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 基础语音（Core Speech）"
updated: "2026-10-27 03:14:34"
---
# 文本转语音textToSpeech中onData未触发如何解决

#### 问题现象

在文本转语音的textToSpeech监听中，onData回调未触发，相关的日志也未打印，如何解决？

#### 解决方案

参考文本转语音[SpeakParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/hms-ai-texttospeech#speakparams)合成播报音频流的extraParams参数，关于合成类型<'playType', number>的介绍如下：

- 0：仅合成不播报，返回音频流。
- 1：合成与播报不返回音频流。

不传参时默认为1。

若希望获取onData回调，需要设置'playType'为0。
