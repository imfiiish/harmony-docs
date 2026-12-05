---
title: "Performance Optimization Practices: Custom Plugins and Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-plugin-task-practice
fileName: ide-plugin-task-practice
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Improving Build Efficiency > Practices"
updated: "2026-12-03 06:51:26"
---
# Performance Optimization Practices: Custom Plugins and Tasks

#### Overview

You can extend the build capabilities through custom plugins and custom tasks to meet requirements such as automated build steps and customized resource processing. This topic covers the following key points:

1. Analyzing potential performance issues and providing optimization solutions with custom plugin examples
2. Analyzing potential performance issues and providing optimization solutions with custom task examples

#### Optimizing Custom Plugins

#### Example

You can develop [custom plugins](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-plugin) by implementing the [HvigorPlugin API](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section182865194515). The following example defines a plugin in **entry/hvigorfile.ts** to simulate the scenario where necessary resources are downloaded at the beginning of the HAP build.

```
// entry/hvigorfile.ts
import { hapTasks } from '@ohos/hvigor-ohos-plugin';
import { HvigorPlugin, HvigorNode } from '@ohos/hvigor';

class MyCustomPlugin implements HvigorPlugin {
  pluginId = 'customPlugin';

  async apply(node: HvigorNode): Promise<void> {
    console.log('download start at', new Date());
    await new Promise<void>((resolve) => {
      setTimeout(() => {
        // Simulate a time-consuming operation using a delay.
        console.log('download end at', new Date());
        resolve();
      }, 5000);
    });
  }
}

export default {
  system: hapTasks,
  plugins: [new MyCustomPlugin()]
}
```

Click **ReBuild Project**. The following logs are displayed in the build window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/O4HSzADaSVuylXnCYfp55Q/en-us_image_0000002821822799.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBB45DF1B2E0533372ED11F4EFA1099052DFA798A3B9A70311C18981A4CFB882)

Executing **Sync** also triggers a download operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Z5XOos1WRu2ZSTWGC0CAsQ/en-us_image_0000002793022852.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0A0AFE7809A61D54C57D3EF1005DC44C3D247448D2F9F1449AF18A437303325)

#### Issue Analysis

The **apply** method of **HvigorPlugin** runs during the configuration phase of the build [lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) (internal lifecycle functions in this phase are not exposed to developers). In the preceding example, the time-consuming download logic runs directly within the **apply** method. Since the **apply** method provides no incremental skip mechanism, the logic runs for every build and blocks the main thread, compromising the development efficiency.

#### Optimization Solution

Avoid executing time-consuming service logic directly within the **apply** method. You are advised to:

- Place the service logic in a specific lifecycle hook function, such as hvigor.nodesEvaluated(), to ensure that the logic is executed at a specific phase.
- Register the service logic as an HvigorTask so that it runs during the execution phase of the build lifecycle, with the option of using the task's incremental mechanism to avoid redundant execution.

The following example refactors the preceding implementation by using an **HvigorTask** to host the service logic.

```
// entry/hvigorfile.ts
import { hapTasks, OhosPluginId, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
import { HvigorPlugin, HvigorNode, hvigor } from '@ohos/hvigor';

class MyCustomPlugin implements HvigorPlugin {
  pluginId = 'customPlugin';

  async apply(node: HvigorNode): Promise<void> {
    const hapContext = node?.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    hapContext?.targets((target: Target) => {
      const targetName = target.getTargetName();
      // Encapsulate the service logic into the task. No download logic runs within the apply method. Instead, the download operation is deferred to the task execution phase.
      node?.registerTask({
        name: `${targetName}@DownloadTask`,
        async run() {
          console.log('download start at', new Date());
          await new Promise<void>((resolve) => {
            setTimeout(() => {
              // Simulate a time-consuming operation using a delay.
              console.log('download end at', new Date());
              resolve();
            }, 5000);
          });
        },
        // Set the tasks on which this task depends. The PreBuild task will be executed before this task.
        dependencies: [`${targetName}@PreBuild`],
        // Set the tasks that depend on this task. This task will be executed before the CreateModuleInfo task.
        postDependencies: [`${targetName}@CreateModuleInfo`]
      });
    });
  }
}

export default {
  system: hapTasks,
  plugins: [new MyCustomPlugin()]
}
```

After refactoring, the **Sync** flow does not trigger downloads.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/njk5y-jdRECDpKsC_mH7Fg/en-us_image_0000002821822801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E16B01688579C26C554AFE602E4FAA3BEFA4F09E993AC55A844D1BECDB5E627)

The user-defined service logic runs in the task execution phase.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/T_2ulfBHSxGZBT4vMOVYmA/en-us_image_0000002821822807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=205A4BFB92E25AB2D23068F0845135339C6153EA5AFCD0CFF56C7C7245C50C31)

You can also further leverage the task's incremental mechanism to optimize incremental build scenarios, as described in subsequent sections.

#### Optimizing Custom Tasks

#### Example

You can develop custom tasks by registering [HvigorTask](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section2386634104512) via the [registerTask](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section6972141673518) API in the **hvigorfile.ts** file. Multiple tasks can be registered in each module-level **hvigorfile.ts** file. The dependencies between tasks are declared using [dependencies](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section16299334294) (tasks on which this task depends) and [postDependencies](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section25972367914) (tasks that depend on this task).

In the following example, two **HvigorTask** instances are registered in the **entry/hvigorfile.ts** file to simulate the scenario involving operations on the build products.

```
// entry/hvigorfile.ts
// Register two custom tasks to operate on the output directory.
import { hapTasks, OhosPluginId, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
import { getNode, hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const node: HvigorNode | undefined = getNode(__filename);
  const hapContext = node?.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
  hapContext?.targets((target: Target) => {
    const targetName = target.getTargetName();
    const buildTargetOutputPath = target.getBuildTargetOutputPath();
    // Register the custom task CustomTask0.
    node?.registerTask({
      name: `${targetName}@CustomTask0`,
      async run() {
        await new Promise<void>((resolve) => {
          setTimeout(() => {
            // Simulate a time-consuming operation using a delay.
            console.log(`${this.name} Processing files in the directory:`, buildTargetOutputPath);
            resolve();
          }, 5000);
        });
      },
      // Set the tasks on which this task depends. The SignHap task will be executed before this task.
      dependencies: [`${targetName}@SignHap`],
      // Set the tasks that depend on this task. This task will be executed before the assembleHap task.
      postDependencies: ['assembleHap']
    });
    // Register the custom task CustomTask1.
    node?.registerTask({
      name: `${targetName}@CustomTask1`,
      async run() {
        await new Promise<void>((resolve) => {
          setTimeout(() => {
            console.log(`${this.name} Processing files in the directory:`, buildTargetOutputPath);
            resolve();
          }, 5000);
        });
      },
      dependencies: [`${targetName}@SignHap`],
      postDependencies: ['assembleHap']
    });
  });
});

export default {
  system: hapTasks,
  plugins: []
}
```

Click **ReBuild Project**. The following logs are displayed in the build window, from which you can see that the end-to-end full build takes approximately 15 seconds.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/JV5GrlAQQO-WmcRhQS7CTQ/en-us_image_0000002792862894.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=351358E1C99C8829A2EC6250937E724C4484E93EE82BCEBCA1A89163B7FE5FCC)

#### Issue Analysis

The preceding sample code has two issues: repeated builds and serialized builds.

- Issue 1: repeated builds
  - Symptom: The two custom tasks run again on every build even when no source code changes occur. This is reflected in roughly identical duration for two consecutive builds, and the custom tasks show the Finished status, indicating that the tasks have completed execution.
  - Impact: Custom tasks run on every build, compromising the development efficiency.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/6xr8len3QbmcZ7kes99SGw/en-us_image_0000002821822803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC4FC62715F388352A469C46F0105B325CA6A52C3D849019A51F654D2B896592)
- Issue 2: serialized builds
  - Symptom: The two custom tasks have no dependencies between them. However, Build Analyzer shows that CustomTask0 and CustomTask1 run serially on the main thread, blocking other tasks from running on the main thread.
  - Impact: The total build time equals the sum of the durations of individual tasks, leading to long build times and underutilized CPU resources.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/5DPE_4SYTUWm8d4lEb0eDw/en-us_image_0000002792862892.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F73C699381ACB5C58C49860DD361BBD001E0F43C6089F76A131FE48337F3FECD)

#### Optimization Solution

To address the issues above, the following optimization solutions are recommended.

- Solution 1: incremental build
  Use the incremental build mechanism by configuring the [input](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section2697112881011) or [output](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section131451256911) function to declare the files or directories on which the task depends. Hvigor records the metadata hash values of these files or directories and executes the task only when they change.
  The following example shows the optimized code with the
  input
  function added.
  ```
  // entry/hvigorfile.ts
  // Register two custom tasks to operate on the output directory.
  import fs from 'node:fs';
  import { hapTasks, OhosPluginId, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
  import { getNode, hvigor, HvigorNode, TaskInput } from '@ohos/hvigor';
  
  hvigor.nodesEvaluated(() => {
    const node: HvigorNode | undefined = getNode(__filename);
    const hapContext = node?.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    hapContext?.targets((target: Target) => {
      const targetName = target.getTargetName();
      const buildTargetOutputPath = target.getBuildTargetOutputPath();
      // Register the custom task CustomTask0.
      node?.registerTask({
        name: `${targetName}@CustomTask0`,
        async run() {
          await new Promise<void>((resolve) => {
            setTimeout(() => {
              // Simulate a time-consuming operation using a delay.
              console.log(`${this.name} Processing files in the directory:`, buildTargetOutputPath);
              resolve();
            }, 5000);
          });
        },
        // Add the input dependency configuration.
        input(input: TaskInput) {
          if (fs.existsSync(buildTargetOutputPath)) {
            // The input.file method declares the files or directories that the task depends on. Here, buildTargetOutputPath is added to the incremental check set.
            // When the contents of the directory specified by buildTargetOutputPath remain unchanged, the task is skipped.
            input.file(buildTargetOutputPath);
          }
        },
        // Set the tasks on which this task depends. The SignHap task will be executed before this task.
        dependencies: [`${targetName}@SignHap`],
        // Set the tasks that depend on this task. This task will be executed before the assembleHap task.
        postDependencies: ['assembleHap']
      });
      // Register the custom task CustomTask1.
      node?.registerTask({
        name: `${targetName}@CustomTask1`,
        async run() {
          await new Promise<void>((resolve) => {
            setTimeout(() => {
              console.log(`${this.name} Processing files in the directory:`, buildTargetOutputPath);
              resolve();
            }, 5000);
          });
        },
        // Add the input dependency configuration.
        input(input: TaskInput) {
          if (fs.existsSync(buildTargetOutputPath)) {
            input.file(buildTargetOutputPath);
          }
        },
        dependencies: [`${targetName}@SignHap`],
        postDependencies: ['assembleHap']
      });
    });
  });
  
  export default {
    system: hapTasks,
    plugins: []
  }
  ```
  When no code changes are made, the custom tasks show the **UP-TO-DATE** status in a repeated build, indicating that they have been skipped.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/dt6QGLUpRKGYYeqDbjxklw/en-us_image_0000002793022856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=14229D4772F94CE619799ACE2EB2E51B9BDE37922594D7FF6E4A4E1426D34F58)
- Solution 2: parallel execution
  For time-consuming tasks, you can use the [submitWorker](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section94763341419) API to distribute tasks to worker threads for parallel execution.
  When to use:
  - A single task takes a long time to process (for example, compressing a large number of files or transpiling code).
  - Multiple tasks of the same type do not depend on each other.
  - Multi-core CPU resources need to be fully utilized.
  The optimized sample code is as follows.
  1. Implement the worker script.
    ```
    // Create the custom-job.js file in the entry/scripts directory.
    async function runJob(workInput) {
      await new Promise((resolve) => {
        setTimeout(() => {
          console.log(`${workInput.taskName} Processing files in the directory:`, workInput.outputPath);
          resolve();
        }, 5000);
      })
    }
    
    exports.runJob = runJob;
    ```
  2. Modify the run implementation by using submitWorker to load the custom-job.js script and submit it to the worker thread for execution.
    ```
    // entry/hvigorfile.ts
    // Register two custom tasks to operate on the output directory.
    import fs from 'node:fs';
    import path from "node:path";
    import { hapTasks, OhosPluginId, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
    import { getNode, hvigor, HvigorNode, TaskInput, submitWorker } from '@ohos/hvigor';
    
    hvigor.nodesEvaluated(() => {
      const node: HvigorNode | undefined = getNode(__filename);
      const hapContext = node?.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
      hapContext?.targets((target: Target) => {
        const targetName = target.getTargetName();
        const buildTargetOutputPath = target.getBuildTargetOutputPath();
        // Register the custom task CustomTask0.
        node?.registerTask({
          name: `${targetName}@CustomTask0`,
          async run() {
            // Submit the custom-job.js script to the worker thread for execution. Ensure that the file source is trusted.
            submitWorker(node, this.name, path.join(__dirname, 'scripts', 'custom-job.js', 'runJob'), {
              workInput: {
                taskName: this.name,
                outputPath: buildTargetOutputPath,
              }
            });
          },
          // Add the input dependency configuration.
          input(input: TaskInput) {
            if (fs.existsSync(buildTargetOutputPath)) {
              input.file(buildTargetOutputPath);
            }
          },
          // Set the tasks on which this task depends. The SignHap task will be executed before this task.
          dependencies: [`${targetName}@SignHap`],
          // Set the tasks that depend on this task. This task will be executed before the assembleHap task.
          postDependencies: ['assembleHap']
        });
        // Register the custom task CustomTask1.
        node?.registerTask({
          name: `${targetName}@CustomTask1`,
          async run() {
            // Submit the custom-job.js script to the worker thread for execution. Ensure that the file source is trusted.
            submitWorker(node, this.name, path.join(__dirname, 'scripts', 'custom-job.js', 'runJob'), {
              workInput: {
                taskName: this.name,
                outputPath: buildTargetOutputPath,
              }
            });
          },
          // Add the input dependency configuration.
          input(input: TaskInput) {
            if (fs.existsSync(buildTargetOutputPath)) {
              input.file(buildTargetOutputPath);
            }
          },
          dependencies: [`${targetName}@SignHap`],
          postDependencies: ['assembleHap']
        });
      });
    });
    
    export default {
      system: hapTasks,
      plugins: []
    }
    ```
  Parallel effect verification:
  1. As observed in Build Analyzer, CustomTask0 and CustomTask1 are executed in parallel.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/c9MZFlRHQ-6HGzVLv_Ntew/en-us_image_0000002792862886.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=5629E6A517BE932E0F3DA5322A294B2698D7794796413C2543D9C5206A396992)
  2. The build time is also optimized, dropping from approximately 15 seconds for an end-to-end full build to around 10 seconds.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/q_PprN1zSGe8WPsNIdEonw/en-us_image_0000002793022860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0E5643D17B211380DE2DBD43774EBDB37833C30C778B6B0B63B0B00E0BF3F9F)

#### Summary

When developing custom plugins and tasks, you can apply and verify the following optimization practices:

1. Encapsulate complex, time-consuming service logic as independent HvigorTask instances and register them in the apply method of the plugin.
2. Use plugins only to organize and manage HvigorTask instances, rather than handling task execution logic.
3. Avoid writing synchronous code in the global scope of hvigorfile.ts. Instead, use lifecycle hooks such as nodesEvaluated to control the execution timing.
4. Configure input for custom tasks to declare dependency files, or configure output to declare output files. On consecutive builds, verify that unchanged tasks are skipped, as indicated by the UP-TO-DATE build status.
5. Distribute time-consuming tasks to worker threads using submitWorker, and verify parallel execution through Build Analyzer.
