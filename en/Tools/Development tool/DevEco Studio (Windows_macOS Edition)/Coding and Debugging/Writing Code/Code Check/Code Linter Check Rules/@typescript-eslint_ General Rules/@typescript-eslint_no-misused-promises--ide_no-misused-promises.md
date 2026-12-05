---
title: "@typescript-eslint/no-misused-promises"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-misused-promises
fileName: ide_no-misused-promises
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-misused-promises

Disallow Promises in places not designed to handle them.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-misused-promises": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-misused-promises](https://typescript-eslint.io/rules/no-misused-promises/#options).

#### Example of Correct Code

```
export async function func(): Promise<void>{
  const promise = Promise.resolve('value');

  // Always `await` the Promise in a conditional
  if (await promise) {
    // Do something
  }

  const val = await promise ? '123' : '456';
  console.log(`${val}`);

  while (await promise) {
    // Do something
  }
}
```

#### Example of Incorrect Code

```
export async function func(): Promise<void>{
  const promise = Promise.resolve('value');
  // By default, conditional statements require the use of await with a Promise.
  if (promise) {
    // Do something
  }

  // By default, conditional statements require the use of await with a Promise.
  const val = promise ? '123' : '456';
  console.log(`${val}`);

  // By default, conditional statements require the use of await with a Promise.
  while (promise) {
    // Do something
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
