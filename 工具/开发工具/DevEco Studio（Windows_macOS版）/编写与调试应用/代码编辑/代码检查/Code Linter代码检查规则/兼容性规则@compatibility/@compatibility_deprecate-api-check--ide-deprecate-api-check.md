---
title: "@compatibility/deprecate-api-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deprecate-api-check
fileName: ide-deprecate-api-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 兼容性规则@compatibility"
updated: "2026-11-28 01:34:32"
---
# @compatibility/deprecate-api-check

在开发中避免使用废弃的API接口。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@compatibility/deprecate-api-check": "suggestion"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
import media from '@ohos.multimedia.media';

function nonDeprecatedApi(): void {
  media.createAVPlayer().then((avPlayer) => {
    avPlayer.on('stateChange', () => {});
    avPlayer.play();
  });
}
```

#### 反例

```
import { media } from '@kit.MediaKit';

function deprecatedApi(): void {
  let audioPlayer: media.AudioPlayer = media.createAudioPlayer ();
  audioPlayer.src = 'https://example.com/audio.mp3';
  audioPlayer.play ();
  audioPlayer.release ();
}
```

#### 规则集

```
plugin:@compatibility/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
