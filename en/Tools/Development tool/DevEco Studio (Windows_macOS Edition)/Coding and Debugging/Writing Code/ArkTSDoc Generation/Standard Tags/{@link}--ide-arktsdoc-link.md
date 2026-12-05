---
title: "{@link}"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arktsdoc-link
fileName: ide-arktsdoc-link
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > ArkTSDoc Generation > Standard Tags"
updated: "2026-12-03 06:51:49"
---
# {@link}

Creates a link to a specified namepath or web page. The link text can be provided in different formats.

#### Syntax

- {@link namepathOrURL}
- [link text]{@link namepathOrURL}
- {@link namepathOrURL|link text}
- {@link namepathOrURL link text (after the first space)}

#### Example

The following is an example of using the **{@link}** tag to provide the link text.

```
/**
 * See {@link MyClass}.
 * Also, check out {@link https://www.example.com/cn/ | Example} and
 * {@link https://www.example.com/cn/ Example}.
 */
export function myFunction() {}
```

If namepath is a class name, for example, **MyClass** in the example, you need to define the class in the current module to perform correct redirection. Currently, redirection to attributes and methods in a class is not supported.
