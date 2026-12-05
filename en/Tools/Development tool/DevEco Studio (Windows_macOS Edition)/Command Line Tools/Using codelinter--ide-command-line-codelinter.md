---
title: "Using codelinter"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codelinter
fileName: ide-command-line-codelinter
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools"
updated: "2026-12-03 06:50:17"
---
# Using codelinter

codelinter is used to check and fix ArkTS/TS code via CLI. It can be integrated into gated check-in or continuous integration environments.

The codelinter command format is as follows:

```
codelinter [options] [dir]
```

**options**: optional parameters. See [Table 1](#table25697717185).

**dir**: root directory of the project to be checked. This parameter is optional. If this parameter is not specified, the current context directory is used by default.

| Option | Description |
| --- | --- |
| --config/-c *<filepath>* | Specifies a rule configuration file for codelinter check. *<filepath>* specifies the save path of the rule configuration file. |
| --fix | Specifies whether to execute QuickFix together with codelinter check. |
| --format/-f | Specifies an output format of the check result. Currently, the default, JSON, XML, and HTML formats are supported. If this parameter is not specified, the default format (text format) is used by default. |
| --output/-o *<filepath>* | Specifies a path for saving the check result and prevents the check result from being displayed in the command line tool. *<filepath>* specifies the path for saving the code check result. The value can be a relative path or an absolute path. If **--output** is not used, the check result is displayed in the CLI by default. |
| --version/-v | Displays the codelinter version. |
| --product/-p *<productName>* | Specifies a product for which codelinter check takes effect. *<productName>* indicates the name of the effective product. |
| --incremental/-i | Checks the incremental files in the Git project (which includes added, modified, and renamed files). |
| --language/-l <language> | Sets the codelinter language to Chinese (**cn**) or English (**en**). The default value is **en**. |
| --help/-h | Displays help information about the codelinter command. |
| --exit-on/-e <levels> | Specifies the alarm severities at which a non-zero exit code needs to be returned. The alarm severities include **error**, **warn**, and **suggestion**. To specify multiple severities, separate them with commas (,). The exit code is calculated as follows: A 3-bit binary number is used, where the bits (from the highest to the lowest) correspond to the error, warn, and suggestion severities, respectively. If the severity is configured in the command line and the code check result contains the severity, the binary value is 1. Otherwise, the binary value is 0. The exit code is the decimal equivalent of this binary number. Examples: If the command is configured with **--exit-on error**, and the code check results include error, warn, and suggestion alarms: The binary number for the exit code is 100, and its decimal value is 4.If the command is configured with **--exit-on error**, and the code check results include warn and suggestion alarms: The binary number for the exit code is 000, and its decimal value is 0. |

1. Execute codelinter code check and repair. If your project has multiple products, run the **--product/-p** command to specify the product for which the code check takes effect and the root directory of the project to be checked.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/bi_0VZeASD2UT52JI9Xlfw/en-us_image_0000002821823877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E20A301ED6388DA63D3A2C66966EC61E228711883B255D35349B16BA3DAB4BAE)
  - Use the command line tool in the root directory of the project.
    1. Run the codelinter command In this case, the code of the TypeScript/ArkTS file in the project is checked according to the default codelinter check rule. After the check is complete, you can view the code-linter.json5 file in the corresponding path as prompted.
      ```
      codelinter // Execute codelinter check.
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/oi2oiEbmQki3dLadtvCnRg/en-us_image_0000002793023930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CCA5E167B8FCA96702E47D4C08C3A401994007C783730CD5FD4A9D9D26C9278)
    2. Specify the code-linter.json5 rule configuration file to be used for code check:
      ```
      codelinter -c filepath // Specify the path to the rule configuration file.
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/qPgKiVbbTKG28gYqdBLhHg/en-us_image_0000002793023928.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D62DF2F544999280BB6E5C748700A2EB34EF1CBB2DA233D0D0515BB6CF34DAD)
    3. Perform codelinter check for a specified project based on the specified rule configuration file. Some alarms that can be cleared are automatically fixed.
      ```
      codelinter -c filepath --fix // Fix the alarms in the project.
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/iW7WojXcTLSuO7aZACCRGg/en-us_image_0000002793023926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4F02971D573D878BAEE12E9EAD1DA8F300444EC1B8FC72FD06009E458B1BF80)
  - Use the command line tool in a non-root directory of the project.
    1. Run the following command to specify the project directory or file path to be checked. In this case, the code of the TypeScript/ArkTS file in the project is checked according to the default check rules. After the check is complete, you can review the rules in the code-linter.json5 file indicated in the check result.
      ```
      codelinter dir [filepath] [dir1] // Specify the project directory or file path to be checked. filepath indicates the file path, and dir and dir1 indicate the project directories. Multiple directories and file paths are allowed.
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/Zfm-8DhzTKmOAQC65bQ6gQ/en-us_image_0000002821823881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE3164E63893B4F2607256CE69E789BDE6B39B5322D6055AB0BBD3172C27A671)
    2. Specify the codelinter rule configuration file.
      ```
      codelinter -c filepath dir // filepath indicates the save path of the specified rule configuration file, and [dir] indicates the root directory of the project to be checked.
      ```
    3. Perform codelinter check for the specified project based on the specified rule configuration file and fix issues that can be auto-fixed.
      ```
      codelinter -c filepath dir --fix // Fix the alarms in the project. Multiple project paths are allowed.
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/9DlRKXcoQ1-OKfWoreyhIw/en-us_image_0000002821823879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=79D732CC44EDDEDDEEA14821111272D85D72F2BCCFE55DFA57F3178CD2F770CB)
2. Run the following command to specify the output format (for example, JSON) of the check result. The check result is displayed in the CLI.
  ```
  codelinter [dir] -f json // [dir] is the root directory of the project to be checked.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/LnS2XmVWSXOQ4wV3VX35gw/en-us_image_0000002793023932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1403E3B3E8A024DFE060877C3F1A51FA41D972A9E1D649F7C52023BBEC8609ED)
3. Run the following command to specify the code check output format and its save path. In this case, the check result is not displayed in the CLI. You can view the check result in the specified path.
  ```
  codelinter [dir] -f json -o filepath2     // [dir] indicates the root directory of the project to be checked, and filepath2 indicates the path for storing the code check result.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/C1q1GeXaRburkh4UALF58g/en-us_image_0000002792863976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE5E217C7A425EA503F8C85A25CBA9FF014B2D75732046A20E4BD4EC785A95BF)
