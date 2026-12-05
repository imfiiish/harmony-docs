---
title: "LocalAudioInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioinfo-csharp-native-0000002358963764
fileName: gamemme-localaudioinfo-csharp-native-0000002358963764
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 效果音播放"
updated: "2026-10-26 08:59:41"
---
# LocalAudioInfo

| Class Info |
| --- |
| public class LocalAudioInfo 播放本地音效文件参数对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| SoundId | int | Mandatory | 音效ID，大于等于0，随机生成。 |
| FilePath | string | Mandatory | 音效文件路径。 |
| Loop | int | Optional | 音效文件循环播放次数，大于等于0，默认值0表示无限循环。 |
| Volume | int | Optional | 音效音量系数，取值范围[0, 100]，默认值100。 |
