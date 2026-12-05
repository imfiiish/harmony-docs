---
title: "Build System Lifecycle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle
fileName: ide-hvigor-life-cycle
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Overview"
updated: "2026-12-03 06:50:36"
---
# Build System Lifecycle

This topic provides a brief overview of the structure and lifecycle of the Hvigor compilation and build system. It starts with the definition of project structure in Hvigor, followed by an explanation of the task, and finally discusses the build lifecycle of Hvigor and how it works with **hvigor-ohos-plugin** to complete the automated compilation and build process.

#### Project Structure Definition

Hvigor parses the project into a two-level tree structure, where the project itself is the root node, and each module within the project is represented as a leaf node. In this structure, modules are not allowed to contain other modules. In Hvigor, both projects and modules are collectively referred to as nodes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/wkv-XXWsSfehGJF44txf6g/en-us_image_0000002792862900.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=82B52D8180DC9006E17EA5E8E62D2916D152252641F61380A5671B2A1CCE24CD)

During the [initialization phase](#section19246144681710) of the build, a tree structure representing the project structure is constructed using configurations from the [hvigorconfig.ts](#section810245135914) file and the project-level **build-profile.json5** file, both of which can be used to [configure multiple modules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-multi-module#section99251918477).

#### Hvigor Script Files

During the build [lifecycle](#section8207184919159), Hvigor uses two script files to complete the registration of plug-ins, tasks, and lifecycle hooks:

- hvigorconfig.ts: This file is unique to the project and only exists in the root directory. It is not a required build file and does not exist by default, but you can create it if needed. This file is parsed and executed early in the Hvigor lifecycle and can be used to manipulate certain data at the very beginning of the hvigor lifecycle.
- hvigorfile.ts: This file is present in every node and is a required file for the build. In this file, you can register plugins, tasks, and lifecycle hooks, among other operations.

#### Tasks and Task Dependency Graph

Hvigor automates project builds based on tasks, which outline the steps required to build the project. Tasks can perform a variety of operations, such as source code compilation, packaging, or signing. The execution logic for each task is provided by a plug-in, which can be the default task logic provided by [hvigor-ohos-plugin](#section199818016213) or a custom logic created by you.

It is important to note that tasks have dependencies. Before executing any task, Hvigor constructs a task dependency graph, where all tasks form a directed acyclic graph (DAG). In the following example diagram, task dependencies are represented by arrows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/N33bbbqdQ5OXA1Qp1VIG-g/en-us_image_0000002821822811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0469FE8C9975C315389AC498A8FDA47DDE367DBE34F35CE46A313EB988A7BD3D)

Both hvigor-ohos-plugin and the build scripts in the **hvigorfile.ts** file affect the task dependency graph through the task dependency mechanism.

#### hvigor-ohos-plugin

hvigor-ohos-plugin is the default build plugin that provides service logic support for task completion, such as HAP, HAR, and HSP packaging services for Hvigor. The execution logic of each task is provided by different plugins in the module.

#### Relationship Between Hvigor and hvigor-ohos-plugin

As mentioned in [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor), Hvigor provides task registration, orchestration, and configuration management as part of its task management mechanism. It controls the execution process of tasks, but does not include the specific service logic of each task. The specific logic is provided by hvigor-ohos-plugin.

The following figure shows the relationship between Hvigor and hvigor-ohos-plugin. Hvigor accepts task registration, orchestrates the task execution sequence, and calls the plugins in hvigor-ohos-plugin in sequence to execute tasks. If you have customized and registered a task logic plugin, Hvigor will also call your customized plugin to complete the build process.

During the build, hvigor-ohos-plugin registers the task with Hvigor, and Hvigor calls the corresponding plugins according to the [task dependency graph](#section194191858161220) to perform the respective tasks. After completing compilation, packaging, signing, and other tasks, Hvigor finishes the build.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/BUzgloB-RUiLu4xC6-3zuw/en-us_image_0000002793022864.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=803188F227AD9C9D3F9B9AFF0AAF02E28DE5EB5D2B8962EFC2F3E89B9EBE267C)

#### Hvigor Lifecycle

The Hvigor lifecycle illustrates the complete build process, which include three sequential phases: initialization, configuration, and execution.

#### Initialization

This phase aims to initialize the build parameters of the project and construct a tree-shaped data model of the project structure, where each node is an [HvigorNode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api#section14832104719474) object.

1. Based on the command parameters and the configuration in the hvigor-config.json5 file, set the Hvigor build parameters and construct the hvigor and hvigorConfig objects.
  - The hvigor object persists throughout the entire build lifecycle, from creation until the build is completed.
  - The hvigorConfig object represents the project structure in hvigor, serving as a simple configuration object for adding or removing nodes and storing node descriptors (NodeDescriptor instances).
2. Using the build-profile.json5 file in the project's root directory, create a rootNodeDescriptor instance, and initialize the NodeDescriptor instances of all modules in the project through the modules field.
3. Execute the hvigorconfig.ts file in the project's root directory, where you can use the related APIs of Hvigor to register hooks for the lifecycle or perform other processing at the start of the build.
4. Construct the HvigorNode instance for each node based on the node descriptors.

#### Configuration

This phase aims to load plug-ins, tasks, and DAGs into the nodes after they have been fully loaded.

1. Execute the hvigorfile.ts file in each node, add plugins to each node (register tasks to Hvigor), execute the apply method of the plugin, and set up plugin contexts.
2. Based on the plugins and tasks loaded in the previous step, construct the DAG according to their execution dependencies.

#### Execution

- Execute selected tasks.
- The dependency between tasks determines the order of task execution.
- Tasks can be executed concurrently.

#### Lifecycle and Hooks

Throughout the Hvigor lifecycle, the following multiple hooks are available for you to use, facilitating the invocation of certain logic at the appropriate times.

In the figure below, all the green-marked frames represent available hooks. For details about how to use each hook, see [Basic Build Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-api).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/22bGX4YFSKqz_PI5hpdNgQ/en-us_image_0000002821742803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FE8E3891ED4166AC0C157A4CA94174009967A4C37F19DBFED18DF0AD37D7619)
