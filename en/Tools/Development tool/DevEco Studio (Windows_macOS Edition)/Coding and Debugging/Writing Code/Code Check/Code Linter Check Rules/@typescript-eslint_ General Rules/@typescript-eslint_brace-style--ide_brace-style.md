---
title: "@typescript-eslint/brace-style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_brace-style
fileName: ide_brace-style
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:56"
---
# @typescript-eslint/brace-style

Enforce a consistent brace style on code blocks.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/brace-style": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/brace-style](https://eslint.style/rules/default/brace-style#options).

#### Example of Correct Code

```
function foo(): boolean {
  return true;
}

class C {
  static {
    foo();
  }

  public meth() {
    foo();
  }
}

export { C };
```

#### Example of Incorrect Code

```
function foo(): boolean 
{
  return true;
}

class C {
  static 
  {
    foo();
  }

  public meth() 
  {
    foo();
  }
}

export { C };
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
