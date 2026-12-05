---
title: "API Usage Examples"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-sample
fileName: ide-build-expanding-sample
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Expanding Build Capabilities > Using APIs for Extending Your Build"
updated: "2026-12-03 06:51:26"
---
# API Usage Examples

Register a project-level task and a module-level task in the project-level **hvigorfile.ts** file.

```
// Project-level hvigorfile.ts file
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks, OhosHapContext, OhosPluginId, Target } from '@ohos/hvigor-ohos-plugin';

// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    context() {
      return {
        data: 'customPlugin xxx'
      };
    },
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.nodesEvaluated(async () => {
        // Register a module-level task.
        hapTask(currentNode);
      });
    }
  };
}
function hapTask(currentNode: HvigorNode) {
  // Obtain child node information after all nodes are loaded.
  currentNode.subNodes((node: HvigorNode) => {
    // Obtain the context information of the HAP module.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const moduleName = hapContext?.getModuleName();
    hapContext?.targets((target: Target) => {
      const targetName = target.getTargetName();
      const outputPath = target.getBuildTargetOutputPath();
      // Disable the task.
      node.getTaskByName(`${target.getTargetName()}@SignHap`)?.setEnable(false);
      node.registerTask({
        // Task name.
        name: `${targetName}@onlineSignHap`,
        // Function that defines the task logic.
        run() {
          console.log('module Task');
        },
        // Configure the previous task that this task depends on.
        dependencies: [`${targetName}@PackageHap`],
        // Configure the task that depends on this task.
        postDependencies: ['assembleHap']
      });
    });
  });
}
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
};
```
