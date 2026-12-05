---
title: "Template Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-rule-verification-template-file
fileName: ide-rule-verification-template-file
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Custom Metadata Validation Rule Plugin"
updated: "2026-12-03 06:52:01"
---
# Template Files

The template files include three files required for the custom metadata validation plugin: **checkField.ts** (template for custom validation rule functions), **CustomExtensionValidationConfig.json** (custom validation rule configuration), and **tsconfig.json** (configuration for compiling TypeScript to JavaScript).

Create files with the specified names and copy the following source code into them.

#### checkField.ts

```
// If checkField.ts is stored in the default location (the plugins/fieldCheckPlugin folder in the root directory where ohpm-repo is decompressed), the default import path for the utility class in checkField.ts is as follows:
import {
  FieldDataType,
  ValidationExtensionRule
} from '../../libs/service/validator/validationExtensionRule/ValidationExtensionRule';      
import {UserBasicInfo} from '../../libs/service/validator/validationExtensionRule/type';
import {CustomValidateError} from '../../libs/service/validator/CustomValidateError';
import {OhpmLazyLogger as log} from '../../libs/packages/log';
/**
 * Custom validation rule
 * @param fieldData: Field value.
 * @param userInfo: information about the user who published the third-party package, including:
 *    userInfo.userName: user name of the publisher.
 *    userInfo.userRole: user role of the publisher. The value 1 indicates an administrator, and the value 0 indicates a common user.
 */
export const checkField: ValidationExtensionRule = (fieldData: FieldDataType, userInfo: UserBasicInfo): void => {
  const name: string = <string>fieldData;      // Value of the field to be validated. The following uses name as an example.
  const userName: string = userInfo.userName;  // User name of the third-party package publisher.
  const userRole: number = userInfo.userRole;  // User role of the third-party package publisher. The value 1 indicates an administrator, and the value 0 indicates a common user.
  // The error throwing is divided into two parts: the content of the first parameter of CustomValidateError will be printed in the ohpm-repo run logs (both when publishing third-party packages via the CLI and the ohpm-repo management page), and the content of the second parameter will be printed in the dialog box of the ohpm-repo management page (only when publishing third-party packages through the ohpm-repo management page).
  if (name === 'package') {
    throw new CustomValidateError('Cannot publish package named "package"',
      'Packages named package cannot be published.');
  }
  // Success log printing. Available log levels include log.trace, log.debug, log.info, log.warn, and log.error.
  log.info('Validation successful');  // log.debug('Validation successful');
 };
```

#### CustomExtensionValidationConfig.json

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

#### tsconfig.json

```
// The tsconfig.json file specifies the compilation options and the files required for the compilation in the root directory. The custom plugin file (.ts) is compiled into a .js file.
{
  "include": [
    "plugins/fieldCheckPlugin/*" // Location of the plugin file
  ],
  "compilerOptions": {
    "target": "es2016",
    "experimentalDecorators": true,
    "emitDecoratorMetadata": true,
    "module": "commonjs",
    "rootDirs": [
      "./src",
      "./test"
    ],
    "typeRoots": [
      "./node_modules/@types"
    ],
    "types": [
      "node",
    ],
    "resolveJsonModule": true,
    "outDir": "./plugins/outDir",   // Output location of the file after the compilation
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "alwaysStrict": true,
    "noImplicitReturns": true,
    "skipLibCheck": true
  }
}
```
