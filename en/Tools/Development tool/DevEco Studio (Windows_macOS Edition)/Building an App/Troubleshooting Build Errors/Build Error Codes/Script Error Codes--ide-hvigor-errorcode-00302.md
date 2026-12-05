---
title: "Script Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-errorcode-00302
fileName: ide-hvigor-errorcode-00302
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Troubleshooting Build Errors > Build Error Codes"
updated: "2026-12-03 06:51:22"
---
# Script Error Codes

#### 00302001 Unit Tests Not Supported in the FA Model

**Error Message**

FA mode does not support unit test.

**Symptom**

The FA model does not support unit tests.

**Possible Causes**

Unit tests are executed using commands in the FA model project.

**Solution**

Do not perform unit tests on FA model projects.

#### 00302002 Failed to Find the Plug-in During Module Initialization

**Error Message**

The XXX plugin was not found when initializing the YYY module.

**Symptom**

The *XXX* plug-in cannot be found during module initialization.

**Possible Causes**

The **module.type** field in the **module.json5** file is inconsistent with the system plug-in exported from the **hvigorfile.ts** file.

**Solution**

Ensure that the value of **module.type** in the **module.json5** file of the module is the same as the system plug-in exported from the **hvigorfile.ts** file.

#### 00302013 Root Node Not Ready for Build

**Error Message**

The root node is not yet available for build.

**Symptom**

The root node is not ready for build.

**Possible Causes**

1. The API is called in hvigorconfig.ts. The execution time of this file is earlier than that of nodesInitialized. As a result, the API fails to be called.
2. DevEco Studio and Command Line Tools come with the hvigor plugin preinstalled by default, so no additional configuration is required. If there are multiple hvigor plugins in the environment, multiple plugins may be detected during the build process, resulting in an error.

**Solution**

1. When calling the API in hvigorfile.ts, make sure that the execution sequence complies with Hvigor lifecycle execution sequence.
2. If dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin, remove them.
3. If the package.json file of a plugin listed in dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin in its dependencies, move them to devDependencies of that plugin.
  Locate the plugin installation path by printing the following information via the **hvigorconfig.ts** or **hvigorfile.ts** file:
  ```
  import { hvigor } from '@ohos/hvigor';
  console.log(hvigor.getParameter().getWorkspaceDir())
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/pckEjEmhTl26KVuz3vfmcA/en-us_image_0000002793023112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=295ACDCBA8A6AB3AE1BF0F2419F4D7921D1773550D481FA589060044C979A4DA)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/W33dcCs5TbKVkdOM7mXrbQ/en-us_image_0000002793023130.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=D85F7C515A4A3F9E0A6C50A76642537B34035F6373939F99CC31AD5A2968D327)
4. Locate the running hvigor by printing the following information via the hvigorconfig.ts or hvigorfile.ts file. If hvigor is located under node_modules, delete that node_modules directory.
  ```
  console.log(require.resolve('@ohos/hvigor'));
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/PwK3yGAzS72Yhcx8UI3VXA/en-us_image_0000002793023122.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC5B26E42067BD2711A878C704260E2A31194667516459C964EB7D53EDBB0255)

#### 00302014 hvigorConfig Not Ready for Build

**Error Message**

The hvigorConfig is not yet available for build.

**Symptom**

**hvigorConfig** is not ready for build.

**Possible Causes**

DevEco Studio and Command Line Tools come with the hvigor plugin preinstalled by default, so no additional configuration is required. If there are multiple hvigor plugins in the environment, multiple plugins may be detected during the build process, resulting in an error.

**Solution**

1. If dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin, remove them.
2. If the package.json file of a plugin listed in dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin in its dependencies, move them to devDependencies of that plugin.
  Locate the plugin installation path by printing the following information via the **hvigorconfig.ts** or **hvigorfile.ts** file:
  ```
  import { hvigor } from '@ohos/hvigor';
  console.log(hvigor.getParameter().getWorkspaceDir())
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/lG4TsjWeRuG8E2xdc8Vegw/en-us_image_0000002821823071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=86E1CBFB8CA11B7901C0A6765DECC2A81F9AC360846C61404DC0B02DD7AC4E52)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/C7mt9KTDRuWMNpC7XCrX3Q/en-us_image_0000002792863152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF8ED138335013FD8C8D4D5D798DA9780BEC9226D264B98C7BF33577B913E384)
3. Locate the running hvigor by printing the following information via the hvigorconfig.ts or hvigorfile.ts file. If hvigor is located under node_modules, delete that node_modules directory.
  ```
  console.log(require.resolve('@ohos/hvigor'));
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/ocIe3wQ3SKCg-OF5jOtbtQ/en-us_image_0000002821823067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D3746F78479B29FC0ACE13B8BD713F423A9B78490DA9BA90B7640C64A7A8DEA)

#### 00302015 An Exception Occurs When the Internal hook Function Is Called.

**Error Message**

XXX in hvigorfile at XXX.

**Symptom**

An exception occurs when the internal **hook** function is called.

**Possible Causes**

An exception occurs when the **hook** function in the node is executed.

**Solution**

Call the API correctly by referring to the [extended API document](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-apis).

#### 00302016 Lack of System Plugins in hvigorfile.ts of the Stage Model Project

**Error Message**

Invalid exports, no system plugins were found in hvigorfile: XXX.

**Symptom**

Export failed. No system plug-ins are found in **hvigorfile**.

**Possible Causes**

1. The system field is missing in hvigorfile.ts.
2. appTasks, hapTasks, hspTasks, or harTasks used in hvigorfile.ts does not exist.
3. The hvigorfile.ts file does not use export default for its export.

**Solution**

1. Ensure that the system field exists in hvigorfile.ts.
2. Verify that the project-level hvigorfile.ts uses appTasks, and the module-level hvigorfile.ts uses hapTasks, hspTasks, or harTasks.
3. Ensure that hvigorfile.ts uses export default for its export.

Example:

```
export default {
    system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### 00302017 Unknown Module Name in the Command Line

**Error Message**

Unknown module XXX in the command line.

**Symptom**

The CLI contains an unknown module *XXX*.

**Possible Causes**

The module name in the command is dynamically deleted from the **hvigorconfig.ts** file.

**Solution**

Ensure that the module is not deleted from the **hvigorconfig.ts** file.

#### 00302018 Unknown Module Name in the Command Line

**Error Message**

Unknown module XXX in the command line.

**Symptom**

The CLI contains an unknown module *XXX*.

**Possible Causes**

The module name in the command does not exist in the project-level **build-profile.json5** file.

**Solution**

Ensure that the module is set in the **modules** field of the project-level **build-profile.json5** file.

#### 00302019 Incorrect Return Value Type of the Custom Plugin

**Error Message**

File XXX exports an invalid plugin XXX with invalid order return XXX. Must return a number value.

**Symptom**

The return value type of the custom plugin is incorrect.

**Possible Causes**

The plugin exported from the specified file has an incorrect return value type.

**Solution**

Ensure that the return value of the exported plugin is a number.

#### 00302020 Duplicate Custom Plugin Name

**Error Message**

File XXX exports an invalid plugin XXX whose name XXX duplicate with other plugins. Please rename this plugin.

**Symptom**

The custom plugin name is duplicated.

**Possible Causes**

The name of the custom plugin exported from the specified file conflicts with other plugin names.

**Solution**

Check for duplicate custom Hvigor plugin names and rename the conflicting plugin if necessary.

#### 00302021 No Default Export in the Custom Plugin

**Error Message**

File XXX has no default export.

**Symptom**

The custom plugin does not have a default export.

**Possible Causes**

The custom Hvigor plugin does not use **export default**.

**Solution**

Add **export default** to the Hvigor plugin defined in the specified file.

#### 00302022 Undefined Plugin Exported

**Error Message**

File XXX exports an undefined plugin.

**Symptom**

An undefined plugin is exported.

**Possible Causes**

An undefined Hvigor plugin is exported from the specified file.

**Solution**

Ensure that the correct Hvigor plugin is exported.

#### 00302023 Incorrect Custom Plugin Type

**Error Message**

File XXX exports an invalid plugin with type XXX.

**Symptom**

The custom plugin type is incorrect.

**Possible Causes**

The plugin exported from the specified file has an incorrect type.

**Solution**

Check the type of the exported plugin to ensure it is an object.

#### 00302024 Missing Custom Plugin Name

**Error Message**

File XXX exports an invalid plugin without a name.

**Symptom**

A plugin without a name is exported from the specified file.

**Possible Causes**

The plugin exported from the specified file does not have a name.

**Solution**

Ensure that the exported plugin has a name.

#### 00302025 Invalid Plugin Name Type

**Error Message**

File XXX exports an invalid plugin whose name is not a string.

**Symptom**

A plugin with a non-string name is exported from the specified file.

**Possible Causes**

The name of the plugin exported from the specified file is not a string.

**Solution**

Ensure that the name of the exported plugin is a string.

#### 00302026 Unknown Plugin Execution Order

**Error Message**

File XXX exports an invalid plugin YYY with unknown order ZZZ.

**Symptom**

A plugin with an unknown execution order is exported from the specified file.

**Possible Causes**

The execution order of the plugin exported from the specified file is unknown.

**Solution**

Ensure that the exported plugin has the correct execution order.

#### 00302027 Invalid Hook Type in the Custom Plugin

**Error Message**

File XXX exports an invalid plugin YYY whose hook ZZZ is not a function.

**Symptom**

A plugin with a non-function hook is exported from the specified file.

**Possible Causes**

The hook of the plugin exported from the specified file is not a function.

**Solution**

Ensure that the hook of the exported plugin is correctly defined as a function.

#### 00302029 Plug-in and Module Type Mismatch

**Error Message**

The plugin referenced in the hvigorfile does not match moduleType in the module.json5/config.json file.

**Symptom**

The plugin referenced in **hvigorfile** is inconsistent with the module type in the **module.json5/config.json** file.

**Possible Causes**

The task type (such as **hapTasks**) registered in **hvigorfile** is inconsistent with the module type (such as HAR module). For example, the HAP module references **harPlugin**.

**Solution**

Ensure that the task type matches the module type.

#### 00302030 API Type Mismatch

**Error Message**

Mismatch with apiType at 'XXX'.

**Symptom**

The **apiType** configuration at *XXX* does not match.

**Possible Causes**

**apiType** configured in the module-level **hvigorfile.ts** file is inconsistent with that in the module-level **build-profile.json5** file.

**Solution**

Set **apiType** to the same values in module-level **hvigorfile.ts** file and module-level **build-profile.json5** file.

#### 00302031 Lack of System Plugins in hvigorfile.ts of the FA Model Project

**Error Message**

Invalid exports, no system plugins were found in hvigorfile. At file: XXX.

**Symptom**

Export failed. No system plug-ins are found in **hvigorfile**.

**Possible Causes**

1. The system field is missing in hvigorfile.ts.
2. legacyAppTasks, legacyHapTasks, or legacyHarTasks used in hvigorfile.ts does not exist.
3. The hvigorfile.ts file does not use export default for its export.

**Solution**

1. Ensure that the system field exists in hvigorfile.ts.
2. Ensure that the project-level hvigorfile.ts uses legacyAppTasks, and the module-level hvigorfile.ts uses legacyHapTasks or legacyHarTasks.
3. Ensure that hvigorfile.ts uses export default for its export.

Example:

```
export default {
    system: legacyAppTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### 00302032 Lack of System Plugins in hvigorfile.ts of the Stage Model Project

**Error Message**

Invalid exports, no system plugins were found in hvigorfile.

**Symptom**

Export failed. No system plug-ins are found in **hvigorfile**.

**Possible Causes**

1. The system field is missing in hvigorfile.ts.
2. appTasks, hapTasks, hspTasks, or harTasks used in hvigorfile.ts does not exist.
3. The hvigorfile.ts file does not use export default for its export.

**Solution**

1. Ensure that the system field exists in hvigorfile.ts.
2. Verify that the project-level hvigorfile.ts uses appTasks, and the module-level hvigorfile.ts uses hapTasks, hspTasks, or harTasks.
3. Ensure that hvigorfile.ts uses export default for its export.

Example:

```
export default {
    system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### 00302033 setProperty Method in hvigorfile.ts Failed to Be Verified

**Error Message**

Method setProperty validate failed in hvigorfile.ts.

**Symptom**

The **setProperty** method in the **hvigorfile.ts** file fails to be validated.

**Possible Causes**

The parameters passed to the **setProperty** method fail schema validation.

**Solution**

Modify the fields in the **hvigorfile.ts** file based on the error message.

#### 00302034 Failed to Execute the Lifecycle

**Error Message**

Failed to execute hook 'XXX': YYY.

**Symptom**

The *XXX* lifecycle fails to be executed.

**Possible Causes**

An error is reported when the code in the *XXX* lifecycle is executed.

**Solution**

1. Check the code in the XXX lifecycle based on the error message YYY.
2. Set stacktrace in hvigor-config.json5 to true and rectify the fault based on the stack information.

#### 00302035 Failed to Execute a Custom Plugin Function

**Error Message**

Failed to execute function 'XXX' of the custom plugin whose pluginId is 'YYY': ZZZ.

**Symptom**

The *XXX* function of the custom plugin *YYY* fails to be executed.

**Possible Causes**

An error is reported when the code in the *XXX* function of the custom plugin *YYY* is executed.

**Solution**

1. Check the code in the XXX function of the custom plugin YYY based on the error message ZZZ. If the error message contains "The root node is not yet available for build" or "The hvigorConfig is not yet available for build," perform the following:
  1. If dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin, remove them.
  2. If the package.json file of a plugin listed in dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin in its dependencies, move them to devDependencies of that plugin.
    Locate the plugin installation path by printing the following information via the **hvigorconfig.ts** or **hvigorfile.ts** file:
    ```
    import { hvigor } from '@ohos/hvigor';
    console.log(hvigor.getParameter().getWorkspaceDir())
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/VPg4dcunTDafp4EKgasmaQ/en-us_image_0000002821823077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C135353F56720B63356277546B54BDA52A5B49F6F463F4030FB336AFA1F538AA)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/s77UT6D4QSOoSFbz1w84Uw/en-us_image_0000002821823075.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EC6D323D9F3A42FEFE8988C0C8B8A1FD3D42B63659DE1950DB67B6BEA138AF7)
  3. Locate the running hvigor by printing the following information via the hvigorconfig.ts or hvigorfile.ts file. If hvigor is located under node_modules, delete that node_modules directory.
    ```
    console.log(require.resolve('@ohos/hvigor'));
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/1_jbCZVpRJaNLGrXAbyy_g/en-us_image_0000002821743063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=57427C4B62CBC8978621244D0DB35384FC09D93DED41E31FCAE90E0F6409CDD3)
2. Set stacktrace in hvigor-config.json5 to true and rectify the fault based on the stack information.

#### 00302036 Failed to Execute the Lifecycle

**Error Message**

Failed to execute node hook 'XXX': YYY.

**Symptom**

The *XXX* lifecycle fails to be executed.

**Possible Causes**

An error is reported when the code in the *XXX* lifecycle is executed.

**Solution**

1. Check the code in the XXX lifecycle based on the error message YYY.
2. Set stacktrace in hvigor-config.json5 to true and rectify the fault based on the stack information.

#### 00302037 Failed to Execute hvigorfile.ts

**Error Message**

Failed to load or execute hvigorfile.ts: XXX At file: YYY.

**Symptom**

Failed to execute the **hvigorfile.ts** file.

**Possible Causes**

An error occurred during the execution of the **hvigorfile.ts** file and its dependent files.

**Solution**

1. Check the code in the hvigorfile.ts file according to the error message. If the error message contains "The root node is not yet available for build" or "The hvigorConfig is not yet available for build," perform the following:
  1. If dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin, remove them.
  2. If the package.json file of a plugin listed in dependencies in the hvigor-config.json5 file includes @ohos/hvigor or @ohos/hvigor-ohos-plugin in its dependencies, move them to devDependencies of that plugin.
    Locate the plugin installation path by printing the following information via the **hvigorconfig.ts** or **hvigorfile.ts** file:
    ```
    import { hvigor } from '@ohos/hvigor';
    console.log(hvigor.getParameter().getWorkspaceDir())
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/uFG9PoyzSaC0phgSP7m6ew/en-us_image_0000002793023120.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=162C8DD91A23BE1F11033F77F427A60E1D98D635FA4E74BDB8A3EDEAE2C49AB8)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/vE-C5NOGQBW7H2qkVILv2Q/en-us_image_0000002821823061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B2F467A4966E2B4CA24BF13A3930A334DB9A98481AFEBBA3E526BD6DA44D97)
  3. Locate the running hvigor by printing the following information via the hvigorconfig.ts or hvigorfile.ts file. If hvigor is located under node_modules, delete that node_modules directory.
    ```
    console.log(require.resolve('@ohos/hvigor'));
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/mUxcA95BSPaPmhJTaSBQ8w/en-us_image_0000002793023126.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C27DFCAC90B0ABE17DCB2C75DB3EA33D582F288CC1D43109E459FE5E0168879)
2. Set stacktrace in hvigor-config.json5 to true and rectify the fault based on the stack information.

#### 00302038 getAllDependencyInfo() Called Before Dependency Collection Completes

**Error Message**

'getAllDependencyInfo()' must be called after dependencies are collected.

**Symptom**

The dependency information is updated in [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316). Therefore, the **getAllDependencyInfo()** API must be called in lifecycle hooks at or after the **taskGraphResolved** phase.

**Possible Causes**

The **getAllDependencyInfo()** API is called before the **taskGraphResolved** phase.

**Solution**

Call this API in lifecycle hooks at or after the **nodesEvaluated** phase by referring to [getAllDependencyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context#section11559101173916).

#### 00302039 Failed to Execute the hvigorfile.ts Script

**Error Message**

Failed to load or execute hvigorfile.ts: XXX. At file: YYY.

**Symptom**

Failed to execute the **hvigorfile.ts** script.

**Possible Causes**

1. The plugin required for build tasks is not configured under dependencies in hvigor-config.json5.
2. The plugin dependencies are configured in the dependencies field of hvigor-config.json5, and sync reports successful installation, yet the error persists. This is usually caused by a PNPM tool issue: PNPM displays a success prompt while the actual installation fails.

**Solution**

1. Configure the plugin dependencies in the dependencies field of hvigor-config.json5 and run sync to install the dependencies.
2. If the error persists after the dependencies are successfully installed, perform the following steps:
  1. Locate the file *User directory*/.hvigor/wrapper/tools/package.json and set the PNPM version to "10.16.1" (excluding the caret symbol ^).
  2. Open Terminal, go to the *User directory*/.hvigor/wrapper/tools directory, and run the npm install command.
  3. Delete the *User directory*/.hvigor/project_caches directory.

#### 00302041 getOhpmDependencyInfoV2() Called Before Dependency Collection Completes

**Error Message**

'getOhpmDependencyInfoV2()' must be called after dependencies are collected.

**Symptom**

The dependency information is updated in [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316). Therefore, the **getOhpmDependencyInfoV2()** API must be called in lifecycle hooks at or after the **taskGraphResolved** phase.

**Possible Causes**

The **getOhpmDependencyInfoV2()** API is called before the **taskGraphResolved** phase.

**Solution**

Call this API in lifecycle hooks at or after the **nodesEvaluated** phase by referring to [getOhpmDependencyInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context#section1897251184819).

#### 00302042 getOhpmRemoteHspDependencyInfoV2() Called Before Dependency Collection Completes

**Error Message**

'getOhpmRemoteHspDependencyInfoV2()' must be called after dependencies are collected.

**Symptom**

The dependency information is updated in [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316). Therefore, the **getOhpmRemoteHspDependencyInfoV2()** API must be called in lifecycle hooks at or after the **taskGraphResolved** phase.

**Possible Causes**

The **getOhpmRemoteHspDependencyInfoV2()** API is called before the **taskGraphResolved** phase.

**Solution**

Call this API in lifecycle hooks at or after the **nodesEvaluated** phase by referring to [getOhpmRemoteHspDependencyInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context#section1697717782918).
