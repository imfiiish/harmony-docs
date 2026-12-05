---
title: "Build FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-faqs
fileName: ide-hvigor-faqs
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Troubleshooting Build Errors"
updated: "2026-12-03 06:50:51"
---
# Build FAQs

#### What Should I Do If the Memory Usage Is Too High During Compilation?

**Symptom**

During compilation and build, memory or CPU usage is too high, resulting in issues such as slow response in DevEco Studio.

**Solution**

- During hvigor build, memory usage during compilation can be reduced by decreasing cached data in memory and reducing the number of threads.
  You can add configurations to **hvigor-config.json5**.
  ```
  "properties": {
    // Setting to 0 means no memory cache configuration is enabled; the default value is 4; the smaller the value, the less data cached in the memory.
    "hvigor.pool.cache.capacity": 0,
    // The default value is the number of CPU cores minus 1, including ohos.arkCompile.maxSize; the smaller the value, the less memory used.
    "hvigor.pool.maxSize" : 5,
    // The default value is 5; the smaller the value, the less memory used.
    "ohos.arkCompile.maxSize": 3,
    // The default value true enables memory cache, which results in more memory used; the value false means the opposite.
    "hvigor.enableMemoryCache": false
  },
  ```
  After the values of **hvigor.pool.maxSize** and **ohos.arkCompile.maxSize** are set to smaller numbers and **hvigor.enableMemoryCache** is set to **false**, the compilation time may increase.

- If the preceding modifications do not yield significant results, you can compile in a non-parallel mode.
  - On the menu bar, choose File > Settings (DevEco Studio > Preferences/Settings on macOS) > Build, Execution, Deployment > Build Tools > Hvigor and deselect Execute tasks in parallel mode (may require larger heap size).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/MUpqiaHQQc6dC6Bl-gPJMQ/en-us_image_0000002821823605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=985BD4F39C9C66520BF736F522D10E3BD6653E56248ADC07ED266A4DA83EFDEB)
  - In the pipeline scenario, append --no-parallel to the command. The following is an example:
    ```
    hvigorw assembleHap --no-parallel
    ```
  Using the non-parallel mode for compilation will reduce memory usage, but it may also lead to an increase in compilation time.

#### What Should I Do If the Error Message "Cannot read properties of undefined(reading 'XXX')" Is Displayed During Build?

Rectify the fault based on the value of *XXX*. If the fault persists, refer to the final solution.

- Scenario 1:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'setEnabled')" occurs.
  **Cause Analysis**
  The **hvigorfile.ts** file contains the following code:
  ```
  import { hvigor, getHvigorNode } from "@ohos/hvigor"
  import { hapTasks} from '@ohos/hvigor-ohos-plugin';
  // Problematic code
  getHvigorNode(__filename).getTaskByName('XXX').setEnabled(false);
  export default {
      system: hapTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins: []         /* Custom plugin to extend the functionality of Hvigor. */
  }
  ```
  **Solution**
  1. Ensure that the specified task is a task in the current HvigorNode.
    For example, if the error occurs in **hvigorfile.ts** of the entry module, valid task names include the following: **default@SignHap**, **default@CollectDebugSymbol**, and **assembleHap**, as shown in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/qFpgaAvFQR-fmGjnyXiO-g/en-us_image_0000002793023654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D069852F4DB09C38DA56D367C290D3B9851ABFB8A551435B3C1044213E5495F)
  2. Use getTaskByName only in the Hvigor configuration phase or later lifecycle phases, including beforeNodeEvaluate, afterNodeEvaluate, nodesEvaluated, taskGraphResolved, and buildFinished.
- Scenario 2:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'isSO')" occurs.
  **Solution**
  Upgrade DevEco Studio to 5.1.0.840 or later.
- Scenario 3:
  **Symptom**
  During the compilation and build process, an error "Cannot read properties of undefined(reading 'getPluginId')" occurs.
  **Solution**
  Set **system** in the **export default** object in **hvigorfile.ts** to **appTasks**, **hapTasks**, **hspTasks**, or **harTasks**.
  ```
  import { appTasks } from '@ohos/hvigor-ohos-plugin';
  
  export default {
      system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
  }
  ```
- Scenario 4:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'getNeedExecTargetServiceList')" occurs.
  **Solution**
  Set the **type** field in **module.json5** of the module to match the **system** field of the **export default** object in **hvigorfile.ts**. For the corresponding mappings between **type** and **system**, refer to the table below.
  | type in module.json5 | system of the export default object in hvigorfile.ts |
  | --- | --- |
  | entry | hapTasks |
  | feature | hapTasks |
  | shared | hspTasks |
  | har | harTasks |
- Scenario 5:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'app')" occurs.
  **Solution**
  Ensure that the **AppScope/app.json5** file exists in the project directory.
- Scenario 6:
  **Symptom**
  When a unit test is performed in the Linux environment, the error "Cannot read properties of undefined(reading 'toString')" occurs.
  **Solution**
  Currently, unit tests are not supported in the Linux environment.
- Scenario 7:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'kind')" occurs.
  **Solution**
  Refer to the following code examples:
  ```
  // Negative example: empty array
  class w {
    public a: [][] = []
    test() {
      console.log("1", this.a[0])
    }
  }
  // Positive example
  class w {
    public a: string[][] = []
    test() {
      console.log("1", this.a[0])
    }
  }
  ```
- Scenario 8:
  **Symptom**
  During the compilation and build process, the error "Cannot read properties of undefined(reading 'clear')" occurs.
  **Cause Analysis**
  Configure the following content in the **hvigor/hvigor-config.json5** file in the project root directory to open the stack.
  ```
  "debugging": {
    "stacktrace": true                /* Disable stacktrace compilation. Value: [ true | false ]. Default: false */
  },
  ```
  Check whether the stack content is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/E8x7KPfBTF-ZDyCD7Au_6w/en-us_image_0000002821743559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A03A54C0CB307334B1AADC2D4E4E6401B156509F67A34DBEF9B1026C49804DE8)
  **Solution**
  If your DevEco Studio is using third-party plugins, such as security hardening plugins, disable them and check whether the issue persists. If the issue persists, refer to the final solution.
- Final solution
  If none of the preceding solutions work, open the stack and check the code based on the stack information.
  To open the stack, add the following content to the **hvigor/hvigor-config.json5** file in the project root directory:
  ```
  "debugging": {
    "stacktrace": true                /* Disable stacktrace compilation. Value: [ true | false ]. Default: false */
  },
  ```
  Check the **hvigorconfig.ts** and **hvigorfile.ts** files first, and then check other files.
  If no problem is found in the preceding files, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### What Should I Do If the Error Message "Duplicated files found in module xxx. This may cause unexpected errors at runtime" Is Displayed During Build?

**Symptom**

During the compilation and build process, an error occurs: "Duplicated files found in module xxx. This may cause unexpected errors at runtime".

The error occurs when there are different versions of an .so file with the same name. For example, if you copy the .so file from the **har** module's product to the **libs** directory of the **entry** module, then there is a **libhar.so** file in both the **har** module and the **entry** module. In this case, if you configure the **entry** module to depend on the **har** module, the build of the entry module will result in an error.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Id22Cr2HQbyxxCPtNArtOg/en-us_image_0000002793023650.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC2A49BDFD62FC96E9634CF3D308649941A0FFBB8CFF004D6E62FDC25137099)

**Solution**

Use configurations such as **select**, **pickFirsts**, and **pickLasts** to choose the .so files to be used. **select** provides precise selection capabilities for native products, with a higher priority than **excludes**, **pickFirsts**, and other configuration items. **pickFirsts** and **pickLasts** pack the .so file with the highest priority. The priority order refers to the order of dependency collection, and the later it is collected, the higher the priority.

For details, see [Configuring for C++ Builds](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp).

Based on the preceding example, you can add a **select** configuration in the **entry** module's **build-profile.json5** file to choose the .so file from the **har** module, set **package** to the **"har"**, and **include** to **"libhar.so"**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/lLP-2_jWQcesDsrX_r3-AA/en-us_image_0000002821823555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=93D8D3E9323D68E5BF824DCC118F2B0583FD68F875AB7C055D68934AC97EB2E6)

#### What Should I Do If the Error Message "JS heap out of memory" Is Displayed During Compilation in Linux?

**Symptom**

On Linux with 64 GB of system memory, if **--max-old-space-size=40960** is set in the hvigorw script, the build may fail with the error "JS heap out of memory" even when the actual memory usage is far below this limit (for example, around 20 GB).

```
FATAL ERROR: NewSpace::Rebalance Allocation failed - JavaScript heap out of memory
Writing Node.js report to file: report.20200512.172528.47517.24.011.json
Node.js report completed
1: 0xa295e0 node::Abort() [node]
2: 0x9782df node::FatalError(char const*, char const*) [node]
3: 0xb99c2e v8::Utils::ReportOOMFailure(v8::internal::Isolate*, char const*, bool) [node]
4: 0xb99fa7 v8::internal::V8::FatalProcessOutOfMemory(v8::internal::Isolate*, char const*, bool) [node]
5: 0xd3a3b5 [node]
6: 0xd74f27 [node]
7: 0xd84707 v8::internal::MarkCompactCollector::CollectGarbage() [node]
8: 0xd481b9 v8::internal::Heap::MarkCompact() [node]
9: 0xd48f0b v8::internal::Heap::PerformGarbageCollection(v8::internal::GarbageCollector, v8::GCCallbackFlags) [node]
10: 0xd499a5 v8::internal::Heap::CollectGarbage(v8::internal::AllocationSpace, v8::internal::GarbageCollectionReason, v8::GCCallbackFlags) [node]
11: 0xd4aebf v8::internal::Heap::HandleGCRequest() [node]
12: 0xcf5f97 v8::internal::StackGuard::HandleInterrupts() [node]
13: 0x104b803 v8::internal::Runtime_StackGuard(int, unsigned long*, v8::internal::Isolate*) [node]
14: 0x13a5a99 [node]
Aborted (core dumped)
```

**Cause**

As a parameter related to the kernel's virtual memory subsystem, **vm.max_map_count** controls the maximum number of memory mapping areas that a process can have. It is commonly used to limit the number of files a process can open, especially in cases where a large number of memory-mapped files are used.

On Linux, the default value of **vm.max_map_count** is usually a relatively small number, such as **65530**. However, for some apps that require a large number of memory mappings or for specific use cases, you may need to increase the value of this parameter to allow for more memory mapping areas.

**Solution**

Change the value of **vm.max_map_count**.

- Temporary modification:
  ```
  sysctl -w vm.max_map_count=new_value
  ```
- Permanent modification: Edit the /etc/sysctl.conf file and add or modify the following line:
  ```
  Vm.max_map_count=new_value
  ```
  Save the file and run the following command to apply the changes:
  ```
  sysctl -p
  ```

#### What Should I Do If the Error Message "Cannot find module XXX or its corresponding type declarations" Is Displayed During Compilation?

- Scenario 1:
  **Symptom**
  When a native file (.so) is referenced during the build of a stage model project, the error message "Cannot find module XXX or its corresponding type declarations." is displayed.
  **Solution**
  During the build of the current stage model project, syntax validation is performed on symbols exported by native .so files. If a native .so file without the corresponding .d.ts declaration file is referenced, the syntax verification tool reports an error indicating that the corresponding declaration file cannot be found.
  If a similar problem occurs, perform the following to troubleshoot:
  1. Create the types/libxxx directory in the corresponding cpp directory, add the index.d.ts file to the directory to declare the native type symbol, and add the oh-package.json5 configuration file for the verification tool module querying.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/8qjBNkGIRHiV-I3Bj6NbfA/en-us_image_0000002821823595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A922E15F77D1280A982C488D6A036E83983F2EFFC83BF5A83FDE9AFFBFAE89FE)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/GesxqI0gQUWmtpksElo7EA/en-us_image_0000002821743557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AD6D1B7A795190474A07F9962F1218AD11F475D8F1A34600875A287DF526682)
  2. Add the local dependency of the native module to oh-package.json5 in the module referenced by the native module, and click Sync Now to synchronize the project as prompted. The following figure uses the entry module as an example to describe how to reference a native module.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/TE4V5R8mQkqrMGnVr5r1FQ/en-us_image_0000002792863688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA1AB092D654F5737DADC127BAC4A056B00490ED15529F29631748E5728D8B15)

- Scenario 2:
  **Symptom**
  When a third-party package is referenced, the build fails and the error message "Cannot find module '*xxx*' or its corresponding type declarations" is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/5kgNvN4fTv6tAD-jDCJqxw/en-us_image_0000002792863664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=50BCE37A040F1C2C8462F6E7B17AA6D3BBE444E7F4A4EC4702513D3E50495709)
  **Solution**
  Open the **oh-package.json5** file of the corresponding module or project to check whether the third-party package has been installed. If the third-party package has not been installed, run **ohpm install** to install it. If the third-party package has been installed, check whether the **main** field is correctly configured. If the entry file is not configured or incorrectly configured, configure it correctly.
- Scenario 3:
  **Symptom**
  The referenced package path is obfuscated. In the code, the path is directly concatenated to the end of the referenced package. As a result, the module cannot be referenced and an error is reported.
  Sample code:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/4WEiyi_kRr-ece8_b4GRVA/en-us_image_0000002792863654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=486A75C8CD649FE553C001EBE198C34A45A9E191A2E56D2B61409689319FF245)
  In this case, the module cannot be found. As a result, an error is reported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Ftkjjfv5Swiom8B5uMJSHQ/en-us_image_0000002793023640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A09C98D5A9424C87F28C9308203C5059AB84DD649673324EE1AA9F9409839246)
  **Solution**
  Change the reference mode to the recommended one.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/jFQGdTVAQGmwPsOEgRjQ3w/en-us_image_0000002792863680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=16DB833975144A3931F4FF269A07BCCA82978BEAE33FE8CB3324CF90768BF13B)
- Scenario 4:
  **Symptom**
  The referenced module **oh_package.json5** is incorrectly configured. The **ohpm install** command is executed and the dependency is successfully installed. However, an error message is displayed, indicating that the module cannot be found.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/fTAlGNZQQo21arGkVIsSVg/en-us_image_0000002821823611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=24F1FE7D9BB72828A9B6DBD724D5AF0471F73895A5A5715799CECD09BF0E14CE)
  The **types** field is incorrectly configured in the **oh_package.json5** file of the referenced module.
  This field takes precedence over the **main** field. If the value of the types field does not exist, an error is reported indicating that the module cannot be found.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/LG8hrKsoTw2vvhB2RgHRWQ/en-us_image_0000002792863656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A7A07814636C87B08B4E4F11F2B1F552724ABBDCC45D03FD5073D4DE86AC2FA)
  **Solution**
  If the package does not contain the **d.ets** declaration, this field can be deleted. If the configured value does not exist or is incorrect, an error is reported.
- Scenario 5:
  **Symptom**
  The name of the module referenced in **dependencies** of **oh_package.json5** is different from that imported in the code.
  For example, the module is introduced in the oh_package.json5 file as follows:
  ```
  "dependencies": {   "har": "file:../har" }
  ```
  However, the value imported in the code is HAR or other values, instead of the value of har configured in the dependencies field. Ensure that the value is the same.
  **Solution**
  Change the name of the module referenced in **dependencies** of **oh_package.json5** to the same as that imported in actual use.
- Scenario 6:
  **Symptom**
  The value of the main field in the oh_package.json5 file of the referenced module is inconsistent with the actual file name in terms of case.
  **Solution**
  Change the case of the **main** field to be the same as that of the actual file name.
- Scenario 7:
  **Symptom**
  The build of the stage template project fails, and the message "Cannot find module '@bundle:rollup_plugin_ignore_empty_module_placeholder' or its corresponding type declarations" is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/cDWYfbOERqaAYrg98glZaw/en-us_image_0000002821823609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7CE16EF72C10A23560794D9C84A3E39BD4B29E2E26E5B4559050E9549C8AC01)
  **Solution**
  This issue occurs when the project references a **.d.ts** declaration file that does not have the corresponding implementation file.
  1. Search for rollup_plugin_ignore_empty_module_placeholder in the build directory to locate the intermediate file where the error is reported, and find the corresponding project file based on the intermediate file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/wZisLO8wSryS5TYQ_WeGPQ/en-us_image_0000002793023636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F73DB0A48033071D802C2EE8704237B8A5D2A407BD61ECF758C384C7937EB5F9)
    Enter **rollup_plugin_ignore_empty_module_placeholder** in the text box to locate the intermediate file where the error is reported.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/LgGIicsJTkewmTEWPCqi-w/en-us_image_0000002821823587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F25545D76EEEBA2A8E6A9665BA0EB262219473EF0D4CBA17EBC75E480E0CB9BC)
  1. Explicitly declare a symbolic type reference by adding type to the reference type file:
    ```
    export type {T} from './type';
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/gw5bMTewSnCb8X79Cg9o7g/en-us_image_0000002793023662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4807C51FEECCB617989B303960DCBDC04BD20F52FF56C240FDCF1FA9DB058F60)
  1. In addition, check whether value type symbols are referenced from d.ts/d.ets. Do not declare value variables in the declaration file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/gXwWl9KuRjWJCh7-BaebvA/en-us_image_0000002821823597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F26FA7CCF2647337F201A974CCF65F30B960250A90EE0F9AD99E58D9B2172B5E)

#### What Should I Do If the Error Message "Failed to get a resolved OhmUrl by filepath xx" Is Displayed During Compilation?

- Scenario 1:
  **Symptom**
  When the dependency of a third-party package is configured in **devDependencies**, if the source code references the API in the dependency, the compilation fails. In the following example, the third-party package **@hms-security/ucs-appauth** depends on **@network/gr** in **devDependencies**. When the source code uses the API of **@network/grs**, the compilation fails and the error message "ArkTS:ERROR Failed to get a resolved OhmUrl by filepath *xxx*" is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/OetE5DxbQSmt6GbjZZh9WQ/en-us_image_0000002793023668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=78010273CAD101E6186126D02B24639E7B914516A222064F5BB18D5C1ED15A70)
  Cause Analysis
  1. Find the source code file in yellow. The warning messages for dependencies are displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/dm14ulZQTxqs80fUhtHbRw/en-us_image_0000002821823601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=35823C68BA43C8615DC8DA6410E64BCC63AA854CB96E1CE718B75F9B18ECB043)
  2. Go to the oh-package.json5 file in the package and check whether the dependencies are configured in devDependencies.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/NRAJfRU4TXeaW8FJi6Mejw/en-us_image_0000002821823591.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF21E9669879F26CFDAF1C2BAAD0D1E705B8DA2B62BC889DEC319223BA4DDFA6)
  Solution
  - Provide an improvement suggestion to the package development team: Runtime dependencies cannot be configured in devDependencies.
  - Import the third-party packages in devDependencies to the dependency upper layer.

- Scenario 2:
  **Symptom**
  Compilation fails with the error message "ArkTS:ERROR Failed to get a resolved OhmUrl by filepath xxx."
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/s3t7n5sMTvK2H0TEK8ozWA/en-us_image_0000002821743573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C842A52AC359A70D83A49CD8F989CA946F1471D048A829A4FFB8C06D4307D5E)
  **Cause Analysis**
  Check whether the **srcPath** path specified by field **modules** in the **build-profile.json5** file of the project directory is different from the actual path and whether the path uses incorrect letter cases.
  **Solution**
  Change the value of **srcPath** in field **modules** in the **build-profile.json5** file of the project directory to the actual path.
- Scenario 3:
  **Symptom**
  Project A references a module of project B using relative paths. This reference causes an error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/68PE9xQER8iMMj5K5Znd-g/en-us_image_0000002821743569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=35C0F6AE110463485E6DDCEE47A7558631789071D9E5E6AB3DE6BA0A5D896B53)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/qA3SrysNSD6A_fvB_UCbaw/en-us_image_0000002821823583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CA22FA00520F680585C64E07339D6EA6D796B948FC4D115871864EC054E2985)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/5CjBiyMcRaeuoPdzhP2nlw/en-us_image_0000002793023634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=7817C25ED064FD5EC4336C34D4FC867A52004249A5912BDA1DA2D530E9B84EE7)**Solution**
  - Transfer the HAR of project B to project A as a module reference for project A.
  - Pack the HAR file of project B in advance and reference it in project A as a .har file.
  - Upload the module to the repository and reference it using the version number.
- Scenario 4
  **Symptom**
  Compilation fails with the error message "Error Message: Failed to get a resolved OhmUrl for 'hvigor_ignore_xxxxx' imported by xxx."
  **Solution**
  If the module where hvigor_ignore_xxxxx is located is a HAR module, check whether "packageType": "InterfaceHar" exists in the oh_package.json5 file. If yes, delete it.
- Scenario 5
  **Symptom**
  Compilation fails with the error message "Failed to get a resolved OhmUrl for 'xxx' imported by 'yyy'."
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/eZA9zWZNTpeeVL2Q-8GB6g/en-us_image_0000002793023658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3A0E4C92FC877678B7752BBD4E2C25C66AE3BE32EDD253DB4810831D4B4C461)
  **Cause Analysis**
  1. Check whether the module where yyy is located is a bytecode HAR. If the value of useNormalizedOHMUrl in the project-level build-profile.json5 file is true (the default value is false), the bytecode HAR is built by default.
  2. If the module where yyy is located is a bytecode HAR, check whether the dependency xxx is configured under dependencies in the project-level oh_package.json5 file but not in the module-level oh_package.json5 file of the yyy module.
  **Solution**
  - Add the dependency xxx to dependencies in the oh_package.json5 file of the yyy module.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/GOiePjt3RHSCoTND5CGLvg/en-us_image_0000002821743599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A7A987DB98F394E57BD568C825B42A4712FE82BA2F08C1973533246295434E3)
  - Change the yyy module to a non-bytecode HAR, add the byteCodeHar field to the module-level build-profile.json5 file, and set the field to false.
    ```
    "buildOption": { 
      "arkOptions": { 
        "byteCodeHar": false
      }
    }
    ```
- Scenario 6
  Ensure that the current DevEco Studio version matches the SDK version. Choose **Help > About DevEco Studio** and **Help > About HarmonyOS SDK** to check the DevEco Studio and SDK versions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/B6Ts23AESQCsdkJskOXbJw/en-us_image_0000002821823615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F93B203DD994D98C77BC9D6832DA0C46E81C5A2E3A216783AD71EAEE0029D420)

#### What Should I Do If the Error Message "Property xxx does not exist on type 'typeof BuildProfile'." Is Displayed During Compilation?

**Symptom 1**

The user-defined parameter **BuildProfile** is used. No exception occurs in the compilation phase, but the compilation fails, with the message "Property *xxx* does not exist on type 'typeof BuildProfile'."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/C7qJ-BGZQpSSVA6d2Orl1g/en-us_image_0000002821743589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1DF57ED185F1A912E366B5D0FC69BD4767ED3B67A9341C0E250074DE1DC4E0D)

**Solution**

Check whether the key values of user-defined parameters configured in **targets** > **buildProfileFields** in **build-profile.json5** of the current module are the same. If they are different, change them to the same.

The following is an example of **incorrect** configuration that causes the compilation error:

```
"targets": [
  {
    "name": "default",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName": "default"
          }
        }
      }
    }
  },
  {
    "name": "default1",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName1": "default1"
          }
        }
      }
    }
  },
]
```

Change all the key values of **buildProfileFields** in **targets** to the same. The following is an example:

```
"targets": [
  {
    "name": "default",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName": "default"
          }
        }
      }
    }
  },
  {
    "name": "default1",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName": "default1"
          }
        }
      }
    }
  },
]
```

**Symptom 2**

The custom parameter **BuildProfile** used is marked red by the compiler, and the build fails with "Property xxx does not exist on type 'typeof BuildProfile'." reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/bmwx6SyvRb-djmHjouD1dw/en-us_image_0000002821743563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=891ECA394396AC7EBFA318B00FFDDF8036A6814CB632568A8C29777DCCF8F29D)

**Solution**

Ensure that the user-defined parameter is added to **buildProfileFields** in **build-profile.json5** of the current module.

#### CPP Compilation Error "A 'undefined symbol' error has occurred"

**Symptom**

During the compilation of a HarmonyOS C++ project, the error message "A 'undefined symbol' error has occurred" is displayed.

**Solution**

The "undefined symbol" error usually indicates that the linker cannot find the definition of a specific symbol. This issue often occurs when source files are not compiled or linked correctly, or when the necessary library files are missing. To locate and rectify this issue, perform the following steps:

1. Ensure that all source files are included in the CMake build.
  First, check your CMakeLists.txt file to ensure that all related source files are included in the project.
  Example CMakeLists.txt
  ```
  cmake_minimum_required(VERSION 3.10) 
  project(MyProject)  
  set(CMAKE_CXX_STANDARD 17)  
  include_directories(${CMAKE_CURRENT_SOURCE_DIR}                    
                      ${CMAKE_CURRENT_SOURCE_DIR}/include)  
  # Add all source files.
  add_library(myProgram SHARED main.cpp myLibrary.cpp)
  ```
2. Confirm the symbol definitions in the source files.
  Make sure symbols are correctly defined in all relevant source files. For example, check whether myLibrary.cpp contains the definition of myFunction:
  **myLibrary.cpp**
  ```
  #include "myLibrary.h" 
  void myFunction() {     
  // Function implementation
  }
  ```
  **myLibrary.h**
  ```
  #ifndef MY_LIBRARY_H
  #define MY_LIBRARY_H 
  void myFunction();  
  #endif
  ```
3. Check the compilation and linking order.
  Make sure all source files and library files are compiled and linked in the correct order. CMake and Ninja usually handle this issue, but it may occur during manual compilation.
4. Clean and regenerate build files.
  Sometimes, build files may become corrupted or symbol definitions may be lost. Try cleaning the build directory and regenerating the build files:
  ```
  hvigorw clean 1
  ```
  Alternatively, manually delete the .cxx directory from the module.
5. Check library paths and linker flags.
  If a third-party library is used, ensure that the library path and linker flags are correctly configured in the CMakeLists.txt file. Sample code:
  ```
  cmake_minimum_required(VERSION 3.10) 
  project(MyProject)  
  set(CMAKE_CXX_STANDARD 17)  
  # Ensure that the header file of the involved third-party library is added.
  include_directories(${PATH_TO_EXTERNAL_LIBRARY}
                      ${PATH_TO_EXTERNAL_LIBRARY}/include)  
  # Add a source file.
  add_library(myProgram SHARED main.cpp myLibrary.cpp)  
  # Link the third-party library.
  target_link_libraries(myProgram PUBLIC /path/to/external/library)
  ```
6. Enable verbose compilation and linking output.
  To understand the detailed compilation and linking process, you can enable more verbose output. Add the following content to the CMakeLists.txt file:
  ```
  set(CMAKE_VERBOSE_MAKEFILE ON)
  ```
7. Check the Ninja output logs.
  By default, Ninja generates a .ninja_log file that contains detailed information about the build process. You can check this log file to identify issues that occur during the build process.
  ```
  cat {module}/.cxx/default/default/arm64-v8a/.ninja_log
  ```
  Check the log file for the source file or header file containing the symbols.
8. Use the nm tool to check symbols.
  Use the nm tool to check the symbols in the target file and library file to ensure that the symbol definitions exist.
  You can do so with the nm tool in the SDK: **sdk/default/openharmony/native/llvm/bin/llvm-nm**.
  Check the target file.
  ```
  nm myLibrary.o | grep myFunction
  ```
  Check the third-party library file.
  ```
  nm /path/to/external/library | grep myFunction
  ```

**Conclusion**

By following the preceding steps, you can locate and resolve the error: undefined symbol issue. When using CMake, Ninja, and LLVM to compile a C++ project, ensure that all source files and library files are correctly included in the project and that the compilation and linking options are correctly configured. If the issue persists, consult the compilation and linking output logs for clues to help you identify the specific cause.

#### How do I resolve the "A 'unknown type name' error has occurred" error during C++ compilation?

**Symptom**

During the compilation of a HarmonyOS C++ project, the error message "A 'unknown type name' error has occurred" is displayed.

**Solution**

When compiling a HarmonyOS C++ project, the "unknown type name" error usually indicates that the compiler cannot identify a certain type. This may be due to the type not being defined, the relevant header file not being included, or the path to the included header file being incorrect. To locate and rectify this issue, perform the following steps:

1. Check for included header files.
  Make sure all necessary header files are correctly included in the source file. For example, if you are using a custom type or a type provided by a library, be sure to include the relevant header file in the file where the type is used.
  **Example**
  ```
  // main.cpp
  #include "myLibrary.h" 
  int main() {
       MyType obj;
       // Use a custom type.
       return 0;
  }
  
  // myLibrary.h
  #ifndef MY_LIBRARY_H
  #define MY_LIBRARY_H
  class MyType {
  public:
       MyType() {}
       void doSomething();
  };
  #endif
  ```
2. Verify header file paths.
  Ensure that the search path of the header file is correctly set in the CMakeLists.txt file. You can add the header file directory using include_directories.
  **Example CMakeLists.txt:**
  ```
  cmake_minimum_required(VERSION 3.10) 
  project(MyProject)  
  set(CMAKE_CXX_STANDARD 17)  
  # Add a header file directory.
  include_directories(${CMAKE_SOURCE_DIR}/include)  
  # Add a source file.
  add_library(myProgram SHARED src/main.cpp src/myLibrary.cpp)
  ```
3. Clean and regenerate build files.
  Sometimes, build files may become corrupted or symbol definitions may be lost. Try cleaning the build directory and regenerating the build files:
  ```
  hvigorw clean
  ```
  Alternatively, manually delete the .cxx directory from the module.
4. Enable verbose compilation output.
  To understand the detailed compilation process, you can enable more verbose output. Add the following content to the CMakeLists.txt file:
  ```
  set(CMAKE_VERBOSE_MAKEFILE ON)
  ```
5. Check the compilation output logs.
  By default, Ninja generates a .ninja_log file, which contains details about the build process. You can check this log file to identify issues that occur during the build process.
  ```
  cat .cxx/default/default/arm64-v8a/.ninja_log
  ```
6. Use the message function of CMake for debugging.
  You can add the message function to the CMakeLists.txt file to print some debugging information to ensure that the paths and variables are correctly set.
  **Example**
  ```
  message(STATUS "Source directory: ${CMAKE_SOURCE_DIR}") 
  message(STATUS "Include directories: ${CMAKE_INCLUDE_PATH}")
  ```
7. If the error-causing API is a system API, check the initial version in the corresponding API reference to confirm whether the API is available in the current version.

**Conclusion**

By following the steps above, you can locate and resolve the "unknown type name" issue. When using CMake, Ninja, and LLVM to compile C++ projects, it is crucial to ensure that all header files are correctly included and that the correct header file paths are set. If the issue persists, consult the compilation output logs for clues to help you identify the specific cause.

#### What Should I Do If the Error Message "Init keystore failed: parseAlgParameters failed: ObjectIdentifier()" Is Displayed During Compilation?

**Symptom**

During compilation and build, an error occurs: "Init keystore failed: parseAlgParameters failed: ObjectIdentifier()".

```
hap-sign-tool: error: ACCESS_ERROR, code: 109. Details:   Init keystore failed: parseAlgParameters failed: ObjectIdentifier() -- data isn't an object ID (tag = 48)   Detail: Please check the message from tools
```

**Analysis**

When a key pair (.p12) is generated using a later version of JDK and the signature command is executed using an earlier version of JDK, the .p12 file fails to be parsed due to incompatibility. As a result, the signature fails.

**Scenario**

1. When you use DevEco Studio to generate a key pair, DevEco Studio calls the pre-installed JDK by default. However, if you use a local JDK of an earlier version to sign the key pair, an error will be reported.
2. If you use a local JDK of a later version to generate a key pair and then use DevEco Studio to sign the key pair, an error will be reported because the pre-installed JDK version in DevEco Studio is earlier than the JDK version you are using.

**Solution**

Check the version of the JDK you are using and the version of the JDK used to generate the key pair. Use the JDK with the matching version to execute the signature command.

#### What Should I Do If the Error Message "generate SignerBlock failed" Is Displayed During Compilation?

**Symptom**

During compilation and build, an error occurs: message: generate SignerBlock failed.

```
hap-sign-tool: error: {errorcode:0,message:generate SignerBlock failed}
```

**Analysis**

The public and private key pair used for signing does not match. In this case, if you sign with the private key, verification with the public key will fail. Ensure that the private key (keyalias) and public key (appCertPath) are used in pairs.

**Scenario**

1. When signature materials are generated locally, the correct CSR (certificate signing request) corresponding to the keyalias is not exported. As a result, the public key does not match the private key corresponding to the keyalias when the certificate is generated.
2. The keyalias or appCertPath file is incorrect.

**Solution**

Select the correct, paired **keyalias** and **appCertPath** files.

#### What Should I Do If the Error Message "java.io.IOException: DerValue.getOID, not an OID 49" Is Displayed During Compilation?

**Symptom**

During the compilation and build process, the error message "java.io.IOException: DerValue.getOID, not an OID 49" is displayed.

```
hap-sign-tool: error: ACCESS_ERROR, code: 109. Details: java.io.IOException: DerValue.getOID, not an OID 49 Detail: Please check the message from tools
```

**Possible Cause**

The certificate file fails to parse, and the certificate's OID could not be found.

**Scenario**

1. The certificate has been tampered with.
2. The appCertPath parameter has a non-certificate file passed in.

**Solution**

Make sure the certificate is correct.

#### What Should I Do If the Error Message "input module releaseType is different" Is Displayed During Build?

**Symptom**

When an App Pack is packaged, the message "input module releaseType is different" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/jluuSvoFRcOe_ebfIPgJug/en-us_image_0000002821743593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D2CE0AAA8617F0C9428D94E261E560F9E8BF0BA9A0FB7DB18120E7FAC565E94)

**Solution**

According to the module names indicated in the error message, check whether the **apiReleaseType** fields are consistent between the modules.

The **apiReleaseType** field is automatically generated by the compilation and build tool and is saved in the **module.json** file of the HAP/HSP. As shown in the figure below, first confirm whether this field is consistent between the modules. If there is an inconsistency, you need to repackage each module of the app with the same version of the SDK, and then package the App Pack.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/xYoThhhYTsi9KMNzhDZKWw/en-us_image_0000002792863666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C9641AE4B181DD2302FA545D9FB342CBD293AD5D6F920601F8A3782D143D1C3)

#### What Should I Do If the Error Message "debug is different" Is Displayed During Build?

**Symptom**

When an App Pack is packaged, the message "debug is different" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/-Srlb4hETSiSCxISmWTpFg/en-us_image_0000002792863684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=E01820A6365701C453F267A8CD1F2B06067FE28DF0FB88606DFC145DB8BEF2F3)

**Solution**

Based on the module names indicated in the error message, check whether the **debug** fields are consistent between modules, especially between local modules and externally referenced modules.

1. The debug field is automatically generated by the compilation and building tool and saved in the module.json file of the HAP/HSP package. As shown in the following figure, check whether the value of this field is consistent between modules.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/k9bpYPxnRSuOtAA7lYc4ww/en-us_image_0000002792863692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6EB9DC773355E9DA5109659C800366F8471253430C9BD5B50BC56A7E55291FC)
2. The compilation tool generates the debug flag based on the selected Build Mode option. You can set this option as required.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/f__XOcbkQtWGhlkf5GrH3Q/en-us_image_0000002792863646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBA2FFB01A22CA8AF54BBB6E3D737D124A1644B33DE82FCC0C3F330A060A3088)

#### Compilation Error "Unknown resource name"

- Scenario 1

**Symptom**

Module A in a project references module B. When module A is compiled, an error message "Unknown resource name 'xxxx'" is displayed, indicating that the resources of module B cannot be found.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/1mIMvMpFRyWVxTOF7FSU-g/en-us_image_0000002793023664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=70DB5A4643DBCE5CB3DFF7D6FB92DBCFA81BD38FA5C944DAEE7F3546718E50AA)

**Solution**

Ensure that the following conditions are met:

1. Resources must be stored in the resource/base directory.
2. Module B has been installed.
3. Module A references the resources of module B by the defined module name instead of the relative path.

- Scenario 2

**Symptom**

The method of referencing a module is incorrect. If the code of another module is referenced, an error message is displayed, indicating that the resource cannot be found.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/uD5uRq4JT1SfzjThUXFjfw/en-us_image_0000002821743615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD3A11C788533AD3C28434F5C61321B73EC8C4936DAFE2928FFF9F13CA8FE5A5)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/FtzcxhRdQwCau_DPe2jDzA/en-us_image_0000002793023646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA596846C628B965C0B356A88D9C3F8B7EDA28809F6BC6866B3517BD9ADC3379)

**Solution**

Import the module in the **oh_package.json5** file. Reference the module using the defined module name.

An example is provided as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/u7FNVnJkSyGxCTzdEhSrcw/en-us_image_0000002793023614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=8649DD3553D5C167371A6FC2586F3955A7658955F67D3E520277500927D3B09E)

- Scenario 3

**Symptom**

HSP A has applied for a permission, and the permission references a resource. When all components that depend on A are built, an error is reported indicating that the resource referenced by A cannot be found.

**Solution**

Manually configure the corresponding resource in the referencing party.

#### What Should I Do If the Error Message "Error: cJSON_Parse failed, please check the JSON file." Is Displayed During Compilation?

**Symptom**

The error message "Error: cJSON_Parse failed, please check the JSON file" is displayed during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/AofJ0TJVS8m-j-LrtBZa_w/en-us_image_0000002793023642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=421857E8B0D7CB7BEF901C554C66C191ED145A8D44228DE835DFF8BF56F3E639)

**Possible Cause**

The **module.json** file format is invalid.

**Common Scenarios**

1. There is an unnecessary comma (,) at the end of the JSON file.
2. The root element is not enclosed in curly braces ({}).

**Solution**

Check the format of the JSON file that reports the error. For example, check whether there is an unnecessary comma (,) at the end of the file and whether the root tag is a pair of braces ({}).

#### What Should I Do If the Error Message "The useNormalizedOHMUrl settings of packages xxx and the project useNormalizedOHMUrl: xxx do not match" Is Displayed During Compilation?

**Symptom**

Error message "The useNormalizedOHMUrl settings of packages xxx and the project useNormalizedOHMUrl: xxx do not match" is displayed during compilation

**Solution**

When [useNormalizedOHMUrl](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section13181758123312) is set to true, OHM URL uses the new concatenation and parsing method and cannot be used together with the old OHM URL. Otherwise, the URL cannot be identified during running.

You can resolve this issue in two ways:

- Modify the useNormalizedOHMUrl field in the project-level build-profile.json5 file of the problematic dependency package to be consistent with the current project. Then, regenerate the dependency package and replace the original one (the default value for useNormalizedOHMUrl is false).
  ```
  {
    "app": {
      "products": [
        {
           "buildOption": {
             "strictMode": {
               "useNormalizedOHMUrl": true
             }
           }
        }
      ]
    }
  }
  ```
- If there are many dependency packages with inconsistent useNormalizedOHMUrl values, you are advised to change the value of useNormalizedOHMUrl in the project-level build-profile.json5 and replace other inconsistent dependency packages.

If the issue persists, the HSP is a local package. In this case, import the HSP by adding it to **modules** in the project-level **build-profile.json5** file. The following is an example:

```
"modules": [
  {
    name: "hsp",   // HSP dependency
    srcPath: "../MyApplication_stageB/hsp",   // Absolute or relative path of the HSP dependency
  }
]
```

#### What Should I Do If the Error message "Could not resolve 'xxx' from" Is Displayed When the 'xxx' Directory Exists?

**Symptom**

The error message "Could not resolve '*xxx*' from" is displayed during compilation, but the *xxx* directory exists and contains an **Index** file.

**Cause**

When the directory is referenced, the lowercase index file is automatically combined during compilation. However, the directory contains an uppercase Index file. When the compilation is case-sensitive, an error is reported because the index file cannot be found.

**Solution**

When referencing a directory, explicitly specify the reference to the **Index** file in the directory, for example, **xxx/Index**.

#### What Should I Do If the User Directory Does Not Contain an .npmrc File?

**Symptom**

Error Message " Error: The hvigor depends on the npmrc file." Is Displayed During Project Creation Configure the npmrc file first." is displayed.

**Cause**

The .npmrc file does not exist in the user directory.

**Solution**

Create an .npmrc file in your user directory and configure the following information:

```
registry=https://repo.huaweicloud.com/repository/npm/
@ohos:registry=https://repo.harmonyos.com/npm/
```

#### What Should I Do If the Error Message "Error: the name 'XXX' can only contain [a-zA-Z0-9_]." Is Displayed During Compilation?

**Symptom**

The error message "Error: the name 'XXX' can only contain [a-zA-Z0-9_]" is displayed during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/c5V3H4w-TJiJCPmapa73vw/en-us_image_0000002821823581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=9339E70857CC20D82EFFFC23AD31E945882F6D488AF5C0EE6A2EA31038CC9C87)

**Solution**

Verify the file name. The file name can contain only uppercase letters, lowercase letters, digits, and underscores (_).

#### What Should I Do If the Error Message "Cannot add xxxx items to index" Is Displayed During Compilation?

**Symptom**

The error message "Cannot add xxxx items to index" is displayed during compilation.

**Cause**

A function in the compiled file contains a large number of object literals, array literals, and strings. As a result, the number of items exceeds the upper limit (65,536).

**Solution**

Check the relevant files and split the functions that have the aforementioned causes.

#### What should I do if the compilation hangs and the message "The modules directory at "xxx/workspace/node_modules" will be removed and reinstalled from scratch. Proceed? (Y/n) > true" is displayed?

**Symptom**

The compilation hangs, and the message "The modules directory at "xxx/workspace/node_modules" will be removed and reinstalled from scratch. Proceed? (Y/n) > true".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/8VuSrduPTm64jlJu3TMJwA/en-us_image_0000002821743595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=42D07EC36A74637F89C92D7EA9ADCCBF7817B3D10D2CE45258B10C5B71226DB6)

**Cause**

The pnpm version used by the build plugin is different from that used by DevEco Studio.

**Solution**

1. Use DevEco Studio 26.0.0 or later.
2. If you still want to use the current DevEco Studio version, delete the path mentioned in the error message (for example, delete the C:\Users\xxxx\.hvigor\project_caches\8e4ab2ae81c130fec666aeb0b81bd299 directory) and the C:\Users\xxxx\.hvigor\wrapper directory.

#### What Should I Do If the Error Message "Indexed access is not supported for fields(arkts-no-props-by-index)" Is Displayed During Compilation?

**Symptom**

If a class or interface field is dynamically invoked, the error message "Indexed access is not supported for fields(arkts-no-props-by-index)" is displayed during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/UJ0jZDJySJmQCoyLXg8isA/en-us_image_0000002821823569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=423F463BAA485ADFA3A8F919B7C4C3EE3611050640149BBF90527416C3B61C2E)

**Solution**

Modify the code.

```
getValue(breakpoint: string): T {
  return Reflect.get(this.options, breakpoint) as T;
}
```

#### What Should I Do If the Error Message "Declaration merging is not supported(arkts-no-decl-merging)" or "Cannot redeclare block-scoped variable 'xxx'" Is Displayed During Compilation?

**Symptom**

When the same variable, interface, or enum type is declared in different files, DevEco Studio does not report an error, but an error is reported during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/gV7RtnvBRzeUITzaA6J_9Q/en-us_image_0000002821743575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A343C699989A24B1EF843FB3413E5AB738FA4B91AFE1CE99AABDA8D40C80E4C7)

**Solution**

If a file does not contain the **export** keyword, it is considered part of the global namespace, effectively making two files act as if they are the same file.

To resolve the issue, add the **export** keyword to make the file an independent namespace, or add the declared content to a custom namespace.

#### What Should I Do If the Error Message "ERROR: ArkTS Compiler Error ERROR: /bin/sh: "xxxx/es2abc": Operation not permitted" Is Displayed During Compilation?

**Symptom**

The error message "ERROR: ArkTS Compiler Error ERROR: /bin/sh: "xxxx/es2abc": Operation not permitted" is displayed during compilation.

**Cause**

After the SDK is obtained, the security settings of macOS add the com.apple.quarantine identifier to the executable file. As a result, the file cannot be executed.

**Solution**

Delete the com.apple.quarantine flag from the executable file.

```
xattr -d com.apple.quarantine /path/to/es2abc
```
