---
title: "@previewer/mandatory-default-value-for-local-initialization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_value-for-local-initialization
fileName: ide_value-for-local-initialization
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @previewer: Preview Rules"
updated: "2026-12-03 06:51:51"
---
# @previewer/mandatory-default-value-for-local-initialization

If a component attribute supports local initialization, a valid, runtime-independent default value should be set for it.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@previewer/mandatory-default-value-for-local-initialization": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Builder
function MyBuilderFunction(): void {
}

@Entry
@Component
struct Index {
  messageA?: string;
  message: string = 'Hello World';
  @Provide messageB: string = 'messageB';
  @StorageLink('varA') varA: number = 2;
  @StorageProp('languageCode') lang: string = 'en';
  @LocalStorageLink('PropA') storageLink1: number = 1;
  @LocalStorageProp('PropB') storageLink2: number = 2;
  @BuilderParam myBuilder: () => void = MyBuilderFunction;

  build() {
    Row() {
      Column() {
        Text(this.message)
        this.myBuilder()
      }
    }
  }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct Index {
  @BuilderParam myBuilder: () => void;

  build() {
    Row() {
      Column() {
        Text('Hello World')
        this.myBuilder()
      }
    }
  }
}
```

#### Rule Set

```
plugin:@previewer/recommended
plugin:@previewer/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
