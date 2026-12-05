---
title: "Code Refactoring"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-refactoring
fileName: ide-code-refactoring
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:51:00"
---
# Code Refactoring

#### ArkTS/TS Code Refactoring

#### Extract

This refactoring offers a safe, convenient way to extract selected code block or expression into a new method, constant, interface, variable, or type alias in the local scope. In the editor, select the code fragment you want to extract, right-click it, choose **Refactor** from the shortcut menu, and select a refactoring.

The Extract Type Alias refactoring is only available for TypeScript.

The Extract Method refactoring works for both code blocks and complete statements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/1aijzToOT-W0oRuvhSUz0w/en-us_image_0000002792864024.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A8CE62825017DB266B798A605034F069CA0B6E9CF56E2A9961CAFBF9FAF4313)

In ArkTS code, you can extract code for invoking a component into an @Builder decorated method, or extract a component attribute expression into an @Styles or @Extend decorated method.

**How to use**: Select the component or attribute for which you want to extract code, right-click it, choose **Refactor** from the shortcut menu, and select **Extract Method...**. Private attributes of components can be extracted into @Extend decorated methods, and universal attributes can be extracted into @Styles or @Extend decorated methods.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/zeM8HPMnRTq_IyCGkt8-lg/en-us_image_0000002821743933.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=452AD1F2070570EFFF8555DC7D80CBA6610BB9B005FD0BD428D25558E207A81A)

You can extract a constant from a single-line expression.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/wBQSsmzXRHSzVdGHstRk5w/en-us_image_0000002821823931.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C65A7B115A37E10C519F99CDD2556221D83E559E7B170E7D04D9CB99A643471)

You can extract an interface from the variables of the selected object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/1lGONihzRx-GdZx9r8CnYQ/en-us_image_0000002821743931.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=60E55501BAD200600A0D0B35E6DB6B1300C0ABD5408ACD3B78B979D8566A80CB)

You can select an expression and extract it into a variable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/CeeYSfTGTZSdB4fOxIcy0A/en-us_image_0000002821823927.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=339CCC3C51A534EDDE66160B2F486B8ECB2D888AB17317FC4568FF0011513116)

#### Convert

Within refactoring, several useful conversion options are provided, as listed in the table below.

| Option | Description | How to Use | Programming Language |
| --- | --- | --- | --- |
| Convert to class | Converts a function in the JS source code into an ES6 class. | Click or select a function name, right-click **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. NOTE: If the function is being referenced in the current project, conflicts may occur. In this case, find references to it through **Find Usages**, and then click **Do Refactor** to ignore the conflict and execute the conversion; alternatively, modify the code in all places where the function is referenced to solve the conflict, and then execute the conversion again. | JS |
| Convert to anonymous function | Converts an arrow function into an anonymous function. | Select the variable assigned to the desired arrow function, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS |
| Convert to named function | Converts an arrow function into a named function. | Select the variable assigned to the desired arrow function, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |
| Convert to arrow function | Converts an anonymous function into an arrow function. | Select the variable assigned to the desired anonymous function, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |
| Convert default export to named export | Implements conversion between default exports and named exports. | Fully select a default export statement, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |
| Convert named export to default export | Fully select a named export statement, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. |  |  |
| Convert named imports to namespace import | Implement conversion between namespace imports and namespace imports. | Fully select the desired import statements, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |
| Convert namespace import to named imports | Fully select a namespace import statement, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. |  |  |
| Convert to template string | Converts a string into a template literal. | Select a string or entire expression, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |
| Convert to optional chain expression | Converts a null check expression into an optional chain expression. | Select the desired consecutive null-checking expression, right-click and choose **Refactor** > **Convert** or press **Ctrl+Alt+Shift+R** (**Option+Shift+Command+R** on macOS), and select the target conversion mode from the displayed dialog box. | JS/TS/ArkTS |

#### Rename

Use the Rename refactoring to change names of variables, methods, object attributes, files, and modules and to correct all the references to them throughout code.

**How to use**: Select the symbol you to rename, (such as a variable, class, interface, or custom component), right-click it, choose **Refactor** from the shortcut menu, and select **Rename...** (or press **Shift+F6**). In the dialog box that appears, enter a new name, specify the scope for the refactoring in **Scope**, and click **Refactor**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/Iw7eqjXHRBeUu0igSUtlSw/en-us_image_0000002821823929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F16AD5A2A9346C97BE4377DF36494D4C70C5FF818E84F122B60389367050E8DD)

You can further specify references that do not need to be renamed. In the **Rename...** dialog box, click **Preview**. In the preview window displayed, right-click the item that does not need to be renamed and choose **Exclude** or **Remove** from the shortcut menu to filter out or delete them. When you are done, click **Refactor** in the lower-left corner to re-execute the rename operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/Y03VnEQDQ06vG6cYJLgONg/en-us_image_0000002821743929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=87D3EB985C7111E886FD878CCED10F3A93686882D9160E9683A344B2685F20A6)

If there is a C++ interface call within the ArkTS file, after you use the Rename feature, the function name involved in the C++ file will also be renamed.

#### Move File

With the Move File refactoring, you can easily move a file between directories. Right-click the file and choose **Refactor** > **Move File...** from the shortcut menu. When prompted, specify the destination directory and click **Refactor** to move the file. Depending on your preferences, you may also select **Search for references** to search for and update the references to the file in the project, and select **Open in editor** to open the moved file in the editor.

Since version 26.0.0, the import method for moved symbols has been optimized for cross-module file movement. When files are moved into or out of a module, **Index.ets** automatically adapts to these modifications.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/HB25FfoWRaCKgh7sRSF7Ww/en-us_image_0000002793023988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6F6D99BF028166B128207D09D4AABE88A87F1B5A69FE6C40FCB1D0865B32BD4)

#### Safe Delete

If you are looking to safely delete files and symbols (variables, functions, or classes) from your code, use this Safe Delete refactoring. If there are references to the item to be deleted, the editor will prompt you to make necessary adjustments.

**How to use**: Right-click the symbol or file you want to delete, and choose **Refactor** > **Safe Delete** from the shortcut menu. Click **OK** to search for usages of the item in the code. If any usage is found, click **Open in Find Window** to view them, or click **Refactor Anyway** to directly delete the item's definition.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/fNqAL41zTr66dUf0K7-9wQ/en-us_image_0000002793023986.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A9FEE13B8E7D149E89D661A0F767A40A9DFDA3C58E07A789312734E8B9D04E2)

#### C++ Code Refactoring

In C++ code, use the reliable refactorings to improve your development efficiency.

#### Inline

The Inline refactoring replaces the macro inline with its expansion. Right-click the macro you want to expand and choose **Refactor** > **Inline**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/UNErp0kjQAGvubXTftLHPQ/en-us_image_0000002793023982.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=804423D573B21A91BB811C4BC85CD33331BC6D1802A12099CE060CFE0813DA55)

#### Swap If Branches

The Swap If Branches refactoring lets you swap if branches of the selected if-else statement and negate its condition.

**Constraints**

- The selected code block must be a complete if-else statement with a pair of braces ({}).
- If the selected if-else statement contains a nested if-else statement, the refactoring only applies to the outermost statement. For the if() -else if()-else() structure, the refactoring only applies to the if-else structure at the last layer.
- The condition of a value assignment statement cannot be negated.

**How to Use**

Right-click an if-else statement, and choose **Refactor** > **Swap If Branches**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/x_dyuQupRlGyVlHLlQTPSA/en-us_image_0000002792864026.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ED83DD7619FF5C017588874332AADB9D2A8F46C3939B47A537569AAB64227DC)

#### Move to Declaration

The Move to Declaration refactoring lets you move a function body from a source file to its declaration in a header file. Right-click a function name, and choose **Refactor** > **Move to Declaration**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/744Dk4tzSsSXxUrm3KURYA/en-us_image_0000002821743927.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CF25AB5788B49D220D913FCB0E8FE5CC0014D79FC67884E7F59674AC8ACF4DE)

#### Move to Implementation

The Move to Implementation refactoring lets you move a function declaration to where the function is used. Right-click a function name, choose **Refactor** > **Move to Implementation**, and select the destination file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/QA_7HWJNTyiK5I3e9sTo2Q/en-us_image_0000002821823935.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DCB031886C49639E9D4CC59888A390AF15F45EB19D3E78AC25811E0BE586209)

#### Convert To Raw String

With the Convert To Raw String refactoring, you can convert a string that contains escape characters (\n, \t, \", \\, \') into a raw string. Currently, only standard strings are supported. Other strings, such as u8-prefixed strings, are not supported.

Right-click the string you want to convert, and choose **Refactor** > **Convert To Raw String**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/V-Gh4UGpQeK2po351lTZrw/en-us_image_0000002792864028.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=49633E0D1A635A4C92365332F0946B19CD73D457ACFE40D7428ED64304F3CE5E)

#### Generate-Constructor

Within refactoring, you can generate a default constructor for member variables of a class.

**Constraints**

1. Uninitialized member variables of a class are not supported.
2. This refactoring does not work in locations other than the class keyword, class names, and curly braces.
3. This refactoring does not apply to classes that already have a constructor with input parameters.

**How to use**: Right-click a class name, and choose **Generate...** > **Constructor**; when prompted, click **Define**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/D2jTMg2kRXWhkKdugvmkow/en-us_image_0000002792864022.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CA394F9CD89FE7DD74BDC15DF18B92EE98ABEF5E66E4511C7489E6B44A3838A)

#### Extract Variable

The Extract Variable refactoring enables you to create a local variable for the selected expression. Right-click an expression, and choose **Refactor** > **Extract Variable**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ULx2CndWRiqXdfJu5j1-Ag/en-us_image_0000002792864020.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=19CECEE69D512B2FFC37BEE23DD4AF68980FEEDE3CC0EE47231670BA8A523299)

#### Remove Using Namespace

The Remove Using Namespace refactoring lets you remove a namespace to avoid name conflicts. Right-click the namespace you want to remove, and choose **Refactor** > **Remove Using Namespace**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Yju-9-HKT86nCEvAefPAOw/en-us_image_0000002793023984.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACB51BBB604CB078CE344C59FE2F8F195727E746A5588F2923651A069AFC9C09)

#### Add Using

The Add Using refactoring lets you add a using declaration to define a type alias. Right-click the code where you want to add a using declaration, and choose **Refactor** > **Add Using**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/KS-swXR1SbaJD08OplWvmg/en-us_image_0000002821823933.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AD52D43B3CE696B2F40B4326EBBC0023997CD7BFBE485952B7B6BF730653DAB)

#### Expand Auto Type

The Expand Auto Type refactoring lets you replace the auto type with the inferred type. Right-click the **auto** keyword, and choose **Refactor** > **Expand Auto Type**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/5oG_HVJRTDKFLH_xfRkzlA/en-us_image_0000002821743925.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD184AAF6F739DA6848021F3AABF51568C3CE06472C4DE499224FC80AFA4DAFE)

#### Generate-Copy/Move Members

Within refactoring, you can generate implicitly-declared copy/move members in a class. Right-click the class for which you want to add implicitly-declared copy/move members, and choose **Generate...** > **Copy/Move Members**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/TDFMvQRgSr-Pku1E88QRmw/en-us_image_0000002793023990.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E30FCD380152F87177C7B2FD24B9A44BE06F539E0E23AEC1C7D706684521D59)
