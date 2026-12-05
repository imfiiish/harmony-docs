---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-speech-introduction
fileName: core-speech-introduction
lang: en
section: "Guides and API references > Guides > AI > Core Speech Kit"
updated: "2026-12-02 11:46:36"
---
# About This Kit

Core Speech Kit integrates basic AI voice capabilities, including text-to-speech (supported by the TextToSpeech module) and speech recognition (supported by the SpeechRecognizer module). It facilitates user interaction with devices by enabling real-time conversion between spoken language and written text.

#### Use Cases

- Text-to-speech: Synthesizes a text containing a maximum of 10,000 characters into speech and plays the speech. For details about the implementation effect, please refer to [TextReader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/speech-textreader-guide).
- Speech recognition: Converts a piece of audio information (no more than 60s in short speech mode and no more than 8 hours in long speech mode) into text. You can convert a PCM audio file or real-time audio into text. For details about the implementation effect, please refer to [AICaption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/speech-aicaption-guide).

#### Constraints

#### Supported Devices

Phones, tablets, and PCs/2-in-1 devices.

#### Supported Country/Region

Currently, this kit is available only in the Chinese mainland.

#### Restrictions on Capabilities

| AI Capability | Constraint |
| --- | --- |
| Text-to-speech | - Supported languages: Chinese and English (Simplified Chinese, Traditional Chinese, and English within a Chinese context). - Supported timbre types: Ling Xiaoshan female voice, Laura female voice for English (US), and Ling Feizhe male voice. - Text length: no more than 10,000 characters |
| Speech recognition | - Supported language: Mandarin Chinese - Supported model type: offline - Speech duration: no more than 60s in short speech mode and no more than 8 hours in long speech mode |

#### Emulator Support

This kit supports emulators since version 6.0.0(20).

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).
