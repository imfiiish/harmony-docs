---
title: "@typescript-eslint/member-delimiter-style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_member-delimiter-style
fileName: ide_member-delimiter-style
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/member-delimiter-style

Require delimiters between members in interfaces and type aliases.

Three types of delimiters can be defined: semicolon (;), comma (,), and none.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/member-delimiter-style": "error"
  }
}
```

#### Options

This rule supports the following options:

```
type BaseOption = {
  multiline: {
    delimiter: 'none' | 'semi' | 'comma';
    requireLast: boolean;
  };
  singleline: {
    delimiter: 'semi' | 'comma';
    requireLast: boolean;
  };
}

type Options = {
  multiline: {
    delimiter: 'none' | 'semi' | 'comma';
    requireLast: boolean;
  };
  singleline: {
    delimiter: 'semi' | 'comma';
    requireLast: boolean;
  };
  overrides: {
    interface: BaseOption;
    typeLiteral: BaseOption;
  };
  multilineDetection: 'brackets' | 'last-member';
}
```

- multiline/singleline: An object that defines the delimiter style for members within multiline or single-line interface/type alias declarations, respectively. It supports the following two properties:
  - delimiter: An enum that defines the delimiter style. Valid values are:
    - none: No delimiter is required.
    - semi: Use a semicolon (;) as the delimiter.
    - comma: Use a comma (,) as the delimiter.
  - requireLast: A boolean. The value true indicates that a delimiter is required at the end of the last member; false indicates that no delimiter is required at the end of the last member.

- multilineDetection: An enum that specifies the criteria for determining multiline. Possible values are:
  - brackets (default): A declaration is considered multiline if there are line breaks within the braces.
  - last-member: A declaration is considered single-line if its last member is on the same line as the closing brace (}).
- overrides: An object that allows different rules for interface and type alias declarations. It supports:
  - interface: An object with the same configuration options as multiline/singleline, applied to interface declarations.
  - typeLiteral: An object with the same configuration options as multiline/singleline, applied to type alias declarations.

Example:

```
"@typescript-eslint/member-delimiter-style": [
  "error",
  {
    // Use commas as delimiters for multiline interface/type alias declarations, and omit the delimiter at the end of the last member.
    "multiline": {
      "delimiter": "comma",
      "requireLast": false
    },
    // Use semicolons as delimiters for single-line interface/type alias declarations, and require a delimiter at the end of the last member.
    "singleline": {
      "delimiter": "semi",
      "requireLast": true
    },
    // Apply differentiated configurations to interface and type alias, respectively.
    overrides: {
      interface: {
        "multiline": {
          "delimiter": "comma",
          "requireLast": false
        },
        "singleline": {
          "delimiter": "semi",
          "requireLast": true
        }
      },
      typeLiteral: {
        "multiline": {
          "delimiter": "comma",
          "requireLast": false
        },
        "singleline": {
          "delimiter": "semi",
          "requireLast": true
        }
      }
    },
    multilineDetection: "brackets",
  },
]
```

#### Example of Correct Code

```
// By default, if the interface/type alias is defined in multiple lines, its members must be delimited with semicolons (;), and the last member must have a delimiter.
// By default, if the interface/type alias is defined in a single line, its members must be delimited with semicolons (;), and the last member should not have a delimiter.
// Any newline character in the interface/type alias makes it multiple lines.
export interface Foo1 {
  name: string;

  greet(): string;
}

export interface Foo2 { name: string }
```

#### Example of Incorrect Code

```
// missing semicolon delimiter
export interface Foo {
  name: string
  greet(): string
}

// using incorrect delimiter
export interface Bar {
  name: string,
  greet(): string,
}

// missing last member delimiter
export interface Baz {
  name: string;
  greet(): string
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
