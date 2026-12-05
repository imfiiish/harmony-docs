---
title: "Does AudioRenderer provide an API for seeking to a frame?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-7
fileName: faqs-audio-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:50"
---
# Does AudioRenderer provide an API for seeking to a frame?

The bottom layer of AudioRenderer does not support seeking to a specific frame. AudioRenderer starts playing after obtaining data proactively sent from the client. AvPlayer has a source, for example, a file, and therefore it supports frame seeking. You can use the **avPlayer.seek()** API to seek to the specified playback position. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state.

```
let seekTime: number = 1000
avPlayer.seek(seekTime,media.SeekMode.SEEK_PREV_SYNC)
```

**Reference**

[seek](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9)
