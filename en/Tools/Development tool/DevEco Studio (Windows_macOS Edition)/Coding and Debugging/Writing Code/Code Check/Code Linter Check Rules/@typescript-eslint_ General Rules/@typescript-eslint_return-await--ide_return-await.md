---
title: "@typescript-eslint/return-await"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_return-await
fileName: ide_return-await
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/return-await

Enforce consistent awaiting of returned promises.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/return-await": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/return-await](https://typescript-eslint.io/rules/return-await/#options).

#### Example of Correct Code

```
export async function validInTryCatch1() {
  try {
    return await Promise.resolve('try');
  } catch (e) {
    return await Promise.resolve('catch');
  }
}
```

#### Example of Incorrect Code

```
export async function validInTryCatch1() {
  try {
    return Promise.resolve('try');
  } catch (e) {
    return Promise.resolve('catch');
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
