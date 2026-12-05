---
title: "Audio and Video Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-video-0000002630264564
fileName: games-universal-video-0000002630264564
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine > Core Game Module Adaptation"
updated: "2026-11-17 12:20:06"
---
# Audio and Video Adaptation

#### Audio

OHAudio is recommended for audio adaptation. OpenSL ES is not recommended. If OpenSL ES has been used, switch it to OHAudio by referring to [Switching from OpenSL ES to OHAudio (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/replace-opensles-by-ohaudio).

- For details about audio playback, please refer to (Recommended) Using OHAudio for Audio Playback (C/C++).
- For details about audio recording, please refer to Using OHAudio for Audio Recording (C/C++).

During adaptation, pay attention to the audio stream type used by the engine audio. It is recommended that the STREAM_USAGE_GAME audio stream be used for games. For details about common audio stream types, please refer to [Choosing the Right Recording Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-sourcetype-for-recording).

#### Video

Learn about the audio and video encoding and decoding services, especially the video part, by referring to [AVCodec Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcodec-kit-intro).

Decode in the engine to obtain the original pixel data rendered by the engine by referring to [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding).
