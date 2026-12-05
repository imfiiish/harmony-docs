---
title: "Visual Editing of String Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-string-editor
fileName: ide-string-editor
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:51:12"
---
# Visual Editing of String Resources

#### Overview

During app development, string resources are scattered in multiple directories (such as **resources/base/element/string.json**, **resources/zh_CN/element/string.json**, and **resources/en_US/element/string.json**). Manually switching between files to view and edit these resources is inefficient.

The visual editing capability for string resources displays information of all string resources (including their names, values, and directories) in a unified table to improve readability. In addition, it allows you to create new resources in the visual UI, and edit resource values, copy/paste resources, and delete resources directly in the table, improving development efficiency. This feature is applicable to scenarios involving multi-language/multi-device adaptation, cross-project/cross-module sharing of string resources, and resource localization.

#### Procedure

1. Double-click the **string.json** file in the **resources** directory and click **Open editor** in the editor pane to open the visual editing page for string resources.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/hnB0FywHRjqpcLT_QK-cTw/en-us_image_0000002821823237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED7053382CF2BC7C28846B994EDC5A52CD809280BB9E5533CE3DAC4630A39D6)
2. An example of the visual table for string resources is shown below. The **Name** column displays the resource names, **Resource Folder** displays the resource directories, **base** displays the resource values in the default resource directory, and the columns after **base** (such as **aa_ET-wearable**) display the resource values in the qualifier directories.
  Qualifier directories are arranged alphabetically in the columns following the **base** column.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/e3LnWxBlRhqhChutJWT3dA/en-us_image_0000002821743233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F8D691670B56EA625984445EE6ED12607C97921C8340A800B689B19EA536B05)
3. On the visual editing page, you can create string resources and qualifier directories, filter qualifier directories, and edit table content.
  - Creating a resource in the base directory
    Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/-dRU2Q-aRwmYnyuKFdMR6Q/en-us_image_0000002793023296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE138FDE9AADB06D7E9E922C2CA85AE7142BBCEFCAB1CD98B36AD5F849014BC2) at the top to open the wizard for creating a string resource. Enter the resource name (**Name**) and the resource value (**Value**), select a resource directory (**Resource folder**), and click **OK**. After the resource is created, it will be written into the corresponding **string.json** file and displayed in the visual table.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/4lcdh7rkQayl1z4_xo_Kjg/en-us_image_0000002792863330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8FD2D0058D5CD048179D0CEDF753B710D5B44183F2E4B20CAE00E4A07BBD427)
  - Creating a qualifier directory
    Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/M1f8473XQBy4wvV3xqyaYA/en-us_image_0000002793023298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=680DCB7CD4D691E90DC4E5FFE4063B8CA1B634C997B520052491AA632F1EE3DF) at the top to open the wizard for creating a qualifier. Select the resource directory path via **Source set**, select a [qualifier](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#qualifiers-directory) under **Available qualifiers**, and click **OK**. Once created, the qualifier directory is displayed synchronously in both the project directory and the table.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/qy_J3wVnSIqDxzFJua0lAQ/en-us_image_0000002821743249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1516470019B8A6B95BFA3643CC29CE656A7DC05B5264566F3ED24A2A2F0CE5C0)
  - Filtering qualifier directories
    The filter box at the top allows you to filter qualifier directories and defaults to **Show All Qualifiers**. After you select a qualifier, the table displays the **Name** column, **Resource Folder** column, **base** column, and the selected qualifier columns.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/__mUePQxSpWXTNJe2AMUTg/en-us_image_0000002821823243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9C6FA3AC3297F85EE677EB995A3B5483367F5D7DBA5F7A48E175EB26EB6C323)
  - Editing resource values
    Select a cell in the **base** column or a qualifier directory column to display and edit its current value in the input box at the top, or double-click a resource value cell to enter edit mode directly. After editing, click outside the cell to lose focus or press Enter to save the changes. The updated resource value is written to the corresponding **string.json** file and displayed synchronously in the visual table.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/siEPqhBaSt-TNXJ06VV2OQ/en-us_image_0000002792863334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=263C26E139A14DD79646FB5A1D5DEFA2FE89CB93915FA5A57A401A6FDFC30D3D)
  - Selecting multiple resources
    This feature is supported since version 26.0.1. You can use the following keyboard and mouse combinations to select multiple rows in the table simultaneously. Once multiple rows are selected, you can perform batch operations such as batch copy and paste or batch deletion.
    - Ctrl+Click (Command+Click on macOS): Selects or deselects a row to toggle its selection state.
    - Ctrl+Shift+Click (Command+Shift+Click on macOS): Continuously selects rows from the currently selected row to the target row.
    - Click: Cancels multi-row selection and switches to the single-cell selection mode.
      Clicking the refresh button ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/oZ2bL1c5SuyJuCiVBvxr5w/en-us_image_0000002793023302.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=94E816AABBF3F6452459D42CE3207ECDFAC32E64E9B7DFDA25DE7BADB74B946C) cancels multi-row selection.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/vpsc0_jJTW24n-7ty1le_w/en-us_image_0000002821743251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=508AAF7F4D8CA3A5A497DB44B5EC24685ADDB437AF3437B20D3D6DF6E652B78E)
  - Copying resources
    This feature is supported since version 26.0.1. Right-click a selected cell or row in the table and choose **Copy Line** to serialize the selected data into JSON format and write it to the system pasteboard. Both single-row and multi-row copying are supported.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/Ar-51368SUy8Es92YfTI_w/en-us_image_0000002821823235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0527579300F2B81FCF434CFBF3F4FF10877A784B167059DC15C04F21A9571279)
  - Pasting resources
    This feature is supported since version 26.0.1. Right-click in the visual table of the target module or project and choose **Create & Paste Line** to paste the copied resource content. During pasting, resources are added only to the qualifier directories that already exist in the target module or project.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/jTppMTO_SCeyVZ8Mr9834g/en-us_image_0000002821823247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=7876D26F237F5F17BDFBF7FCDE351B3D8223696EB3C75E2A708A15ACD52002D1)
    If the pasted data contains resources with the same names as existing ones in the current table, a dialog box pops up with the following options:
    - Cancel: Cancel the paste operation.
    - Ignore: Create only non-conflicting items and skip resources with the same names.
    - Overwrite: Overwrite resources with the same names using the new values.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/UVMThA7WReGvxE1i8hSDqA/en-us_image_0000002821823245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2089D7C5241118F2BE1F6EA78FC8E73C78749F794D73B1056AABC8209215AD3)
  - **Navigating to the source string.json file and resource declaration**
    Right-click a selected non-empty cell and choose **Go to Declaration** to open the corresponding **string.json** file and navigate to the string declaration.
    Selecting a cell in the **Name**, **Resource Folder**, or **base** column navigates to the **string.json** file in the **base** directory, whereas selecting a cell in a qualifier directory column (such as **aa**) navigates to the **string.json** file in the corresponding qualifier directory.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/0yTFgl1VSc6MTXSc-HjIXA/en-us_image_0000002792863340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1729F27F22B9C7520F9B3626A091023D92A216AEB7962035EC6381CCAFB5B11B)
  - Deleting a resource value
    Right-click a selected resource value under the **base** directory or a qualifier directory, and choose **Delete string** to delete the selected resource value.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/9M7ONkVHTciuIRLv5XnoHA/en-us_image_0000002792863338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E14DFF47B72005F85CAB84EEC47E408868E881F23E51D2268CD29DD1EE55095)
  - Deleting a resource
    Right-click a selected cell in the **Name** or **Resource Folder** column, choose **Delete key**, and click **OK** in the confirmation dialog box that pops up to delete the corresponding resource from the **base** directory and the qualifier directories.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/nW5pXwKpTQa5aLh7T2lmwQ/en-us_image_0000002792863342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C902C1BE9BA3BBC7B78368CF38C3D252B823A174DC472713A81699D9C1A3B32)
    This feature is supported since version 26.0.1. Right-click multiple selected rows in the visual table, choose **Delete key**, and click **OK** in the confirmation dialog box that pops up to delete the corresponding resources in batches from the **base** directory and the qualifier directories.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/7OINaerCQSCcybsUcEgGHg/en-us_image_0000002821743247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=883857D62B2D6B1FEA0D8606836EB8EED8F323D4D27506A90CB79D9948113C8C)
