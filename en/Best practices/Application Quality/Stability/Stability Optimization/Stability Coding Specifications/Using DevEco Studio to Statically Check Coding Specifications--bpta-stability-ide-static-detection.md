---
title: "Using DevEco Studio to Statically Check Coding Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ide-static-detection
fileName: bpta-stability-ide-static-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Optimization > Stability Coding Specifications"
updated: "2026-11-23 13:53:40"
---
# Using DevEco Studio to Statically Check Coding Specifications

#### Running Clang-Tidy

**Custom Configuration**

DevEco Studio integrates the open-source Clang-Tidy.

1. You can choose **Settings** > **Editor** > **Inspections** and select **CPP** -> **clang-tidy** to configure **Clang-Tidy Checks**, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/yoB5EiT1TYe_nWdRrCGgRA/en-us_image_0000002823964707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=43ABEEB78488819FC0D8B062D892C9B8833B8D5661407394CE1E3EF7A71913CE)

2. To configure **Clang-Tidy Checks**, choose **Setting** ->**Languages & Frameworks** -> **C/C++**, and select **Use clang-tidy via clangd to enable the following checks** to configure the rules, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/wybj_9YoTr2dbourpC-hzA/en-us_image_0000002823964705.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D60E90D2C610D3D324CC038371536BCBFC525F4A1E72DDA6DAF6CF0ACD74CE7)

Reference:

[https://clang.llvm.org/extra/clang-tidy/#using-clang-tidy](https://clang.llvm.org/extra/clang-tidy/#using-clang-tidy)

**Default check rules in DevEco Studio**

1. Choose **Code** -> **Inspect Code** -> **Analyze**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/uSShYd2zQcam00JtCgj2AQ/en-us_image_0000002795564654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CCBCE5D06A82691315DA4EEE4076CD4E54ED1EA8D3F90842AD9D3265D52162A)

2. The real-time triggering rules are as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/pp8xx8WWRGec_0nmy8cK3Q/en-us_image_0000002795404700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1715948AE230172EAB14B41C0381119B795EB400FEF3DA560949424FEA165CF)

**Example of default check rules in DevEco Studio**

1. Manually check the code. In the example, the code does not comply with the check rule **clang-analyzer-huawei-InfiniteLoopChecker**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/ILpAfw7rTWOSy_3PHdoEvw/en-us_image_0000002824004687.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=43EC50D430273CE651968B6311EBFB5886780018D2B4A43928B792064FD9090A)

2. Real-time check. The example does not comply with the check rule **misc-unused-local-variable**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/dE-WgugpRYy85l1Gl91Stg/en-us_image_0000002823964711.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D9C114F2FEA3B2B99091ECC14750AC0C64F8B80F075750B258D893CD0B25906)

**Default check items**

|  |  |
| --- | --- |
| **Default Configuration Type** | **Issue** |
| clang-analyzer-unix.MismatchedDeallocator | Checks for mismatched memory deallocation. For example, if memory is allocated using **malloc**, but **delete** or **free** is used to releasethe memory, which is incorrect. |
| clang-analyzer-huawei.InfiniteRecursiveChecker | Checks for issues that may cause infinite recursion. Infinite recursion may cause problems such as stack overflow. |
| clang-analyzer-huawei.InfiniteGotoChecker | Checks for GOTO statements that may cause infinite loops. Infinite loops may cause the program suspension or resource exhaustion. |
| clang-analyzer-huawei.InfiniteLoopChecker | Checks for loop structures that may cause infinite loops. Infinite loops may cause the program suspension or resource exhaustion. |
| clang-analyzer-core.StackAddressEscape | Checks for stack memory address escape issues. Stack memory address escape may cause security issues, such as buffer overflow attacks. |
| clang-analyzer-core.ArrayBoundV2 | Checks for out-of-bounds array issues. Out-of-bounds array may cause undefined behavior, including program crashes or data corruption. |
| misc-missing-switch-cases | Checks that the Switch statement covers all enumerated values and contains the default branch. |
| misc-napi-module-name | Checks whether the name of the Node.js N-API module complies with the naming rules. |
| misc-replace-if-else-with-ternary-operator | Suggests replacing simple if-else statements with ternary operators to improve code conciseness. |
| misc-unused-local-variable | Detects and reports unused local variables in the code. Unused local variables cause code redundancy and reduce readability. |
| misc-unused-parameters | Detects and reports unused parameters in functions. Unused parameters cause code redundancy and reduce readability. |
| modernize-use-auto | Suggests using the **auto** keyword to simplify code when appropriate. Using **auto** reduces repeated type declarations, making the code simpler and easier to read. |
| readability-system-capabilities | Checks whether the use of system functions or libraries in the code complies with best practices. This rule usually checks whether the system-provided functions are correctly used in the code and whether there are better alternatives. |

#### Running Code Linter

**Running Code Linter**

DevEco Studio integrates Code Linter to check ArkTS and TS code against best practices and programming specifications. The check rules can be configured. For details about the configuration method, see [Configuring Code Check Rules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter#section19310459444).

Based on the warnings in the scan results, you can manually fix the code defects or have them automatically fixed with a single click. This helps ensure code quality during the coding phase.

Perform the following:

In an open code editor pane, right-tap anywhere and choose **Code Linter** from the shortcut menu. Alternatively, in the project management pane, right-tap one or more files or directories and choose **Code Linter** > **Full Linter** from the shortcut menu to perform a full check.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Gxc4gHd4QxWBsa6ITbCyMg/en-us_image_0000002795404714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E2850B244A36C56279756C17F4BE42F94B4F35EEA852DC0D83972598DA3E265)

Incremental check on Git project changes (new, modified, and renamed files): Click the gear icon in the lower right corner of the commit page and select **Incremental Linter**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/VRR-GQnSSN-DJEs3Z2RE2w/en-us_image_0000002795564648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=93C0517513FAC7A736477458790CBC02D7E001F30192C36FDF59F2D320320D08)

- Code Linter then checks your code in .ets files against the custom code check rules (if any) or default code check rules.
- Code Linter does not check the following files and directories:
  - src/ohosTest
  - src/test
  - node_modules
  - oh_modules
  - build
  - .preview
  - hvigorfile.ts
  - hvigorfile.js

**Configuring Code Check Rules**

The **code-linter.json5** configuration file is created in the root directory of the project by default. You can configure the code check scope and effective check rules. The **files** and **ignore** options configure the check scope, and **ruleSet** and **rules** configure the effective check rules. Specifically, set the fields as follows:

**files**: a set of files to which the code check applies. If this field is not specified, the code check applies to the currently selected all .ets files.

**ignore**: a set of files to which the code check should not apply. The value is a path relative to the root directory of the project, that is, where the **code-linter.json5** file is located. Example: **build/**/**.

**ruleSet**: rule set to be applied. Multiple rules can be imported to the rule set at once. For details, see [Code Linter Check Rules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-codelinter-rule). Currently, the following rule sets are supported:

- @typescript-eslint: general rules
- @cross-device-app-dev: rules oriented to one-time development for multi-device deployment
- @hw-stylistic: ArkTS code style rules
- @security: security rules
- @performance: performance rules
- @previewer: preview rules

- The above rule sets are divided into two categories: all and recommended. The all rule set is the complete collection of rules, including every rule available; the recommended rule set is a curated selection of rules suggested for use. The recommended rule set is a subset of the all rule set.
- If a code-linter.json5 file is not created in the project's root directory, Code Linter will, by default, conduct checks against the rules included in the @performance/recommended and @typescript-eslint/recommended rule sets.

**rules**: a set of rules different from those in the specified rule set. You can edit existing rules in the rule set or add new rules. For example, you can change the severity of a rule in the rule set from **warn** to **error**.

**overrides**: custom configuration that only applies to specific files and folders.

```
{
  "files":   // An array of glob patterns indicating a set of files to which the configuration applies. If this field is not specified, the default settings will apply.
  [
    "**/*.js", // String
    "**/*.ts"
  ],
  "ignore":  // An array of glob patterns indicating a set of files to which the configuration should not apply. If this field is not specified, the configuration applies to all matches of files.
  [
    "build/**/*",    // String
    "node_modules/**/*"
  ],
  "ruleSet":       // Rule set to be applied
  [
    "plugin:@typescript-eslint/recommended"    // Rule sets that can be quickly imported in batches: plugin:@typescript-eslint/all, plugin:@typescript-eslint/recommended, plugin:@cross-device-app-dev/all, plugin:@cross-device-app-dev/recommended.
  ],
  "rules":         // Rules different from those in the specified rule set. You can edit or disable existing rules in the rule set or add new rules. ruleSet and rules jointly determine the rules to be used for code check.
  {
    "@typescript-eslint/no-explicit-any":  // ruleId can be followed by an array, of which the first element indicates the severity, and other elements indicate the rule switches.
    [
      "error",              // Severity. Available options are suggestion, error, warn, and off.
      {
        "ignoreRestArgs": true   // Whether to enable the rule. Optional. The specific options vary by rule.
      }
    ],
    "@typescript-eslint/explicit-function-return-type": 2,   // ruleId can be followed by a number alone to indicate the severity. Available options are 3 (suggestion), 2 (error), 1 (warn), and 0 (off).
    "@typescript-eslint/no-unsafe-return": "warn"            // ruleId can also be followed by a string alone to indicate the severity. Available options are suggestion, error, warn, and off.
  },
  "overrides":      // Custom configuration that only applies to specific files and folders.
  [
    {
      "files":   // An array of files and folders to which the overrides configuration applies.
      [
        "entry/**/*.ts"   // String
      ],
      "excluded":
      [
       "entry/**/*.test.js" // An array of files and folders to be excluded. The overrides configuration will not be applied to them. The value is a string.
      ],
      "rules":   // Custom rules different from those in the common configuration. You can edit or disable existing rules in the common configuration or add new rules. The custom rules have higher precedence than the common configuration.
      {
        "@typescript-eslint/explicit-function-return-type":  // ruleId: enum
        [
          "warn",     // Severity. The value can be error, warn, or off. The configuration here (warn for explicit-function-return-type) will overwrite the common configuration.
          {
             allowExpressions: true    // Whether to enable the rule. Optional. The specific options vary by rule.
          }
        ],
        "@typescript-eslint/no-unsafe-return": "off"   // The configuration here (to disable the no-unsafe-return rule) will overwrite the common configuration.
      }
    }
  ]
}
```

**Viewing Code Check Results and Fixing Defects**

Once the code check is complete, the check results are displayed at the bottom of the tool. You can filter defects by severity. Double-click a defect to go to the defective code. Selecting a defect shows a **Defect Description** pane on the right. When searching for a rule, you can enable or disable the match case and match whole word options.

Click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/hJFG9TRWR0u2VmI1mMsDkw/en-us_image_0000002824004691.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B5D76BE8E7C07FB488A51944D0049B46E695C835BF92629EDECC39AE7E027FF) icon to view defects that can be quickly fixed and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/esGrGBGMRn-mrXcUem2Rvw/en-us_image_0000002824004689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=278D5EDCFE13065F3DED8B350636710772FFAEF06AB2345C897C22E13BB32BA1) to fix defects in batches and refresh the check results.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/1jtnYUvnQxax7Lxb-n8-XA/en-us_image_0000002823964697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=F63F16489E054D66AE7D16153585072FE0C203CC831C3D743BFF01AD9956E471) There are several ways to ignore defects:

- Ignore false positives. To do so, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/IOVwBpYOSUqfcVkPW_mQqQ/en-us_image_0000002824004697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4449DA63552D0499CEDEC7DFA613AD73EE32D1347BB0017BC1F1040E799949C2) Ignore next to a specific defect to ignore it, or select multiple files or defects and click the Ignore icon on the toolbar on the left to ignore them all at once.
- Suppress Code Linter checks for a file or disable individual rules. To exclude a file from checks, add the /* eslint-disable */ comment to the top of the file. To disable individual rules, add the rule IDs, separated by commas (,), to eslint-disable.
- Suppress Code Linter checks for a code block or a specific line of code. Specifically, add the /* eslint-disable */ above the code block and the /* eslint-enable */ comment below the code block; add the /* eslint-disable-next-line */ comment above the line of code.

To restore the defects, delete the aforementioned comments and run Code Linter again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/NmNbfrmiSN-H4LE3FivL-A/en-us_image_0000002795564658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3705CA23D6E547E6C9282863E0B6429BDD7F62E59FC116D9D8505D06388ED8E9)

Export the check result: Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/YkYisPmQTYigmyxaZBOrMw/en-us_image_0000002824004683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD96331E1472DD183EC39173D31264FFCAAD8E6D7277561686CDBAFBD1DD0633) on the toolbar on the left to export the check result to an Excel file, including the line of problematic code, defect details, and severity.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/CRuOkqfZRIeIJl57Gz2RDA/en-us_image_0000002824004685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FB161B037C043A9FA9B18C8E3992186FC7215F9472D6CCBF4E54BBDBEC3789B)

**Practice Description**

In the following examples, the **@typescript-eslint/no-restricted-syntax** (which restricts the usage of particular syntax in code), **@typescript-eslint/naming-convention** (which enforces naming conventions), and **@hw-stylistic/file-naming-convention** (which checks the naming style of code files) rules are added to the Code Linter configuration file.

Example 1: Checking Against Use of the **bar** Method in Class **Foo**

**Defining a Rule in the Configuration File**

In your ArkTS project, add the following code to the **pages/Index.ets** file:

```
class Foo {
  static bar() {}
}

Foo.bar();
```

Create the **code-linter.json5** file in the root directory of your project and add the following configuration:

```
{
  "rules": {
    "@typescript-eslint/no-restricted-syntax": [
      // Set the severity. Available options are error, warn, and off.
      "error",
      {
        // The selector field is mandatory. Set it to disallow specified syntax.
        // You can use a DSL to specify the syntax patterns to disallow. Inside the square bracket following CallExpression, add your filter conditions (used to match nodes in the syntax tree).
        // callee.object.name filters the object (class, namespace, or module) that invokes the method based on the specified name. In this example, the value is Foo.
        // callee.property.name filters the invoked method based on the specified name. In this example, the value is bar.
        "selector": "CallExpression[callee.object.name='Foo'][callee.property.name='bar']",
        // The message field is optional. Set it to specify the error information to be displayed.
        "message": "Foo.bar() is not allowed"
      }
    ]
  },
}
```

For details about how to configure other fields in the **code-linter.json5** file, see [Configuring Code Check Rules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter#section19310459444).

Check Code

Perform code check on the **pages/Index.ets** file. The result is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/1YcvVPpqQ4SbovcYYPPhuw/en-us_image_0000002824004677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA91609219A979203C6948726A58A18455F8CC0DA9FAE88612155935C41ECA6C)

Example 2: Code Linter enforces naming conventions for class **Foo**.

Defining a Rule in the Configuration File

In your ArkTS project, add the following code to the **pages/Index.ets** file:

```
class foo {    //Here is an example of a naming style error, where foo is the incorrect class name used, and the correct class name should be Foo
  bar() {}
}
```

Create the **code-linter.json5** file in the root directory of your project and add the following configuration:

```
{
  "rules": {
    "@typescript-eslint/naming-convention": [
      "error",
      {
        // The selector field is mandatory. It specifies what types of identifiers to target. In this example, the type is class.
        "selector": "class",
        // The format field is mandatory. It specifies the expected formats of the identifier and accepts enum values. In this example, the specified format is PascalCase.
        "format": ["PascalCase"],
        // The custom field is optional. It defines a custom regex that the identifier must (or must not) match.
        "custom": {
          // The regex property is mandatory. It indicates a regular expression.
          "regex": "^[a-zA-Z]+$",
          // The match property is mandatory. The value true indicates that the identifier must match the regex, and false indicates that the identifier must not match the regex.
          "match": true
        }
      }
    ]
  },
}
```

| Field Name | Parameter | Mandatory/Optional | Type | Accepted Value |
| --- | --- | --- | --- | --- |
| selector | Types of identifiers to target. | Yes | String, string array | **variable**: variable**function**: function**parameter**: parameter**parameterProperty**: parameter property**accessor**: get or set method**enumMember**: enum member**classMethod**: class method**structMethod**: method in a custom component**objectLiteralMethod**: object literal method**typeMethod**: object type method**classProperty**: class property**structProperty**: property in a custom component**objectLiteralProperty**: object literal property**typeProperty**: object type property**class**: class**struct**: custom component**interface**: interface declaration**typeAlias**: type alias declaration**enum**: enum declaration**typeParameter**: generic type parameter declaration**default**: all the preceding types**variableLike**: same as **variable**, **function**, and **parameter****memberLike**: same as **classProperty**, **structProperty**, **objectLiteralProperty**, **typeProperty**, **parameterProperty**, **enumMember**, **classMethod**, **objectLiteralMethod**, **typeMethod**, and **accessor****typeLike**: same as **class**, **struct**, **interface**, **typeAlias**, **enum**, and **typeParameter****method**: same as **classMethod**, **structMethod**, **objectLiteralMethod**, and **typeMethod****property**: same as **classProperty**, **objectLiteralProperty**, and **typeProperty** |
| format | Expected formats of the identifier. | Yes | Array of strings | **camelCase**: lower camel case, for example, **getName** and **getID** (consecutive uppercase letters are allowed), but no underscores (_) are allowed between characters.**strictCamelCase**: same as **camelCase**, except that consecutive uppercase letters are not allowed (that is, **getID** is invalid).**PascalCase**: same as **camelCase**, except that the first character must be in uppercase, as in **Foo** and **CC**.**StrictPascalCase**: same as **PascalCase**, except that consecutive uppercase letters are not allowed (that is, **CC** is invalid).**snake_case**: words are in lowercase, and separated by underscores (_), as in **a_a**. **_a** and **a_a_** are invalid.**UPPER_CASE**: words are in uppercase, and separated by underscores (_), as in **A_A**. **_A** and **A_A_** are invalid. |
| custom | Custom regex that the identifier must (or must not) match. | No | Object | **regex**: regular expression. Mandatory.**match**: whether the identifier must match the **regex**. Mandatory. The value **true** indicates that the identifier must match the **regex**, and **false** indicates that the identifier must not match the **regex**. |
| leadingUnderscore/trailingUnderscore | Whether leading/trailing underscores are allowed. | No | Character string | **allow**: A single leading/trailing underscore (_) is allowed. For example, **_name** is valid.**allowDouble**: A double leading/trailing underscore (_) is allowed. For example, **__name** is valid.**allowSingleOrDouble**: A single or double leading/trailing underscore (_) is allowed.**forbid**: A leading/trailing underscore (_) is not allowed at all. For example, **_name** and **__name** are invalid.**require**: A leading/trailing underscore (_) is required. For example, **_name** and **__name** are valid.**requireDouble**: A double leading/trailing underscore (_) is required. For example, **__name** is valid. |
| prefix/suffix | Prefix/Suffix that the identifier must contain. If the specified prefix or suffix is not found, an error is reported. | No | Array of strings | Custom prefix/suffix |
| filter | Configuration that should or should not be applied to the identifier. | No | Object | The configuration format is similar to that of **custom**. **match**: whether the identifier must match the **regex**. The value **true** indicates that the identifier must match the **regex**, and **false** indicates that the identifier must not match the **regex**. **regex**: regular expression for filtering. Description **filter** accepts a regular expression. In this case, **match** is treated as **true**. |
| modifiers | Modifiers to apply to the identifier. | No | Array of strings | **abstract**: matches any identifier with the **abstract** modifier.**override**: matches any identifier declared with the **override** modifier.**private**: matches any identifier declared with the **private** modifier.**protected**: matches any identifier declared with the **protected** modifier.**static**: matches any identifier declared with the **static** modifier.**async**: matches any identifier that is async via the **async** keyword.**const**: matches any identifier declared as being **const**.**destructured**: matches any variable declared via an object destructuring pattern.**exported**: matches anything that is exported from the module.**global**: matches any global declaration.**#private**: matches any identifier that starts with a number sign (#).**public**: matches any identifier that is explicitly or implicitly public.**requiresQuotes**: matches any name that requires quotes and contains special characters.**unused**: matches anything that is not used. |
| types | Types to match. | No | Array of strings | **array****boolean****function****number****string** |

The format of an identifier is checked in the following order: filter > types > modifiers > validate leading underscore > validate trailing underscore > validate prefix > validate suffix > validate custom > validate format

**Performing Code Check**

Perform code check on the **pages/Index.ets** file. The check result is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/oTbJ_xL_QDO7-tIgsv49dQ/en-us_image_0000002795404712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=395D78E0563D545357C5D7A1965A0FAEC2100327E9A0B10C03CD6A9C1C11531D)

**Example 3: Code Linter checks the naming style of code files.**

**Defining a Rule in the Configuration File**

In an ArkTS project, create the **test.ets** file in the **pages** directory.

Create the **code-linter.json5** file in the root directory of your project and add the following configuration:

```
{
  "rules": {
    "@hw-stylistic/file-naming-convention": [
      // Set the severity. Available options are error, warn, and off.
      "error",
      {
        // The selector field is optional and can be set to either code or resources.
        // code indicates that the naming style check applies to code files.
        // resources indicates that the naming style check applies to resource files.
        "selector": "code"
      }
    ]
  },
}
```

If the **selector** field is not configured, the naming style check will apply to both code files and resource files by default.

**Performing Code Check**

Perform code check on the **pages/test.ets** file. The check result is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/tuCVlQ-SQ_mXj0-08xWqCw/en-us_image_0000002795564652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF624257C7B41E0EA6E2D9D97CCD937389EFE7A20D3E88E94D73172A7DAD24FD)
