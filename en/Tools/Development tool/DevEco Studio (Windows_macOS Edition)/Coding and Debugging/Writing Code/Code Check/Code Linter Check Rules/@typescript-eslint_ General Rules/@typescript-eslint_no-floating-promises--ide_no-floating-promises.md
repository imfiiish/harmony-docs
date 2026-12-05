---
title: "@typescript-eslint/no-floating-promises"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-floating-promises
fileName: ide_no-floating-promises
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-floating-promises

Require Promise-like statements to be handled appropriately.

A "floating" Promise is one that is created without any code set up to handle any errors it might throw. Floating Promises can cause several issues.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-floating-promises": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-floating-promises](https://typescript-eslint.io/rules/no-floating-promises/#options).

#### Example of Correct Code

```
export async function bar() {
  const promise = new Promise<string>(resolve => {
    resolve('value');
    return 'finish';
  });
  await promise;

  Promise.reject('value').catch(() => {
    console.error('error');
  });

  await Promise.reject('value').finally(() => {
    console.info('finally');
  });

  await Promise.all(['1', '2', '3'].map(x => x + '1'));
}
```

#### Example of Incorrect Code

```
export async function bar() {
  const promise = new Promise<string>(resolve => {
    resolve('value');
    return 'finish';
  });
  promise;

  Promise.reject('value').catch();

  await Promise.reject('value').finally();

  ['1', '2', '3'].map(async x => x + '1');
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
