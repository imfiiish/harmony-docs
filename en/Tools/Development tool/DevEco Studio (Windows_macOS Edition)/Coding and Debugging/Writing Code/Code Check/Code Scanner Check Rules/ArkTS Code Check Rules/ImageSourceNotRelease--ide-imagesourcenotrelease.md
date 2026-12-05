---
title: "ImageSourceNotRelease"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-imagesourcenotrelease
fileName: ide-imagesourcenotrelease
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# ImageSourceNotRelease

Call the **release()** method in a timely manner after use to release the **ImageSource** object created by the **image.createImageSource()** method, preventing the image from consuming excessive memory.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "ImageSourceNotRelease",
          "severity": "error",
          "skip": false
        }
      ]
    }
  }
}
```

#### Example of Correct Code

```
import image from '@ohos.multimedia.image';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends UIAbility {
    onCreate() {
        this.createAndUseImageSource();
    }
    createAndUseImageSource(): void {
        let imageSource: image.ImageSource = image.createImageSource("file://test.jpg");
        let alias = imageSource;
        let imageSource2: image.ImageSource = image.createImageSource("file://test.jpg");
        let alias2 = imageSource2;
        alias.release();
        alias2.release();
    }
}
```

#### Example of Incorrect Code

```
import image from '@ohos.multimedia.image';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends UIAbility {
    onCreate() {
        this.createAndUseImageSource();
    }
    createAndUseImageSource(): void {
        let imageSource: image.ImageSource = image.createImageSource("file://test.jpg");
        let alias = imageSource;
        let imageSource2: image.ImageSource = image.createImageSource("file://test.jpg"); // leak
        let alias2 = imageSource2;
        alias.release();
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
