---
title: "Plugin Context"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-context
fileName: ide-build-expanding-context
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Expanding Build Capabilities > Using APIs for Extending Your Build"
updated: "2026-12-03 06:51:22"
---
# Plugin Context

#### OhosPluginId

Defines plugin IDs for **hvigor-ohos-plugin**.

#### Modules to Import

```
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';
```

| Constant | Type | Description |
| --- | --- | --- |
| OHOS_APP_PLUGIN | String | AppPlugin ID. |
| OHOS_HAP_PLUGIN | String | HapPlugin ID. |
| OHOS_HSP_PLUGIN | String | HspPlugin ID. |
| OHOS_HAR_PLUGIN | String | HarPlugin ID. |

#### OhosAppContext

Represents the context extension API provided by the **appTasks** plugin externally, containing project information, product information, and other details.

#### Modules to Import

```
import { OhosAppContext } from '@ohos/hvigor-ohos-plugin';
```

#### getProjectName

getProjectName: () => string

Obtains the project name.

**Returns**

| Type | Description |
| --- | --- |
| String | Project name. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const projectName = appContext.getProjectName();
  console.log(`Project Name: ${projectName}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getProjectPath

getProjectPath: () => string

Obtains the project path.

**Returns**

| Type | Description |
| --- | --- |
| String | Project path. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const projectPath = appContext.getProjectPath();
  console.log(`Project Path: ${projectPath}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildRootPath

getBuildRootPath: () => string

Obtains the root path of the build directory.

**Returns**

| Type | Description |
| --- | --- |
| String | Root path of the build directory. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const buildRootPath = appContext.getBuildRootPath();
  console.log(`Build Root Path: ${buildRootPath}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildProductOutputPath

getBuildProductOutputPath: () => string

Obtains the output path of the current product build package.

**Returns**

| Type | Description |
| --- | --- |
| String | Output path of the current product build package. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const buildProductOutputPath =  appContext.getBuildProductOutputPath();
  console.log(`Build Product Output Path: ${buildProductOutputPath}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getCurrentProduct

getCurrentProduct: () => Product

Obtains the product object specified by the current build.

**Returns**

| Type | Description |
| --- | --- |
| [Product](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section1553414254713) | Product object specified by the current build. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const currentProduct = appContext.getCurrentProduct();
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildMode

getBuildMode: () => string

Obtains the build mode (**BuildMode**) specified by the current build.

**Returns**

| Type | Description |
| --- | --- |
| String | **BuildMode** specified by the current build. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const buildMode = appContext.getBuildMode();
  console.log(`Build Mode: ${buildMode}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getAppJsonOpt

getAppJsonOpt: () => AppJson.AppOptObj

Obtains the object in the **app.json5** file in the current build.

**Returns**

| Type | Description |
| --- | --- |
| [AppJson.AppOptObj](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) | Object obtained from the **app.json5** file for the current build. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const appJsonOpt =  appContext.getAppJsonOpt();
  console.log(`bundleName: ${appJsonOpt.app.bundleName}`);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setAppJsonOpt

setAppJsonOpt: (appJsonOpt: AppJson.AppOptObj) => void

Sets the object in the **app.json5** file in the current build.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| appJsonOpt | [AppJson.AppOptObj](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) | Yes | Object to set. |

The **setAppJsonOpt** API performs schema validation; if the passed object does not conform to the validation rules, an exception will be thrown.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosPluginId, OhosAppContext, AppJson } from '@ohos/hvigor-ohos-plugin';
import { hvigor, getNode, HvigorNode  } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const node: HvigorNode = getNode(__filename);
  const appContext = node.getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  console.log('projectName:', appContext.getProjectName());
  const appJson5: AppJson.AppOptObj = appContext.getAppJsonOpt();
  if (appContext.getBuildMode() === 'debug') {
    appJson5.app.versionName = '1.0.0-debug';
  } else {
    appJson5.app.versionName = '1.0.0-release';
  }
  appContext.setAppJsonOpt(appJson5);
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildProfileOpt

getBuildProfileOpt: () => ProjectBuildProfile.ProjectProfileOpt

Obtains the object from the **build-profile.json5** file located in the root directory of the current build.

**Returns**

| Type | Description |
| --- | --- |
| [ProjectBuildProfile.ProjectProfileOpt](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app) | Object obtained from the **build-profile.json5** file located in the root directory of the current build. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const buildProfileOpt = appContext.getBuildProfileOpt();
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setBuildProfileOpt

setBuildProfileOpt: (buildProfileOpt: ProjectBuildProfile.ProjectProfileOpt) => void

Sets the object in the **build-profile.json5** file for the current build.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buildProfileOpt | [ProjectBuildProfile.ProjectProfileOpt](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app) | Yes | Object to set. |

- The setBuildProfileOpt API performs schema validation; if the passed object does not conform to the validation rules, an exception will be thrown.
- The maxFlowDepth field cannot be set using the setBuildProfileOpt method.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  const buildProfileOpt = appContext.getBuildProfileOpt();
    // Add an external module.
  const newModule = {
    "name": "har",
        "srcPath": "./../MyApplication40/har",// Ensure that the source code module exists.
  }
  buildProfileOpt.modules.push(newModule);
  appContext.setBuildProfileOpt(buildProfileOpt);
  console.log(buildProfileOpt.modules.map(module => {
    return module.name;
  }));
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmDependencyInfo

getOhpmDependencyInfo: () => Record<string, OhpmDependencyInfo> | object

Obtains the dependency information of a project, including the HARs and HSPs in **dependencies** and **dynamicDependencies**.

If this API is called before the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase, the obtained dependency information is inaccurate, and an error may be reported when the dependency information is used later. You are advised to use the [getOhpmDependencyInfoV2()](#section1897251184819) API instead.

**Since**: Hvigor 5.0.0

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> \| object | Dependency information of the project. |

**Example**

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const ohpmInfo = rootNodeContext.getOhpmDependencyInfo();
      console.log(ohpmInfo)
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmDependencyInfoV2

getOhpmDependencyInfoV2: () => Record<string, OhpmDependencyInfo>

Obtains the dependency information of a project, including the HARs and HSPs in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.2

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | Dependency information of the project. |

This API can be called to obtain dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';
// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(() => {
        const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
        if (!rootNodeContext) {
          return;
        }
        const ohpmInfo = rootNodeContext.getOhpmDependencyInfoV2();
        console.log(ohpmInfo)
      })
    }
  };
}
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getAllDependencyInfo

getAllDependencyInfo: () => Record<string, OhpmDependencyInfo>

Obtains all dependency information of a project, including HARs, HSPs, .so files, and npm packages in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.1

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | All dependency information of the project. |

This API can be called to obtain complete dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

Example

```
// Project-level hvigorfile.ts file
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(async () => {
        const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
        if (!rootNodeContext) {
          return;
        }
        const allDependencyInfo = rootNodeContext.getAllDependencyInfo();
        console.log(allDependencyInfo);
      })
    }
  };
}

export default {
  system: appTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins: [customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmRemoteHspDependencyInfo

getOhpmRemoteHspDependencyInfo: (isSigned: boolean | undefined) => Record<string, OhpmDependencyInfo>

Obtains the HSP dependency information of a project, including the HSP dependencies in **dependencies** and **dynamicDependencies**.

If this API is called before the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase, the obtained dependency information is inaccurate, and an error may be reported when the dependency information is used later. You are advised to use the [getOhpmRemoteHspDependencyInfoV2()](#section1697717782918) API instead.

**Since**: Hvigor 5.6.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isSigned | boolean \| undefined | No | Whether to obtain the paths of the signed HSPs. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | HSP dependency information of the project. |

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks, OhosHapContext, OhosAppContext, OhosPluginId, Target } from '@ohos/hvigor-ohos-plugin';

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
        // Obtain the context of the HAP module.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    hapContext?.targets((target: Target) => {
      const targetName = target.getTargetName();
      node.registerTask({
                // Task name.
        name: `${targetName}@getRemoteHspInfo`,
                // Function that defines the task logic.
        run() {
          const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
          if (!rootNodeContext) {
            return;
          }
                    // Obtain the information about the unsigned remote HSPs.
          const remoteHspInfo = rootNodeContext.getOhpmRemoteHspDependencyInfo(false);
          console.log(remoteHspInfo)
                    // Obtain the information about the signed remote HSPs.
          const signedRemoteHspInfo = rootNodeContext.getOhpmRemoteHspDependencyInfo(true);
          console.log(signedRemoteHspInfo)
        },
                // Configure the previous task that this task depends on.
        dependencies: [`${targetName}@PackageHap`],
        // Configure subsequent tasks that depend on this task.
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

#### getOhpmRemoteHspDependencyInfoV2

getOhpmRemoteHspDependencyInfoV2: (isSigned: boolean | undefined) => Record<string, OhpmDependencyInfo>

Obtains the HSP dependency information of a project, including the HSP dependencies in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isSigned | boolean \| undefined | No | Whether to obtain the paths of the signed HSPs. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | HSP dependency information of the project. |

This API can be called to obtain dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';
// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(async () => {
        currentNode.subNodes((node: HvigorNode) => {
          // Obtain the context of the HAP module.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return
          }
          // Obtain the information about the unsigned remote HSPs.
          const remoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfoV2(false);
          console.log(remoteHspInfo);
          // Obtain the information about the signed remote HSPs.
          const signedRemoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfoV2(true);
          console.log(signedRemoteHspInfo);
        });
      });
    }
  };
}
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getDependenciesOpt

getDependenciesOpt: () => any

Obtains the dependencies configured in the project-level **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Returns**

| Type | Description |
| --- | --- |
| Any | Dependencies configured in the project-level **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const DependenciesInfo = rootNodeContext.getDependenciesOpt();
      console.log(DependenciesInfo)
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setDependenciesOpt

setDependenciesOpt: (dependencies: any) => void

Sets the dependencies in the project-level **oh-package.json5** file. Ensure that the **dependencies** field exists in the **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dependencies | Any | Yes | Dependencies to set in **oh-package.json5** of the current project. |

Example

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const dependenciesInfo = rootNodeContext.getDependenciesOpt()
            dependenciesInfo["har"] = "./har";  // Ensure that the dependencies exist.
      rootNodeContext.setDependenciesOpt(dependenciesInfo);
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getDevDependenciesOpt

getDevDependenciesOpt: () => any

Obtains the development dependencies (**devDependencies**) in the project-level **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Returns**

| Type | Description |
| --- | --- |
| Any | Development dependencies (**devDependencies**) configured in the project-level **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const devDependenciesInfo = rootNodeContext.getDevDependenciesOpt();
      console.log(devDependenciesInfo)
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setDevDependenciesOpt

setDevDependenciesOpt: (devDependencies: any) => void

Sets the development dependencies (**devDependencies**) in the project-level **oh-package.json5** file. Ensure that the **devDependencies** field exists in the **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| devDependencies | Any | Yes | Development dependencies (**devDependencies**) to set in **oh-package.json5** of the current project. |

Example

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const devDependenciesInfo = rootNodeContext.getDevDependenciesOpt()
            devDependenciesInfo["har"] = "./har";  // Ensure that the development dependencies exist.
      rootNodeContext.setDevDependenciesOpt(devDependenciesInfo);
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getDynamicDependenciesOpt

getDynamicDependenciesOpt: () => any

Obtains the dynamic dependencies (**dynamicDependencies**) configured in the project-level **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Returns**

| Type | Description |
| --- | --- |
| Any | Dynamic dependencies (**dynamicDependencies**) configured in the project-level **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const dynamicDependenciesInfo = rootNodeContext.getDynamicDependenciesOpt();
      console.log(dynamicDependenciesInfo)
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setDynamicDependenciesOpt

setDynamicDependenciesOpt: (dynamicDependencies: any) => void

Sets the dynamic dependencies (**dynamicDependencies**) in the project-level **oh-package.json5** file. Ensure that the **dynamicDependencies** field exists in the **oh-package.json5** file.

**Since**: Hvigor 5.0.10

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dynamicDependencies | Any | Yes | Dynamic dependencies (**dynamicDependencies**) to set in the project-level **oh-package.json5** file. |

Example

```
// Project-level hvigorfile.ts file
import { HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Custom plugin code
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      const rootNodeContext = currentNode.getContext(OhosPluginId.OHOS_APP_PLUGIN);
      if (!rootNodeContext) {
        return;
      }
      const dynamicDependenciesInfo = rootNodeContext.getDynamicDependenciesOpt()
            dynamicDependenciesInfo["har"] = "./har";  // Ensure that the dynamic dependencies exist.
      rootNodeContext.setDynamicDependenciesOpt(dynamicDependenciesInfo);
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOverrides

getOverrides: () => any

Obtains the **overrides** settings configured in the project-level **oh-package.json5** file.

**Since**: Hvigor 5.10.3

**Returns**

| Type | Description |
| --- | --- |
| Any | **overrides** settings configured in the project-level **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import {OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';
hvigor.afterNodeEvaluate(node => {
  const appContext = node.getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    let dependency = appContext.getOverrides() ?? {};
    console.log(dependency)
  }
});
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setOverrides

setOverrides: (overrides: any) => void

Sets the **overrides** field in the project-level **oh-package.json5** file.

**Since**: Hvigor 5.10.3

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| overrides | Any | Yes | **overrides** field to set in the project-level **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import {OhosAppContext, OhosHapContext, OhosPluginId} from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';
hvigor.afterNodeEvaluate(node => {
  const appContext = node.getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    let dependency = appContext.getOverrides() ?? {};
    dependency['library'] = 'file:./library.har'; // Dynamically add a dependency on an internal HAR within your project in the project-level oh-package.json5 file.
    appContext.setOverrides(dependency);
    return;
  }
  const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
  if (hapContext) {
    const dependency = hapContext.getDependenciesOpt();
    dependency['library'] = 'file:./../library';    // Dynamically add a dependency on an internal module in the project to the entry module.
    hapContext.setDependenciesOpt(dependency);
  }
});
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getSdkDetails

getSdkDetails: () => SdkDetails

Obtains SDK information.

**Since**: Hvigor 6.0.4

**Returns**

| Type | Description |
| --- | --- |
| [SdkDetails](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section1463642114714) | SDK information. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { OhosAppContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';

export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    context() {
      return {
        data: 'customPlugin xxx'
      };
    },
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.afterNodeEvaluate(node => {
        const appContext = node.getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
        if (appContext) {
          let sdk = appContext.getSdkDetails();
          console.log(sdk?.getSdkDir())
          console.log(sdk?.isOhos())
          console.log(sdk?.getSdkVersion())
          console.log(sdk?.getEtsComponentVersion())
          console.log(sdk?.getEtsComponentReleaseType())
        }
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### isDebugLineEnable

isDebugLineEnable: () => Boolean

Specifies whether to enable [debugLine](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-debug-configurations#section21619254511).

**Since**: Hvigor 6.22.2

**Returns**

| Type | Description |
| --- | --- |
| Boolean | Whether to enable debugLine. |

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor } from '@ohos/hvigor';
import { appTasks, OhosAppContext } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    const isDebugLineEnable = appContext.isDebugLineEnable();
    console.log(isDebugLineEnable)
  }
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getAllModuleNameHash

getAllModuleNameHash: () => string

Concatenates the project name and all module names, then calculates the hash value.

**Since**: Hvigor 6.22.2

**Returns**

| Type | Description |
| --- | --- |
| string | Hash value of the concatenated project name and all module names. |

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor } from '@ohos/hvigor';
import { appTasks, OhosAppContext } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    const allModuleNameHash = appContext.getAllModuleNameHash();
    console.log(allModuleNameHash)
  }
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getFastBuildApp

getFastBuildApp: () => boolean

Obtains the value of the **fastBuildApp** field in the project-level **build-profile.json5** file.

**Since**: Hvigor 6.22.2

**Returns**

| Type | Description |
| --- | --- |
| boolean | Value of the **fastBuildApp** field in the project-level **build-profile.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor } from '@ohos/hvigor';
import { appTasks, OhosAppContext } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    const fastBuildApp = appContext.getFastBuildApp();
    console.log(fastBuildApp)
  }
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getAppWithSignedPkg

getAppWithSignedPkg: () => boolean

Obtains the value of the **appWithSignedPkg** field in the project-level **build-profile.json5** file.

**Since**: Hvigor 6.22.2

**Returns**

| Type | Description |
| --- | --- |
| boolean | Value of the **appWithSignedPkg** field in the project-level **build-profile.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { hvigor } from '@ohos/hvigor';
import { appTasks, OhosAppContext } from '@ohos/hvigor-ohos-plugin';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

hvigor.nodesEvaluated(() => {
  const appContext = hvigor.getRootNode().getContext(OhosPluginId.OHOS_APP_PLUGIN) as OhosAppContext;
  if (appContext) {
    const appWithSignedPkg = appContext.getAppWithSignedPkg();
    console.log(appWithSignedPkg)
  }
});

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### OhosHapContext

Represents the context API provided by the HAP module plugin. To obtain this API in the hvigor node of a HAP module, call **getContext()** to pass **OhosPluginId.OHOS_HAP_PLUGIN**. The API mainly contains the module and target information of the HAP module.

#### Modules to Import

```
import { OhosHapContext } from '@ohos/hvigor-ohos-plugin';
```

#### getModuleName

getModuleName: () => string

Obtains the module name.

**Returns**

| Type | Description |
| --- | --- |
| String | Module name. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const moduleName = hapContext?.getModuleName();
    console.log(`Module Name: ${moduleName}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getModulePath

getModulePath: () => string

Obtains the module path.

**Returns**

| Type | Description |
| --- | --- |
| String | Module path. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const modulePath = hapContext?.getModulePath();
    console.log(`Module Path: ${modulePath}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getModuleType

getModuleType: () => string

Obtains the module type. The return value is obtained from the **type** field in the **module.json5** configuration file.

**Returns**

| Type | Description |
| --- | --- |
| String | Module type. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const moduleType = hapContext?.getModuleType();
    console.log(`Module Type: ${moduleType}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildProductRootPath

getBuildProductRootPath: () => string

Obtains the module's build root path for the current product.

**Returns**

| Type | Description |
| --- | --- |
| String | Module's build root path for the current product. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const buildProductRootPath = hapContext?.getBuildProductRootPath();
    console.log(`Build Product Root Path: ${buildProductRootPath}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### targets

targets: (callback: (target: Target) => void) => void

Represents the callback method for the target objects to be built.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | (target: [Target](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section12392182963714)) => void | Yes | Callback method. The passed parameter is of the **Target** type, and the return value is a void function. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId, Target } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    hapContext?.targets((target: Target) => {
      // Processing logic for each target
      const targetName = target.getTargetName();
      console.log(`Target Name: ${targetName}`);
    });
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildMode

getBuildMode: () => string

Obtains the build mode (**BuildMode**) specified by the current build.

**Since**: Hvigor 5.18.4

**Returns**

| Type | Description |
| --- | --- |
| String | **BuildMode** specified by the current build. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const buildMode = hapContext?.getBuildMode();
    console.log(`Build Mode: ${buildMode}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getModuleJsonOpt

getModuleJsonOpt: () => ModuleJson.ModuleOptObj

Obtains the object from the **module.json5** file of the current module.

**Returns**

| Type | Description |
| --- | --- |
| [ModuleJson.ModuleOptObj](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) | Object obtained from the **module.json5** file of the current module. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const moduleJsonOpt = hapContext?.getModuleJsonOpt();
    console.log(`Module Json Opt: ${JSON.stringify(moduleJsonOpt)}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setModuleJsonOpt

setModuleJsonOpt: (moduleJsonOpt: ModuleJson.ModuleOptObj) => void

Sets the object in the **module.json5** file of the current module.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| moduleJsonOpt | [ModuleJson.ModuleOptObj](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) | Yes | Object to set. |

The **setModuleJsonOpt** API performs schema validation; if the passed object does not conform to the validation rules, an exception will be thrown.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
        const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext; // This takes effect only for HAP modules. Use the corresponding APIs for HSP and HAR modules.
    const moduleJsonOpt = hapContext?.getModuleJsonOpt();
    moduleJsonOpt.module.deviceTypes = ["phone", "tablet"]; // Modify the deviceTypes field in the module.json5 file.
    hapContext?.setModuleJsonOpt(moduleJsonOpt); // Update module.json5.
    console.log(`Module Json Opt: ${JSON.stringify(moduleJsonOpt)}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getBuildProfileOpt

getBuildProfileOpt: () => ModuleBuildProfile.ModuleBuildOpt

Obtains the object from the **build-profile.json5** file of the current module.

**Returns**

| Type | Description |
| --- | --- |
| [ModuleBuildProfile.ModuleBuildOpt](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile) | Object obtained from the **build-profile.json5** file of the current module. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const buildProfileOpt = hapContext?.getBuildProfileOpt();
    console.log(`Build Profile Opt: ${JSON.stringify(buildProfileOpt)}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setBuildProfileOpt

setBuildProfileOpt: (buildProfileOpt: ModuleBuildProfile.ModuleBuildOpt) => void

Sets the object in the **build-profile.json5** file of the current module.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buildProfileOpt | [ModuleBuildProfile.ModuleBuildOpt](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile) | Yes | Object to set. |

The **setBuildProfileOpt** API performs schema validation; if the passed object does not conform to the validation rules, an exception will be thrown.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    const buildProfileOpt = hapContext?.getBuildProfileOpt();
        // Modify buildProfileOpt.
    buildProfileOpt?.targets?.push({
      "name": "default1",
    })
    hapContext?.setBuildProfileOpt(buildProfileOpt); // Update buildProfileOpt.
    console.log(`Build Profile Opt: ${JSON.stringify(buildProfileOpt)}`);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getVersion

getVersion: () => string

Obtains the version number configured in the **oh-package.json5** file.

**Returns**

| Type | Description |
| --- | --- |
| String | Version number configured in the **oh-package.json5** file. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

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
        currentNode.subNodes((node: HvigorNode) => {
                    // Obtain the context of the HAP module.
                    // For HARs or HSPs, use OHOS_HAR_PLUGIN/OHOS_HSP_PLUGIN.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return;
          }
          const moduleVersion = hapNodeContext.getVersion();
          console.log(moduleVersion);
        });
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### setVersion

setVersion: (version: string) => void

Sets the version number in the **oh-package.json5** file.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| version | String | Yes | Version to set. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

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
        currentNode.subNodes((node: HvigorNode) => {
                    // Obtain the context of the HAP module.
                    // For HARs or HSPs, use OHOS_HAR_PLUGIN/OHOS_HSP_PLUGIN.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return;
          }
          hapNodeContext.setVersion('2.0.0');
          const moduleVersion = hapNodeContext.getVersion();
          console.log(moduleVersion);
        });
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmDependencyInfo

getOhpmDependencyInfo: () => Record<string, OhpmDependencyInfo>

Obtains the dependency information of a module, including the HARs and HSPs in **dependencies** and **dynamicDependencies**.

If this API is called before the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase, the obtained dependency information is inaccurate, and an error may be reported when the dependency information is used later. You are advised to use the [getOhpmDependencyInfoV2()](#section1135681818322) API instead.

**Since**: Hvigor 5.0.0

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | Dependency information of the module. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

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
        currentNode.subNodes((node: HvigorNode) => {
          // Obtain the context of the HAP module.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return;
          }
          const ohpmInfo = hapNodeContext.getOhpmDependencyInfo();
          console.log(ohpmInfo)
        });
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmDependencyInfoV2

getOhpmDependencyInfoV2: () => Record<string, OhpmDependencyInfo>

Obtains the dependency information of a module, including the HARs and HSPs in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.2

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | Dependency information of the module. |

This API can be called to obtain dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(async () => {
        currentNode.subNodes((node: HvigorNode) => {
          // Obtain the context of the HAP module.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return;
          }
          const ohpmInfo = hapNodeContext.getOhpmDependencyInfoV2();
          console.log(ohpmInfo)
        });
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getAllDependencyInfo

getAllDependencyInfo: () => Record<string, OhpmDependencyInfo>

Obtains all dependency information of a module, including HARs, HSPs, .so files, and npm packages in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.1

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | All dependency information of the module. |

This API can be called to obtain complete dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

Example

```
// Project-level hvigorfile.ts file
import { appTasks } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(async () => {
        currentNode.subNodes((node) => {
            // Obtain the context of the HAP module.
            const nodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN);
            if (!nodeContext) {
              return;
            }
            const allDependencyInfo = nodeContext.getAllDependencyInfo();
            console.log(allDependencyInfo);
          })
        }
      )
    }
  };
}

export default {
  system: appTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins: [customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmRemoteHspDependencyInfo

getOhpmRemoteHspDependencyInfo: (isSigned: boolean | undefined) => Record<string, OhpmDependencyInfo>

Obtains the HSP dependency information of a module, including the HSP dependencies in **dependencies** and **dynamicDependencies**.

If this API is called before the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase, the obtained dependency information is inaccurate, and an error may be reported when the dependency information is used later. You are advised to use the [getOhpmRemoteHspDependencyInfoV2()](#section648452110518) API instead.

**Since**: Hvigor 5.6.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isSigned | boolean \| undefined | No | Whether to obtain the paths of the signed HSPs. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | HSP dependency information of the module. |

Example

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';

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
        currentNode.subNodes((node: HvigorNode) => {
          // Obtain the context of the HAP module.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          hapNodeContext?.targets((target: Target) => {
            const targetName = target.getTargetName();
            node.registerTask({
                // Task name.
              name: `${targetName}@getRemoteHspInfo`,
                // Function that defines the task logic.
              run() {
                                // Obtain the information about the unsigned remote HSPs.
                const remoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfo(false);
                console.log(remoteHspInfo);
                                // Obtain the information about the signed remote HSPs.
                const signedRemoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfo(true);
                console.log(signedRemoteHspInfo);
              },
                // Configure the previous task that this task depends on.
              dependencies: [`${targetName}@PackageHap`],
              // Configure subsequent tasks that depend on this task.
              postDependencies: ['assembleHap']
            });
          });
        });
      });
    }
  };
}

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getOhpmRemoteHspDependencyInfoV2

getOhpmRemoteHspDependencyInfoV2: (isSigned: boolean | undefined) => Record<string, OhpmDependencyInfo>

Obtains the HSP dependency information of a module, including the HSP dependencies in **dependencies** and **dynamicDependencies**.

**Since**: Hvigor 6.26.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isSigned | boolean \| undefined | No | Whether to obtain the paths of the signed HSPs. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| Record<string, [OhpmDependencyInfo](#section5282354105510)> | HSP dependency information of the module. |

This API can be called to obtain dependency information only after the [taskGraphResolved](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section746253616316) phase is complete. Otherwise, an error is reported.

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, Target } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId } from '@ohos/hvigor-ohos-plugin';
// Implement a custom plugin.
export function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    async apply(currentNode: HvigorNode): Promise<void> {
      hvigor.taskGraphResolved(async () => {
        currentNode.subNodes((node: HvigorNode) => {
          // Obtain the context of the HAP module.
          const hapNodeContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
          if (!hapNodeContext) {
            return
          }
          // Obtain the information about the unsigned remote HSPs.
          const remoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfoV2(false);
          console.log(remoteHspInfo);
          // Obtain the information about the signed remote HSPs.
          const signedRemoteHspInfo = hapNodeContext.getOhpmRemoteHspDependencyInfoV2(true);
          console.log(signedRemoteHspInfo);
        });
      });
    }
  };
}
export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[customPlugin()]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getDependenciesOpt

Works in the same way as [getDependenciesOpt()](#section1085223315215) in **OhosAppContext**.

#### setDependenciesOpt

Works in the same way as [setDependenciesOpt()](#section18789410129) in **OhosAppContext**.

#### getDevDependenciesOpt

Works in the same way as [getDevDependenciesOpt()](#section192992531393) in **OhosAppContext**.

#### setDevDependenciesOpt

Works in the same way as [setDevDependenciesOpt()](#section8534132541914) in **OhosAppContext**.

#### getDynamicDependenciesOpt

Works in the same way as [getDynamicDependenciesOpt()](#section3891011201117) in **OhosAppContext**.

#### setDynamicDependenciesOpt

Works in the same way as [setDynamicDependenciesOpt()](#section2756613192210) in **OhosAppContext**.

#### transformAbc

transformAbc: (fn: (abcPath: string, config: { isArkGuardEnabled: boolean }) => void | Promise<void>, targetName?: string) => void

Registers a callback that is executed after the .abc file is generated.

**Since**: Hvigor 6.23.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fn | (abcPath: string, config: { isArkGuardEnabled: boolean }) => void \| Promise<void> | Yes | Callback executed after the .abc file is generated. Parameters of the callback function: **abcPath**: absolute path of the .abc file. **config**: module configuration. Currently, only **isArkGuardEnabled** can be used to check whether source code obfuscation is enabled. |
| targetName | String | No | Target for which the callback takes effect. If this parameter is not set, the callback takes effect for all targets. |

Example

```
// Module-level hvigorfile.ts file
import { hapTasks } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { OhosPluginId, OhosHapContext, Target } from "@ohos/hvigor-ohos-plugin";

// Custom Hvigor plugin
function customPlugin(): HvigorPlugin {
  return {
    pluginId: 'customPlugin',
    apply(node: HvigorNode) {
      hvigor.nodesEvaluated(() => {
        // Obtain the module context.
        const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
        if (!hapContext) {
          return;
        }

        // Define the callback of TransformAbc.
        const callback = async (abcPath, config) => {
          console.log("abcPath", abcPath, "config", config);
        };

        // Scenario 1: Register a callback for all targets without specifying targetName.
        hapContext.transformAbc(callback);

        // Scenario 2: Traverse all targets supported by the module and register the callback for a specified target.
        hapContext.targets((target: Target) => {
          if (target.getTargetName() === 'default') {
            hapContext.transformAbc(callback, target.getTargetName());
          }
        });
      });
    }
  }
}

export default {
  system: hapTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins: [customPlugin()]       /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### loadCompilePlugin

loadCompilePlugin: (path: string) => void

Loads the user-defined Rollup plugin.

**Since**: Hvigor 5.8.9

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Path to the Rollup plugin. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    if (!hapContext) {
      return
    }
    // compilePlugin.ts is a custom Rollup plugin. Replace it with the actual plugin path.
    hapContext?.loadCompilePlugin('../compilePlugin.ts');
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

Create a **compilePlugin.ts** file in the same directory as the project-level **hvigorfile.ts** file.

```
// compilePlugin.ts
function customPlugin() {
  return {
    name: 'customPlugin',
    buildStart() {
      console.log('buildStart');
    }
  }
}

export default customPlugin();
```

#### getTargetArtifactNames

getTargetArtifactNames: () => Map<string, string>

Obtains the custom product name, that is, the value of **artifactName** under **targets** in the module-level **build-profile.json5** file. If **artifactName** is not configured, an empty map is returned.

**Since**: Hvigor 6.22.2

**Returns**

| Type | Description |
| --- | --- |
| Map<string, string> | Mapping of targets to their corresponding **artifactName** values. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    if (!hapContext) {
      return
    }
    const targetArtifactNames = hapContext?.getTargetArtifactNames();
    for (const [key, value] of targetArtifactNames) {
      console.log(`${key}: ${value}`);
    }
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### getTargetArtifactName

getTargetArtifactName: (targetName: string) => string | undefined

Obtains the product name of a specified target, that is, the value of **artifactName** under **targets** in the module-level **build-profile.json5** file. If **artifactName** is not configured, **undefined** is returned.

**Since**: Hvigor 6.22.2

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| targetName | string | Yes | Specified target of the module. |

**Returns**

| Type | Description |
| --- | --- |
| string \| undefined | Product name of the specified target. If the product does not exist, **undefined** is returned. |

**Example**

```
// Project-level hvigorfile.ts file
import { appTasks, OhosHapContext, OhosPluginId } from '@ohos/hvigor-ohos-plugin';
import { hvigor, HvigorNode } from '@ohos/hvigor';

hvigor.nodesEvaluated(() => {
  const rootNode = hvigor.getRootNode();
  rootNode.subNodes((node: HvigorNode) => {
        // Obtain all child nodes.
    const hapContext = node.getContext(OhosPluginId.OHOS_HAP_PLUGIN) as OhosHapContext;
    if (!hapContext) {
      return
    }
    const targetArtifactName = hapContext?.getTargetArtifactName('default');
    console.log(targetArtifactName);
  });
})

export default {
  system: appTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
  plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
```

#### OhosHspContext

Represents the HSP module context, which is consistent with **OhosHapContext**.

#### OhosHarContext

Represents the HAR module context, which is consistent with **OhosHapContext**.

#### OhpmDependencyInfo

Represents the dependency information configured in the project. You can obtain this object by calling [getOhpmDependencyInfo()](#section19083223370) or [getAllDependencyInfo()](#section11559101173916).

| Member | Type | Read-Only | Description | Available Since |
| --- | --- | --- | --- | --- |
| name | String | No | Name of the dependency. | Hvigor 5.0.0 |
| version | String | No | Version of the dependency. | Hvigor 5.0.0 |
| dependencies | Record<string, string> | No | Name and path of the sub-dependency. For example, if A depends on B, B is the sub-dependency of A. | Hvigor 5.0.0 |
| packagePath | String | No | Path to the dependency. | Hvigor 5.0.0 |
| remoteHspPath | String | No | Path to the unsigned remote HSP. If the path does not exist, this member is not returned. | Hvigor 5.6.2 |
| signedRemoteHspPath | String | No | Path to the signed remote HSP. If the path does not exist, this member is not returned. | Hvigor 5.6.2 |
| dependencyType | String | No | Dependency type, which can be **har**, **hsp**, **so**, or **other**. | Hvigor 6.26.1 |
