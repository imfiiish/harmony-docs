---
title: "@typescript-eslint/no-dupe-class-members"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-dupe-class-members
fileName: ide_no-dupe-class-members
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-dupe-class-members

Disallow duplicate class members. If there are declarations of the same name in class members, the last declaration overwrites other declarations silently, which may lead to unexpected behaviors.

As the compiler automatically performs this check, you can disable this rule for new projects.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-dupe-class-members": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
/*eslint no-dupe-class-members: "error"*/
export class A {
  public bar() {
    console.info('bar');
  }

  public qux() {
    console.info('qux');
  }
}

export class B {
  private name: string = 'bar';

  public get bar() {
    return this.name;
  }

  public set bar(value) {
    this.name = value;
  }
}

export class E {
  public static bar() {
    console.info('static bar');
  }

  public bar() {
    console.info('method bar');
  }
}
```

#### Example of Incorrect Code

```
/*eslint no-dupe-class-members: "error"*/
export class A {
  public bar() {
    console.info('bar');
  }

  public bar() {
    console.info('bar');
  }
}

export class B {
  private readonly name: string = 'bar';

  public get bar() {
    return this.name;
  }

  public bar() {
    return this.name;
  }
}

export class E {
  public static bar() {
    console.info('static bar');
  }

  public static bar() {
    console.info('static bar');
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
