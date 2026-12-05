---
title: "What should I do if 'Cannot find module XXX or its corresponding type declarations' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-4
fileName: faqs-compiling-and-building-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:22"
---
# What should I do if "Cannot find module XXX or its corresponding type declarations" is reported during compilation?

- Scenario 1:
  **Symptom**
  When the native .so file is referenced during stage model project compilation, "Cannot find module XXX or its corresponding type declarations." is reported.
  **Solution**
  For stage model projects, the compilation and build process includes syntax validation for exported symbols in native (.so) files. If a project references a native file (.so) that has no corresponding declaration file (.d.ts), the syntax validation tool reports an error, indicating that the corresponding declaration file cannot be found.
  To resolve this issue, try the following solutions:
  1. Create the types/libxxx directory in the corresponding cpp directory, add the index.d.ts file to the directory to declare the type symbols in the native file, and add the oh-package.json5 configuration file for the verification tool module querying.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/w8YAOEwDQ6ak1XgunjOoOQ/en-us_image_0000002229604373.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE4015D1E78EBABC2109D3146A9182094677AA6D7C30D6140F8B8D94B73C4EF3)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/UF7SDYxGSwW4w8OWf8842w/en-us_image_0000002194158980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BCE38B77226682C33CA808683BED369B960BE4B9383E837039DA603B2674D76)
  2. Add the local dependency of the native file to oh-package.json5 in the module referenced by the native file, and click Sync Now to synchronize the project as prompted. The following figure uses the entry module as an example to describe how to reference a native file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/cnFQMtBVRz2tjjFnHxmfNw/en-us_image_0000002194318572.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CBA1B0A31D9459F5384960258FDCBAE072E1F69DC4F11C4E731FE28784F413E)

- Scenario 2:
  **Symptom**
  During the compilation of a stage model project using API version 11, the error "Cannot find module '@kit.xxx' or its corresponding type declarations" is reported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/mQBcV3bhTFyJHAcKETvUbg/en-us_image_0000002229758849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=28B54531A7E2C04CEEC4F5C007A8DCCC73DF609A210BD63080F4B73A491ED574)
  **Possible Causes**
  This problem occurs when DevEco Studio NEXT Developer Preview1 or a later version is used. In the newly created API 11 stage model file, the **import** mode is changed to **import xxx from '@kit.xxx'**. If the SDK uses a version earlier than HarmonyOS NEXT Developer Preview1, a compilation error is reported because the old SDK does not support this import mode.
  **Solution**
  Update the SDK or DevEco Studio.
  - If the DevEco Studio between DevEco Studio NEXT Developer Preview1 and HarmonyOS NEXT Developer Beta1 (5.0.3.300) is used, choose Tool > SDK Manager on the menu bar, update the SDK to HarmonyOS NEXT Developer Preview1 or later version, and compile the project again.
  - If DevEco Studio of HarmonyOS NEXT Developer Beta1 (5.0.3.300) or a later version is used, the SDK is installed together with the DevEco Studio software package. You can download the latest version of DevEco Studio from Download Center.
- Scenario 3:
  **Symptom**
  When a third-party package is referenced, the build fails and the error "Cannot find module 'xxx' or its corresponding type declarations" is reported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/gV-zJn24QhO4fVStdiZARA/en-us_image_0000002229758853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=E04B8311B2D664841F329B48B8FB8DC16EC1E98089FB44D530A8D329FEE9FEE6)
  **Solution**
  Go to the module-level or project-level **oh-package.json5** file and check whether the third-party package has been installed. If not, run the **ohpm install** command to install it. If yes, check whether the **main** field is correctly configured. If not, set it to the correct entry file.
- Scenario 4:
  **Symptom**
  A path is directly added to the end of the referenced package path, leading to path obfuscation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/volO_el5TwmHKWvmtRH7kQ/en-us_image_0000002194158984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=70B88E4FEE9340E091DE636769A029168940E1FCD32E4906C766FDAD56D1EDEB)
  The module cannot be found if the package is referenced as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/z-n_kYAuQrabA1dfpm0Hqg/en-us_image_0000002229758861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=055B811DD3C0870ABF0F2E1F4D508CCFDCDFB9D779D2DF1BD5D7604C62B0D277)
  **Solution**
  Use the recommended reference mode as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/slMD2CzNQq-gfeWJCUJDMg/en-us_image_0000002194158972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A923FA3213427A5DA7C01B1A97508A9A53696003D5BF6F838D92793E772CFE)
- Scenario 5:
  **Symptom**
  The **oh-package.json5** file of referenced module is incorrectly configured. After the **ohpm install** command is executed and the dependency is successfully installed, the module still cannot be found.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/c-_1IbD1TyKlQiyOButcvg/en-us_image_0000002194158976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F3F70C6351718671CBA493F8C9875ECFA16D04D888D79D5FF322EBDC5532584)
  The **types** field is incorrectly configured in the **oh-package.json5** file of the referenced module.
  This field takes precedence over the **main** field. In other words, if the value of **types** field does not exist or is incorrectly configured, an error is reported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/uEEfsZSPSrKKoveu9cNAgw/en-us_image_0000002229604353.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=75D07CC1D0C41621BDA1B2053EE8245B897B54BDE389B409C188E3B87E0369AC)
  **Solution**
  If the package does not contain the d.ets declaration file, delete this field. If the configuration is incorrect or does not exist, an error is reported.
- Scenario 6:
  **Symptom**
  The name of the module referenced in **dependencies** of **oh-package.json5** is different from that imported in the code.
  When using **import** in the code, you should use **HAR** (uppercase) instead of **har** (lowercase) configured in **dependencies**. Ensure that a consistent file name is used. Otherwise, an error is reported in the Linux system, indicating that the module cannot be found.
  **Solution**
  Ensure that the values for reference and import are the same.
- Scenario 7:
  **Symptom**
  The value of the **main** field in **oh-package.json5** of the referenced module is inconsistent with the actual file name.
  **Solution**
  Ensure that the value of the **main** field to be in the same letter case as that of the actual file name.
- Scenario 8:
  **Symptom**
  The stage model project fails to be built, and "Cannot find module '@bundle:rollup_plugin_ignore_empty_module_placeholder' or its corresponding type declarations" is reported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/q0F-ssBMRRCvLOiv2FmESQ/en-us_image_0000002229758841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1DC4926EE1293C535159C8CA9F84DFC000AC53E053BFFCDAFAFD7271743C617)
  **Solution**
  The project references a .d.ts file that does not have the corresponding implementation file. Do as follows:
  1. Search rollup_plugin_ignore_empty_module_placeholder in the build directory to locate fault module.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/2-QdgoLRSuSALyPMFotwYw/en-us_image_0000002194158956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA1399594EDEC8843115D49263B2E2162CE1290409AB4A3B0A16C002D9C7FDCB)
    Enter **rollup_plugin_ignore_empty_module_placeholder** in the text box to locate the intermediate file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/fYP3N14AS9OxrxkvN-aAXQ/en-us_image_0000002194158964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2440288DEB39954197179E262FAF36EF125A98F9CF4552D76C24E7FC03CDE21)
  1. Add the explicit type symbol to the referenced type file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/Cz80WVZQQiSbKEOsdoQrfw/en-us_image_0000002229758865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F236A47E28FF5547E2D277912BEB00B5E2182AA11E7C8FE343991B6CC46D429)
  1. Check whether the value type symbol is referenced from the d.ts or d.ets file. Do not declare value variables in the declaration file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/B9RHX-_JQhumvuxdb4SzQQ/en-us_image_0000002194158968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3F9C9F26BEF8969131802133C4DD77C618867DBE5EDA42AC65C874C1EFB7E05)
