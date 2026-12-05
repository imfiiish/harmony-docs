---
title: "How do I remove the error 'Cannot read properties of undefined(reading 'XXX')'?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-108
fileName: faqs-compiling-and-building-108
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# How do I remove the error "Cannot read properties of undefined(reading 'XXX')"?

Rectify the fault based on the value of *XXX*. If the fault persists, refer to the final solution.

- Scenario 1:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'setEnabled')" is displayed.
  **Cause Analysis**
  The **hvigorfile.ts** file contains the following code:
  ```
  import { hvigor, getHvigorNode } from "@ohos/hvigor"
  import { hapTasks} from '@ohos/hvigor-ohos-plugin';
  // Problem Code
  getHvigorNode(__filename).getTaskByName('XXX').setEnabled(false);
  export default {
      system: hapTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins: []         /* Custom plugin to extend the functionality of Hvigor. */
  }
  ```
  **Solution**
  1. Ensure that the specified task is a task in the current HvigorNode.
    For example, if the error occurs in **hvigorfile.ts** of the entry module, valid *XXX* values include the following: **default@SignHap**, **default@CollectDebugSymbol**, and **assembleHap**, as shown in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/QDED4NMQRK2tG1R00OaTBQ/en-us_image_0000002289418625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6BD86CFEA05ED9988E9D68A1ADAF8EB5344B267749885DBB29A7FDAFD5AE2CC)
  2. Use getTaskByName only in the Hvigor configuration phase or later phases, including beforeNodeEvaluate, afterNodeEvaluate, nodesEvaluated, taskGraphResolved, and buildFinished.
  **Reference**
  [Lifecycle and Hooks](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316)
- Scenario 2:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'isSO')" is displayed.
  **Solution**
  Upgrade DevEco Studio to 5.1.0.840 or later.
- Scenario 3:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'getPluginId')" is displayed.
  **Solution**
  Set the value of **system** in the **export default** object in **hvigorfile.ts** to **appTasks**, **hapTasks**, **hspTasks**, or **harTasks**.
  ```
  import { harTasks } from '@ohos/hvigor-ohos-plugin';
  
  export default {
      system: harTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
      plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
  }
  ```
- Scenario 4:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'getNeedExecTargetServiceList')" is displayed.
  **Solution**
  Set the **type** field in **module.json5** of the module to match the **system** field of the **export default** object in **hvigorfile.ts**. For the mappings of the two fields, see the following table.
  | type Field in module.json5 | system Field of the export default Object in hvigorfile.ts |
  | --- | --- |
  | entry | hapTasks |
  | feature | hapTasks |
  | shared | hspTasks |
  | har | harTasks |
- Scenario 5:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'app')" is displayed.
  **Solution**
  Ensure that the **AppScope/app.json5** file exists in the project directory.
- Scenario 6:
  **Symptom**
  When a unit test is performed in the Linux environment, the error "Cannot read properties of undefined(reading 'toString')" occurs.
  **Solution**
  Currently, unit tests are not supported in the Linux environment.
- Scenario 7:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'kind')" is displayed.
  **Solution**
  Check whether the ArkTS code contains the following negative example:
  ```
  // Incorrect writing: empty array 
  class w {
    public a: [][] = []
    test() {
      console.log("1", this.a[0])
    }
  }
  ```
  ```
  // Correct writing
  class w {
    public a: string[][] = []
    test() {
      console.log("1", this.a[0])
    }
  }
  ```
- Scenario 8:
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'getltem')" is displayed.
  **Solution**
  Add **.domStorageAccess(true)** to the controller that loads the WebView.
- Scenario 9
  **Symptom**
  During compilation and build, the error message "Cannot read properties of undefined(reading 'clear')" is displayed.
  **Cause Analysis**
  Configure the following content in the **hvigor/hvigor-config.json5** file in the project root directory to open the stack.
  ```
  {
    "debugging": {
      "stacktrace": true
      /* Disable stacktrace compilation. Value: [ true | false ]. Default: false */
    },
  }
  ```
  Check whether the stack content is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/B8cH-PulQNGUfqeX2s2sAw/en-us_image_0000002289305561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4AB460D87402C1D5FEC401B73FC2E3D718FC34DC80AEFC4CD6731B102BB8784)
  **Solution**
  Check whether DevEco Studio is using third-party plugins such as security hardening plugins. If yes, disable them and check whether the issue persists. If it persists, refer to the final solution.
- Scenario 10
  **Symptom**
  During the HAP coverage test, the error message "Error Message: Cannot read properties of undefined (reading 'module')" is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/ZiylvqlWRZC-L_ogTK4vLw/en-us_image_0000002523012117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=B08EFB1DB85EBF064EE13D2E2C68C08CB49D53639772ED0BEA973A345E07F102)
  **Possible Causes**
  The **build-profile.json5** file of the HAP and HSP modules in the project contains **ohosTest**, but the **ohosTest** directory does not exist. As a result, the **ohosTest** information of the module fails to be obtained during the build.
  **Solution**
  Check all modules of the project. If **ohosTest** is configured in targets in the **build-profile.json5** file, ensure that the **src/ohosTest** directory and the corresponding directory structure exist in the module. If **ohosTest** is not required, delete **ohosTest** from targets.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/hKUUwbwFSdW97rqqENaZSg/en-us_image_0000002490972342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=9467DAD8F9DDA07E0B277E319D339918F25FE6850EC3C8DBBB827652800647DA)
- Final Solution:
  If none of the preceding solutions work, open the stack and check the code based on the stack information.
  To open the stack, configure the following content in the **hvigor/hvigor-config.json5** file in the root directory of the project:
  ```
  {
    "debugging": {
      "stacktrace": true
      /* Disable stacktrace compilation. Value: [ true | false ]. Default: false */
    },
  }
  ```
  Check the **hvigorconfig.ts** and **hvigorfile.ts** files first, and then check other files.
  If no problem is found in the preceding files, submit a trouble ticket to us in time.
