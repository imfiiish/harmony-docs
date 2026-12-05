---
title: "@typescript-eslint/array-type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_array-type
fileName: ide_array-type
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:52"
---
# @typescript-eslint/array-type

Uses the same style consistently for arrays consistently. For example, consistently use either T[] or Array<T>.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/array-type": "error"
  }
}
```

#### Options

For details, see [typescript/array-type](https://typescript-eslint.io/rules/array-type#options).

#### Example of Correct Code

```
const x: string[] = ['a', 'b'];
const y: readonly string[] = ['a', 'b'];

export { x, y };
```

#### Example of Incorrect Code

```
const x: Array<string> = ['a', 'b'];
const y: ReadonlyArray<string> = ['a', 'b'];

export { x, y };
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
