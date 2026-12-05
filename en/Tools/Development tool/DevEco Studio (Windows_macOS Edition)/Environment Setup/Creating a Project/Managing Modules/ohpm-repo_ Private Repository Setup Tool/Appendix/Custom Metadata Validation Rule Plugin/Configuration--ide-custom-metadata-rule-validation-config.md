---
title: "Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-custom-metadata-rule-validation-config
fileName: ide-custom-metadata-rule-validation-config
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Custom Metadata Validation Rule Plugin"
updated: "2026-12-03 06:52:01"
---
# Configuration

Since version 5.1.3, ohpm-repo supports custom metadata validation rules, allowing you to create customized validation rules for specific fields in **oh-package.json5** via plugins.

The custom metadata validation rule plugin enhances the existing metadata validation rules rather than replacing them. For details about the original validation rules, see [oh-package.json5](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-oh-package-json5).

#### Preparations

1. Download and decompress the ohpm-repo tool installation package (version 5.1.3 or later).
2. Create the three mandatory template files checkField.ts, CustomExtensionValidationConfig.json, and tsconfig.json as instructed in Template Files.
3. Move the tsconfig.json file to the root directory of the decompressed ohpm-repo package. You are advised to move the checkField.ts and CustomExtensionValidationConfig.json files to the plugins/fieldCheckPlugin folder in the root directory of the decompressed ohpm-repo package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/-QRC9vQKS_egpQnx3z7qiA/en-us_image_0000002792863516.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1C29994494D4BD8A23E624BADBAC604999978706D3C784BB5978190B4C64A45)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/fvLx74SmScCI03NZe7hqyQ/en-us_image_0000002821823433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC12BFA00D494AFE7E82CEFAA43D523DCBBF9B40172757EA985F518C04DA8615)

#### Developing the Custom Validation Rule Function File checkField.ts

Open the [checkField.ts](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-rule-verification-template-file#section14072085013) template file (the default file name is **checkField**, but it can be customized) and create a validation function with the same name as the file (for example, only one function named **checkField** allowed in the **checkField.ts** file) to implement the **ValidationExtensionRule** API for custom validation rules. If multiple validation rules need to be defined, you must create a dedicated validation function file for each rule.

```
// The ValidationExtensionRule API is defined as follows.
export interface ValidationExtensionRule {
 (fieldData: FieldDataType, userInfo: UserBasicInfo): void; 
}
```

1. Input parameters: two fixed input parameters are included.
  - fieldData: value of the field in the oh-package.json5 file. The value can be a Boolean, string, string array, object, or object array.
  - userInfo: information about the user who published the third-party package, including:
    - userInfo.userName: user name of the account for publishing the third-party package. The value is a string.
    - userInfo.userRole: user role of the account for publishing the third-party package. The value is a string. The value 1 indicates an administrator account, and 0 indicates a regular user (default value is 0 when custom authentication plugins are used).
2. Return value: Returns void if the validation succeeds; throws an error with a reason if the validation fails.

The validation function must reference the

UserBasicInfo

and

FieldDataType

types, as well as the

ValidationExtensionRule

API. To handle errors, basic functions such as logging and exception handling must be used, with accurate function reference paths. For details about how to use the relevant utility classes and methods, see the

checkField.ts

template file. The storage paths are as follows:

- FieldDataType and ValidationExtensionRule: FieldDataType indicates the field information type, and ValidationExtensionRule indicates the API of the rule function. The address is <*Root directory where the ohpm-repo package is decompressed*>/libs/service/validator/validationExtensionRule/ValidationExtensionRule.js.
- UserBasicInfo: user information type. The address is <*Root directory where the ohpm-repo package is decompressed*>/libs/service/validator/validationExtensionRule/type.js.
- CustomValidateError: error throwing class. The address is <*Root directory where the ohpm-repo package is decompressed*>/libs/service/validator/CustomValidateError.js.
- OhpmLazyLogger: log printing class. The address is /libs/packages/log in the root directory where the ohpm-repo package is decompressed.

#### Configuring Custom Validation Rules in CustomExtensionValidationConfig.json

After developing the custom validation rule functions, configure the required validation rules for fields in **oh-package.json5** that need enhanced validation in the template file [CustomExtensionValidationConfig.json](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-rule-verification-template-file#section1076523392) (The file name cannot be customized).

```
[
  {
    "attrName": "<Name of the field to be validated 1>",
    "configs": [
      {
        "ruleType": "Rule type. If this parameter is not set, the default value CustomFunction is used.",
        "description": "<Rule description>",
        "ruleContent": "<Rule content>"
      },
      {
        "ruleType": "Rule type. If this parameter is not set, the default value CustomFunction is used.",
        "description": "<Rule description>",
        "ruleContent": "<Rule content>"
      }
    ]
  },
  {
    "attrName": "<Name of the field to be validated 2>",
    "configs": [
      {
        "ruleType": "Rule type. If this parameter is not set, the default value CustomFunction is used.",
        "description": "<Rule description>",
        "ruleContent": "<Rule content>"
      },
      {
        "ruleType": "Rule type. If this parameter is not set, the default value CustomFunction is used.",
        "description": "<Rule description>",
        "ruleContent": "<Rule content>"
      }
    ]
  }
]
```

- attrName: name of the field to be validated, which supports all fields in the module-level oh-package.json5 file and custom fields (for example, custom field A added to the third-party package's oh-package.json5 can be validated).
  The **author** field in **oh-package.json5** is split into three independent fields for validation: **author.name**, **author.email**, and **author.url**. The value of **attrName** must be unique. Otherwise, an error is reported.
- configs: rule configuration for the field to be verified. One attrName corresponds to one configs. configs can contain multiple config entries with each corresponding to an independent rule. config involves three parameters:
  - ruleType: rule type of the field. The value is a string and can be one of the following: "CustomFunction" (default; used when this parameter is not set), "NotNull", "LengthLimit", "ListItemLengthLimit", "MapEntry", or "RegExp". If CustomFunction is used, you must compile a custom validation rule function file. The other five rule types take effect immediately upon configuration, as their functionalities are already implemented by the system.
    - CustomFunction: custom function rule.
    - NotNull: non-empty rule.
    - LengthLimit: string length limit.
    - ListItemLengthLimit: length limit for a single string in the character string array.
    - MapEntry: object data validation rule. You can verify keys and values according to different rules.
    - RegExp: rule that defines the regular expression pattern for string validation.
  - description: (string) functional description of the rule. The content of this field is not validated.
  - ruleContent: rule content. The format must match the ruleType configuration.

#### Six Field Validation Rules in CustomExtensionValidationConfig.json

ohpm-repo provides six field validation capabilities based on different **ruleType** values.

1. Custom validation function:
  CustomFunction
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "CustomFunction",
           "description": "Custom rule validation",
            "ruleContent": "<Name of the custom rule function>"
          }
        ]
      }
    ]
    ```
    - If ruleType is not set, the default value CustomFunction is used.
    - ruleContent indicates the name of the custom rule function (for example, for the checkField.ts file, the value of this parameter is checkField). The value must be a string.
2. Non-empty validation: NotNull
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "NotNull",
           "description": "non-empty validation",
            "ruleContent": ""
          }
        ]
      }
    ]
    ```
    - When NotNull is configured for the field, ohpm-repo checks whether the field is empty or has a length of 0. ruleContent must be an empty string.

1. Length validation: **LengthLimit**
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "LengthLimit",
            "description": "String length validation",
            "ruleContent": {
              "minLength": <Minimum length>,
              "maxLength": <Maximum length>
            }
          }
        ]
      }
    ]
    ```
  - The field value must be a string. Taking the name field as an example, its length can be constrained by specifying a range [minLength, maxLength], where both values are integers. Either minLength or maxLength can be configured independently. Both values must be non-negative, and maxLength must be greater than or equal to minLength.

1. Array length validation: ListItemLengthLimit
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "ListItemLengthLimit",
            "description": "Length validation for individual strings in an array",
            "ruleContent": {
              "maxLength": <Maximum length>,
              "minLength": <Minimum length>
            }
          }
        ]
      }
    ]
    ```
  - The field value must be a string array. Taking the keywords field as an example, constrain the length of individual strings in an array by specifying a range [minLength, maxLength], where both values are integers. Either minLength or maxLength can be configured independently. Both values must be non-negative, and maxLength must be greater than or equal to minLength.

1. Map object type validation: MapEntry
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "MapEntry",
            "description": "Character validation for individual key-value pairs in a Map",
            "ruleContent": {
              "keyRuleConfig": {
                "ruleType": <key validation rule type>,
                "ruleContent": <key validation rule content>
              },
              "valueRuleConfig": {
                "ruleType": <value validation rule type>,
                "ruleContent": <value validation rule content>
              }
            }
          }
        ]
      }
    ]
    ```
  - The field must be of the object type, for example, the dependencies field. Each key-value pair in the object will be validated separately, and both key and value rules must be configured.
    - keyRuleConfig: contains two parameters that define validation rules for keys, ruleType and ruleContent, with the same specifications as ruleType and ruleContent in configs.
    - valueRuleConfig: contains two parameters that define validation rules for values, ruleType and ruleContent, with the same specifications as ruleType and ruleContent in configs.

1. Regular expression validation: RegExp
  - Rule configuration:
    ```
    [
      {
        "attrName": "<Name of the field to be validated in oh-package.json5>",
        "configs": [
          {
            "ruleType": "RegExp",
            "description": "Regular expression validation for strings",
            "ruleContent": <Regular expression>
          }
        ]
      }
    ]
    ```
  - The field must be of the string type, for example, the name field. To restrict the field content via regular expression matching, ruleContent must be a valid regular expression.

#### Enabling Custom Rule Configuration

To ensure that ohpm-repo can correctly load custom validation rules, you need to modify the **config.yaml** configuration file to enable custom metadata rule validation. This involves modifying the **field_check_plugin** configuration.

```
field_check_plugin:
  config_file_path:  plugins/fieldCheckPlugin/CustomExtensionValidationConfig.json
  check_func_dir: plugins/fieldCheckPlugin
```

Parameter description:

- config_file_path: path of the field validation configuration file. The value can be an absolute path or a relative path. The baseline of the relative path is the root directory where ohpm-repo is decompressed. You are advised to save the file to the plugins/fieldCheckPlugin directory of the software package. The default value is plugins/fieldCheckPlugin/CustomExtensionValidationConfig.json.
- check_func_dir: directory where the field validation function file is stored. The value can be an absolute path or a relative path. The base path of the relative path is the root directory where ohpm-repo is decompressed. You are advised to set the directory to the plugins/fieldCheckPlugin folder. The default value is plugins/fieldCheckPlugin.

#### Using Custom Rule Validation

1. Install the necessary npm package.
  Use the CLI tool to install the **typescript** and **@types/node** packages in the root directory where ohpm-repo is decompressed.
  ```
  $ npm i typescript
  $ npm i @types/node
  ```
2. Compile the custom rule function file.
  For example, if **checkField.ts** (function name can be customized) is located in the **plugins/fieldCheckPlugin** folder in the root directory where ohpm-repo is installed, execute the following compilation command in the root directory where ohpm-repo is installed after writing the rule function:
  ```
  $ tsc
  ```
  After the command is executed successfully, the compiled **checkField.js** file is generated in the **plugins/outDir** folder in the root directory where ohpm-repo is decompressed.
  If **checkField.ts** is not stored in **plugins/fieldCheckPlugin**, modify the **include** and **outDir** parameters in the [tsconfig.json](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-rule-verification-template-file#section1613602518915) file. The **include** parameter specifies the storage directory of the plugin code to be compiled, and the **outDir** parameter specifies the storage location of the compiled file. After the modification, run the **tsc** command in the root directory where ohpm-repo is decompressed using the CLI.
  ```
  // Default configuration in the tsconfig.json file
  // By default, the custom rule function file is stored in ./plugins/fieldCheckPlugin, and the compiled file is stored in ./plugins/outDir.
   "include": "plugins/fieldCheckPlugin/*"          // Location of the plugin file
   "outDir": "./plugins/outDir"                     // Location of the compiled file
  ```
3. Specify the location for storing the compiled file.
  The compiled **checkField.js** must be in the same-level directory as **checkField.ts**; otherwise, compilation errors will occur. By default, **checkField.js** is output to the **./plugins/outDir** directory. Copy **checkField.js** to the same-level directory as **checkField.ts** (**./plugins/fieldCheckPlugin**). You can delete **checkField.ts** after ohpm-repo is successfully started.
4. Start the ohpm-repo service.
  After completing the above steps, deploy and start the service by running the [install](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-install) and [start](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-start) commands.
5. Validate third-party packages with custom rules during publishing.
  Publish third-party packages via the ohpm CLI tool or the ohpm-repo management page. During the publishing process, package metadata will be validated against custom rules. If validation fails, modify the **oh-package.json** file according to the error message and republish.
