---
title: "Document Generation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arktsdoc-generation
fileName: ide-arktsdoc-generation
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > ArkTSDoc Generation"
updated: "2026-12-03 06:51:14"
---
# Document Generation

DevEco Studio makes it easy to create ArkTSDoc documentation using the Generate ArkTSDoc feature. With this feature, you can quickly generate reference documents for variables, methods, APIs, classes, and other information that you want to expose from your code.

Since DevEco Studio 6.1.0 Beta1, ArkTSDoc supports multi-module export and allows you to exclude specific directories from the export.

- You can generate ArkTSDoc documentation for .ets, .ts, .js, and .md files in your project or directory.
- Only exported variables, methods, APIs, and classes are included in the generated ArkTSDoc documentation. Unexported items are not included.
- If you choose to export documentation for the entire project or directory, the generated ArkTSDoc documentation will maintain the same directory structure as the original.

#### Procedure

1. On the menu bar, choose **Tools** > **Generate ArkTSDoc...** to open the **Generate ArkTSDoc** dialog box.
2. Set the scope for generating ArkTSDoc documentation. You can export the entire project, a single module, multiple modules, a specific directory, or a single file.
  Click the drop-down arrow next to **Modules** to display all modules, and select one or more modules as the export scope. When there are many modules, you can use the search feature to quickly locate a module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/RSgnCI8ATpaQgCrbvHzgQg/en-us_image_0000002792863756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=445FE0E01D0E3A20766F12F3A3F9D78AC326F78983A50B3EAF0191D8EC162F1A)
3. During export, exclude target directories via **Command line arguments** with the **-e** subcommand. Separate multiple directories with semicolons (;). Paths starting with **./** denote the project root directory.
  Since DevEco Studio 6.1.0 Release, the **Command line arguments** field supports Ant-style path patterns, where **?** matches a single character, matches a single directory or file name, and matches zero or more directories at any level.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/o5smBLndTvSF0ogyoa2BNg/en-us_image_0000002821823667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7AFA670300C2E42756DC00FD3BA7B79F767D2419C10D6BF333773567CBAA65E)
4. After entering the destination path in the **Output directory** field, click **Generate**.
5. To enable the ArkTSDoc documentation to automatically open in the browser after being generated, select **Open generated documentation in browser**. When you are done, click **Generate** to start the scanning and documentation generation.
  The left panel of the generated ArkTSDoc mirrors your project's directory structure, while the right panel allows you to navigate to specific variables, methods, APIs, or classes in the documentation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/gFicLAIlTgauyiGzddSmQA/en-us_image_0000002821743663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F3EAFFD3DBBD3334EA2D41320B605DBF38CDE82B360D4343BAA370313C56C6A)
  If the **Open generated documentation in browser** option is not selected, a notification will pop up in the lower right corner of DevEco Studio after the documentation is generated. You can click **Go to Folder** to navigate to the generated ArkTSDoc folder and open the **index.html** file in a browser to view the documentation.

#### Example of Generated Documentation

Comment format: Currently, only the

/** */

comment format is supported. It also supports

standard tags

such as

param

and custom tags such as

myTag

for generating documentation.

```
/**
 * Prints "log" logs.
 *
 * @param { string } message - Text to print.
 * @myTag
 * @since 11
 */
```

Sample code:

```
/**
 * Defines the demo class
 *
 * @since 11
 */
export class Demo {
    /**
     * Prints "log" logs.
     *
     * @param { string } message - Text to print.
     * @myTag
     * @since 11
     */
    static log(message: string): void {
        
    }
}
```

Example of generated ArkTSDoc

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-PkWWdXDQ4aqVOdUmjVZpA/en-us_image_0000002793023718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F8770EE22A72AB2F1304AFF2352A1B067A9CCF724A9BB8A71DFAD7DE0A1D0C6)
