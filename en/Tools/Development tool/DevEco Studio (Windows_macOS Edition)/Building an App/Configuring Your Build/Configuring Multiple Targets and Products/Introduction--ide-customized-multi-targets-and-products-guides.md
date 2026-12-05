---
title: "Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-guides
fileName: ide-customized-multi-targets-and-products-guides
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build > Configuring Multiple Targets and Products"
updated: "2026-12-03 06:51:17"
---
# Introduction

In real-world cases, you may often need to build multiple editions of your app – standard edition, premium edition, locale edition, international edition, and the like – to cater for different audiences, deployment environments, runtime environments, and more. DevEco Studio offers a great way to achieve this: multi-product and multi-target. With a small amount of targeted configuration, you can effortlessly reuse your existing source code and resource files to build multiple editions of an app.

Before setting out to customize multi-product and multi-target builds, you may want to familiarize yourself with the concepts of **target** and **product**.

- Each module in a project, be it of the entry or feature type, is built into a HAP, which can independently run on a device. To allow a module to come in different HAPs for different use cases, the concept of target is introduced. A target is mapped to a HAP. With multiple targets defined, a module can be built into multiple HAPs, varying in functionality and resources.
- A HarmonyOS project is built into an App Pack, which can be used to release the app/atomic service to AppGallery. To allow a project to come in different App Packs for different release purposes, product is introduced. A product is mapped to an App Pack. With multiple products defined, a project can be built into multiple App Packs, each of which caters to specific settings and service needs.

For more information, see [Building Multi-target Products](https://developer.huawei.com/consumer/en/doc/doccenter-engineering-tools/bpta-multi-target).

#### Customizing Multi-Target Builds

You can define targets for an entry or feature module in the module's **build-profile.json5** file, differentiating these targets by the following factors: HAP name, device type (**deviceType**), source code set (**source**), resource (**resource**), **buildOption** configuration (such as .so dependencies of C++, obfuscation configurations, ABI types, and **cppFlags**), and distribution rules (**distributionFilter**).

**Defining targets**

First things first: Plan names for your targets, each of which is mapped to a HAP. The following example is a module-level **build-profile.json5** file for an ArkTS project of the stage model. It defines targets for a free edition and a paid edition.

```
{ 
  "apiType": 'stageMode', 
  "buildOption": {   
  }, 
  "targets": [  // Define different targets.
    { 
      "name": "default",  // Default target name.
    }, 
    { 
      "name": "free",  // Name of the target for a free edition.
    }, 
    { 
      "name": "pay",  // Name of the target for a paid edition.
    } 
  ] 
}
```

In the previous example of target configuration, three HAPs will be generated: **default**, **free**, and **pay**.

#### Defining HAP Names for Products

You can specify a product name for each target.

```
{ 
  "apiType": "stageMode", 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default", 
      "output": { 
        "artifactName": "customizedTargetOutputName-1.0.0"  // The product name is customizedTargetOutputName-1.0.0.
      } 
    }, 
    { 
      "name": "free", 
      "output": { 
        "artifactName": "customizedTargetOutputName1-1.0.0"  // The product name is customizedTargetOutputName1-1.0.0.
      } 
    }, 
    { 
      "name": "pay", 
      "output": { 
        "artifactName": "customizedTargetOutputName2-1.0.0"  // The product name is customizedTargetOutputName2-1.0.0.
      } 
    } 
  ] 
}
```

If a signature has been configured, the HAP name of a target is the customized product name. Otherwise, it is the customized product name appended with "unsigned."

#### Defining Device Types for Targets

You can define the **deviceType** field for a target to specify the supported device types. If this field is not defined, the target supports all device types defined in **module.json5** (stage model) or **config.json** (FA model) by default.

The device types specified for a target can be some or all of those defined in **module.json5** or **config.json**. For example, in the preceding three defined targets, the **default** target supports all device types, and the **free** and **pay** targets support only phone devices.

```
{ 
  "apiType": 'stageMode', 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default",  // deviceType is not defined. In this case, the target supports all device types defined in config.json or module.json5.

    }, 
    { 
      "name": "free", 
      "config": { 
        "deviceType": [  // The free target supports only phone devices.
          "phone" 
        ] 
      } 
    }, 
    { 
      "name": "pay", 
      "config": { 
        "deviceType": [  // The pay target supports only phone devices.
          "phone" 
        ] 
      } 
    } 
  ] 
}
```

#### Defining Distribution Rules for Targets

When **distributionFilter** is not defined for a target, the distribution rules configured through [distributionFilter](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#distributionfilter) or **distroFilter** of the module apply.

If multiple targets support the same device types, you must define the **distributionFilter** field for these targets separately.

For a FA project, the field concerned is **distroFilter**.

```
{ 
  "apiType": "stageMode", 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default", 

    }, 
    { 
      "name": "free", 
      "config": { 
        "distributionFilter": {  // For details, see the distributionFilter field.
          "screenShape": { // Screen shape
            "policy": "include", 
            "value": ["circle"] 
          } 
        } 
      } 
    }, 
    { 
      "name": "pay", 
      "config": { 
        "distributionFilter": { 
          "screenShape": { 
            "policy": "include", 
            "value": ["rect"] 
          } 
        } 
      } 
    } 
  ] 
}
```

#### Defining Subpackages for Targets

To speed up the initial load of your atomic service, you can define the **preloads** field. If this field is not defined, the configuration in the **module.json5** file is applied.

```
{ 
  "apiType": 'stageMode', 
  "showInServiceCenter": true, 
  "buildOption": { 
  }, 
  "targets": [   
    { 
      "name": "default",   
    },
    { 
      "name": "free",   
    },
    { 
      "name": "pay",   
      "config": { 
        "atomicService": { 
          "preloads": [  // Specify the module to preload.
            { 
              "moduleName": "preloadSharedLibrary"
            } 
          ] 
        } 
      } 
    } 
  ] 
}
```

#### Defining Source Code Files for Targets: pages

Depending on the API model, you can set source code files for pages: pages in the **pages** directory for the stage model and pages in the ability directories for the FA model.

- In this example, the Index.ets, Page1.ets, and Page2.ets files are defined in the module-level pages directory for a project in the stage model. The default target uses Index.ets file as the source code file, the free target uses Index.ets and Page1.ets, and the pay target uses Index.ets and Page2.ets. The sample code is as follows:
  ```
  { 
     "apiType": 'stageMode', 
     "buildOption": { 
     }, 
     "targets": [ 
       { 
         "name": "default", 
         "source": {  // Specify the source code files for the pages of the default target in the stage model.
           "pages": [ 
             "pages/Index" 
           ] 
         } 
       }, 
       { 
         "name": "free", 
         "config": { 
           "deviceType": [ 
             "phone" 
           ] 
         }, 
         "source": {  // Specify the source code files for the pages of the free target in the stage model.
           "pages": [ 
             "pages/Index", 
             "pages/Page1" 
           ] 
         } 
       }, 
       { 
         "name": "pay", 
         "config": { 
           "deviceType": [ 
             "phone" 
           ] 
         }, 
         "source": {  // Specify the source code files for the pages of the pay target in the stage model.
           "pages": [ 
             "pages/Index", 
             "pages/Page2" 
           ] 
         } 
       } 
     ] 
   }
  ```

- In this example, the Index.ets, Page1.ets, and Page2.ets files are defined in the module-level MainAbility directory for a project in the FA model. The default target uses Index.ets file as the source code file, the free target uses Index.ets and Page1.ets, and the pay target uses Index.ets and Page2.ets. The sample code is as follows:
  ```
  { 
     "apiType": 'faMode', 
     "buildOption": { 
     }, 
     "targets": [ 
       { 
         "name": "default", 
         "source": {  // Specify the source code files for the pages of the default target in the FA model.
           "abilities": [ 
             { 
               "name": ".MainAbility", 
               "pages": [ 
                 "pages/index" 
               ] 
             } 
           ], 
         } 
       }, 
       { 
         "name": "free", 
         "config": { 
           "deviceType": [ 
             "phone" 
           ] 
         }, 
         "source": {  // Specify the source code files for the pages of the free target in the FA model.
           "abilities": [ 
             { 
               "name": ".MainAbility", 
               "pages": [ 
                 "pages/index", 
                 "pages/page1" 
               ] 
             } 
           ], 
         } 
       }, 
       { 
         "name": "pay", 
         "config": { 
           "deviceType": [ 
             "phone" 
           ] 
         }, 
         "source": {  // Specify the source code files for the pages of the pay target in the FA model.
           "abilities": [ 
             { 
               "name": ".MainAbility", 
               "pages": [ 
                 "pages/index", 
                 "pages/page2" 
               ] 
             } 
           ], 
         } 
       } 
     ] 
   }
  ```

#### Defining Source Code Files for Targets: sourceRoots

Within the main code space (**src/main**) of a module, the public code you have written is hosted. If you need to implement differentiated logic between different targets, you can use differentiated code spaces (**sourceRoots**). With the capability of differentiated code spaces, it is possible to compile corresponding code for different targets into the final product without changing the code in the main code space.

**Concepts**

- packageName: name in the current module's oh-package.json5 file.
- sourceRoots: <defaultSourceRoot> | <targetSourceRoot>, where <defaultSourceRoot> is src/main, and <targetSourceRoot> can be customized. In terms of addressing priority, <targetSourceRoot> takes precedence over <defaultSourceRoot>.
- sourcePath: code directory in sourceRoots.
- sourceFileName: name of the .ets file in the code directory.

For example, consider the following project directory structure:

```
entry
|--src
|----main
|------ets
|--------code
|----------test.ets
|----target
|------util
|--------util.ets
```

- packageName is entry.
- sourceRoots is src/main and src/target.
- sourcePath is ets/code and util.
- sourceFileName is test.ets and util.ets.

**Constraints**

1. import xxx from '<packageName>/sourcePath/sourceFileName': By using the packageName approach and omitting sourceRoots, differentiated builds for different targets can be achieved.
2. sourceRoots can only be configured to immediate subdirectories under src, such as src/main. Multi-level subdirectories are not supported.
3. HAPs, HSPs, and HARs are supported. (Note: For HAR modules with file or folder name obfuscation enabled, you need to use -keep-file-name to specify sourceRoots, sourcePath, and sourceFileName to prevent the corresponding file and folder names from being obfuscated.)
4. Cross-module references are not supported.
5. Dynamic imports are not supported.

**Priority for Selecting Module Targets During Compilation**

During the compilation of a module, the **sourceRoots** used by the module is determined by the target used. The priority for selecting a target during the module compilation is as follows: target explicitly specified using commands > target referenced by the direct dependency > default.

For example, consider the following dependency chain:

hap -> hsp -> har (the arrow "->" indicates dependency)

Both **hap** and **hsp** have three targets: **default**, **custom**, and **static**, while **har** has two targets: **default** and **static**.

- With the hvigorw -p module=hap@custom assembleHap command, the target specified for hap is custom. Therefore, the targets for the three modules during compilation are as follows:
  **hap**: **custom**, which is explicitly specified using commands.
  **hsp**: **custom**, which is not explicitly specified using commands and is determined based on the direct dependency, **hap**. Since the target for **hap** is **custom** and **hsp** has this target, **custom** is used for **hsp**.
  **har**: **default**, which is not explicitly specified using commands and is determined based on the direct dependency, **hsp**. Since the target for **hap** but **har** does not have this target, **default** is used for **hsp**.

- With the hvigorw -p module=hap@custom,hsp@static assembleHap assembleHsp command, the target specified for hap and hsp is custom and static, respectively. Therefore, the targets for the three modules during compilation are as follows:
  **hap**: **custom**, which is explicitly specified using commands.
  **hsp**: **static**, which is explicitly specified using commands.
  **har**: **static**, which is not explicitly specified using commands and is determined based on the direct dependency, **hsp**. Since the target for **hsp** is **static** and **har** has this target, **static** is used for **har**.
- On the basis of the current dependency relationship, add the dependency: hap -> har. Execute the hvigorw -p module=hap@custom,hsp@static assembleHap assembleHsp command. Since har does not explicitly specify a target and has two direct dependents, hap and hsp, with different targets (custom and static, respectively), only one of the targets can be selected for har during compilation. In this scenario, it is recommended that you explicitly specify the target for the module to be compiled, for example, hvigorw -p module=hap@custom,hsp@static,har@static assembleHap assembleHsp assembleHar.

**Example**

1. Add **sourceRoots** to the **build-profile.json5** of the **entry** module:

```
{
  "apiType": "stageMode",
  "buildOption": {},
  "targets": [ 
    { 
      "name": "default", 
      "source": { 
The "sourceRoots": ["./src/default"] // Configure the differentiated code space for the default target.
      } 
    }, 
    { 
      "name": "custom", 
      "source": { 
        "sourceRoots": ["./src/custom"] // Configure the differentiated code space for the custom target.
      } 
    } 
  ]
}
```

2. Add **default/Test.ets** and **custom/Test.ets** under the **src** directory. The new module directory structure is as follows:

```
entry
  |--src
    |--main
      |--ets
        |--pages
          |--Index.ets
    |--default
      |--Test.ets  // Added
    |--custom
      |--Test.ets  // Added
```

3. Write code in **default/Test.ets**:

```
export const getName = () => "default"
```

4. Write code in **custom/Test.ets**:

```
export const getName = () => "custom"
```

5. Modify the code in **src/main/ets/pages/Index.ets**:

```
import { getName } from 'entry/Test'; // entry is the value of the name field in the module-level oh-package.json5 file
@Entry
@Component
struct Index { 
  @State message: string = getName(); 
  build() { 
    RelativeContainer() { 
      Text(this.message) 
    } 
    .height('100%') 
    .width('100%') 
  }
}
```

6. Set **targets** in the project-level **build-profile.json5** file.

```
{
  "app": {
    "products": [
      {
        "name": "default",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
      }
    ],
    "buildModeSet": [
      {
        "name": "debug",
      },
      {
        "name": "release"
      }
    ]
  },
  "modules": [
    {
      "name": "entry",
      "srcPath": "./entry",
      "targets": [
        {
          "name": "default",
          "applyToProducts": [
            "default"
          ]
        },
        {
          "name": "custom",
          "applyToProducts": [
            "default"
          ]
        }
      ]
    }
  ]
}
```

7. After the synchronization is complete, when the target for the **entry** module is set to **default** and you click **Run**, the UI will display **default**. When the target for the **entry** module is set to **custom** and you click **Run**, the UI will display **custom**.

#### Defining Resources for Targets

As different targets may use different resources, you can customize target-specific resource directories. The customizable directories depend on the project type. For an ArkTS project, the customizable directory is **resource** under **main**. For a JS project, the customizable directories are **resource** under **main** and **res** under **Ability**. The following uses an ArkTS project as an example.

```
{ 
  "apiType": 'stageMode', 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default", 
      "source": { 
        "pages": [ 
          "pages/Index" 
        ] 
      }, 
      "resource": {  // Customize the resource directories for the default target.
        "directories": [ 
          "./src/main/resources_default" 
        ] 
      } 
    }, 
    { 
      "name": "free", 
      "config": { 
        "deviceType": [ 
          "phone" 
        ] 
      }, 
      "source": {   
        "pages": [ 
          "pages/Index", 
          "pages/Page1" 
        ] 
      }, 
      "resource": {  // Customize the resource directories for the free target.
        "directories": [ 
          "./src/main/resources_free",
          "./src/main/resources_default"
        ] 
      } 
    }, 
    { 
      "name": "pay", 
      "config": { 
        "deviceType": [ 
          "phone" 
        ] 
      }, 
      "source": {   
        "pages": [ 
          "pages/Index", 
          "pages/Page2" 
        ] 
      }, 
      "resource": {  // Customize the resource directories for the pay target.
        "directories": [ 
          "./src/main/resources_pay",
          "./src/main/resources_default"
        ] 
      } 
    } 
  ] 
}
```

During the compilation and build process, resource files follow the priority order below:

- Resource files in the AppScope directory are merged into the resource directory at the corresponding path in the module. If files with the same name exist in both directories, the resource files from the AppScope directory override those in the module after compilation and packaging.
- If multiple resource directories referenced by a target contain files with the same name, the resources are used based on the sequence in which the directories are configured. For example, in the resource directories (resources_pay and resources_default) of the pay target, if resources with the same name exist, the one in the resources_pay directory is used and packaged to the HAP.

#### Defining the Icon, Label, and Launch Type for a Product

For each target's ability, you can customize the icon, label, and launch type. If they are not defined, the target will adopt the icon and label configured in the **module.json5** file under **module.abilities**, and the launch type will default to **singleton**. The following is an example:

```
{ 
   "apiType": 'stageMode', 
   "buildOption": { 
   }, 
   "targets": [ 
     { 
       "name": "default", 
       "source": {
        "abilities": [
          {
            "name": "EntryAbility",
            "icon":"$media:layered_image",
            "label":"$string:EntryAbility_label",
            "launchType": "singleton"
          }
        ]
      }
     }, 
     { 
       "name": "free", 
       "source": {
        "abilities": [
          {
            "name": "EntryAbility",
            "icon":"$media:layered_image",
            "label":"$string:EntryAbility_label",
            "launchType": "multiton"
          }
        ]
      }
     }
   ] 
 }
```

#### Defining .so File Dependencies for Targets in a C++ Project

In a C++ project, you can customize the .so files on which a target depends. In the following example, a module depends on the **function1.so**, **function2.so**, and **function3.so** files, the **default** target depends on the **function1.so** and **function2.so** files, and the **vip** target depends on **function1.so** and **function3.so** files.

```
{
  "apiType": 'stageMode',
  "buildOption": {
    "externalNativeOptions": {
      "path": "./src/main/cpp/CMakeLists.txt",
      "arguments": [],
      "abiFilters": [
        "arm64-v8a",
        "x86_64"
      ],
      "cppFlags": "",
    }
  },
  "targets": [  // Define different targets.
    {
      "name": "default",
      "config": {
        "buildOption": {
          "nativeLib": {
            "filter": {
              // Pack the function1.so file with the highest priority.
              "pickFirsts": [
                "**/function1.so"
              ],
              // Exclude the function3.so file so it is not packed.
              "excludes": [
                "**/function3.so"
              ],
            // Allow the resource in the .so file with a higher priority to overwrite the .so file with a lower priority when the resources have the same name.
              "enableOverride": true
            }
          }
        }
      }
    },
    {
      "name": "vip",
      "config": {
        "buildOption": {
          "nativeLib": {
            "filter": {
              // Pack the function1.so file with the highest priority.
              "pickFirsts": [
                "**/function1.so"
              ],
            // Exclude the function2.so file so it is not packed.
              "excludes": [
                "**/function2.so"
              ],
            // Allow the resource in the .so file with a higher priority to overwrite the .so file with a lower priority when the resources have the same name.
              "enableOverride": true
            }
          }
        }
      }
    }
  ]
}
```

#### Customizing Multi-Target Builds

You can define targets for a HAR in its **build-profile.json5** file, differentiating these targets by the following factors: device type (**deviceType**), resource (**resource**), **buildOption** configuration (such as .so dependencies of C++, obfuscation configurations, ABI types, and **cppFlags**), and source set (**source**).

In versions earlier than DevEco Studio 6.0.2 Beta1, only the default target is supported when you build a HAR module in DevEco Studio. To specify a different target, use the CLI.

For example, to build a HAR with a custom target named **free**, you can run the following command:

```
hvigorw --mode module -p product=default -p module=library@free -p buildMode=debug assembleHar
```

Since DevEco Studio 6.0.2 Beta1, you can now select the target for a HAR module directly in DevEco Studio. The selected target only takes effect when the HAR package is built independently. If a HAP or an HSP is built, the target of the dependent HAR will be dynamically calculated. For details, see [Understanding Multi-Product Build Targets](#section7121513141619).

#### Defining Device Types for Targets

You can define the **deviceType** field for a target to specify the supported device types. If this field is not defined, the target supports all the device types defined in **module.json5** or **config.json**.

The device types specified for a target can be some or all of those defined in **module.json5** or **config.json**. For example, in the preceding defined targets, the **default** target supports all device types, and the **free** target supports only 2-in-1 devices.

```
{ 
  "apiType": 'stageMode', 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default"  // deviceType is not defined. In this case, the target supports all device types defined in config.json or module.json5.
    }, 
    { 
      "name": "free",
      "config": { 
        "deviceType": [  // The free target supports only 2-in-1 devices.
          "2in1" 
        ] 
      } 
    }
  ] 
}
```

#### Defining .so File Dependencies for Targets in a C++ Project

In a C++ project, you can customize the .so files on which a target depends. In the following example, a module depends on the **function1.so**, **function2.so**, and **function3.so** files, the **default** target depends on the **function1.so** and **function2.so** files, and the **vip** target depends on **function1.so** and **function3.so** files.

```
{
  "apiType": 'stageMode',
  "buildOption": {
    "externalNativeOptions": {
      "path": "./src/main/cpp/CMakeLists.txt",
      "arguments": [],
      "abiFilters": [
        "arm64-v8a",
        "x86_64"
      ],
      "cppFlags": "",
    }
  },
  "targets": [  // Define different targets.
    {
      "name": "default",
      "config": {
        "buildOption": {
          "nativeLib": {
            "filter": {
              // Pack the function1.so file with the highest priority.
              "pickFirsts": [
                "**/function1.so"
              ],
              // Exclude the function3.so file so it is not packed.
              "excludes": [
                "**/function3.so"
              ],
            // Allow the resource in the .so file with a higher priority to overwrite the .so file with a lower priority when the resources have the same name.
              "enableOverride": true
            }
          }
        }
      }
    },
    {
      "name": "vip",
      "config": {
        "buildOption": {
          "nativeLib": {
            "filter": {
              // Pack the function1.so file with the highest priority.
              "pickFirsts": [
                "**/function1.so"
              ],
            // Exclude the function2.so file so it is not packed.
              "excludes": [
                "**/function2.so"
              ],
            // Allow the resource in the .so file with a higher priority to overwrite the .so file with a lower priority when the resources have the same name.
              "enableOverride": true
            }
          }
        }
      }
    }
  ]
}
```

#### Defining Resources for Targets

As different targets may use different resources, you can customize target-specific resource directories. The customizable directories depend on the project type. For an ArkTS project, the customizable directory is **resource** under **main**. For a JS project, the customizable directories are **resource** under **main** and **res** under an ability directory. The following uses an ArkTS project as an example.

```
{ 
  "apiType": 'stageMode', 
  "buildOption": { 
  }, 
  "targets": [ 
    { 
      "name": "default",
      "resource": {  // Customize the resource directories for the default target.
        "directories": [ 
          "./src/main/resources_default" 
        ] 
      } 
    }, 
    { 
      "name": "free", 
      "config": { 
        "deviceType": [ 
          "2in1" 
        ] 
      }, 
      "resource": {  // Customize the resource directories for the free target.
        "directories": [ 
          "./src/main/resources_free",
          "./src/main/resources_default"
        ] 
      } 
    },
  ] 
}
```

#### Defining Source Code Files for Targets: sourceRoots

For details, see [Defining Source Code Files for Targets: sourceRoots](#section18668905913).

#### Customizing Multi-Product Builds

You can customize different products to create App Packs that meet different release purposes. These products can be differentiated by the bundle name, bundle type, signature information, icon, label, and target.

**Defining products**

First things first: Plan names for your products, for example, **productA** and **productB**. The following is an example of the project-level **build-profile.json5** file.

When customizing products, make sure the **default** product exists. Otherwise, an error will occur at compile time.

In the compilation and build process, both the **default** product and **default** target serve as fallback mechanisms. The **default** target is optional. When a module omits its **default** target, Hvigor automatically adds a **default** target and attaches it to the **default** product. Therefore, building the **default** product will inherently build the **default** target. If you need to avoid building the **default** target, define a custom **product** with explicitly specified targets instead. For details, see [Defining Targets for Products](#section7613106105114).

```
"app": { 
  "products": [ 
    { 
      "name": "default", 
      "signingConfig": "default", 
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
    }, 
    { 
      "name": "productA", 
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
    }, 
    { 
      "name": "productB", 
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
    } 
  ], 
  "buildModeSet": [ 
    { 
      "name": "debug", 
    }, 
    { 
      "name": "release" 
    } 
  ] 
}
```

#### Defining a Product's Package Name and Vendor Name

You can specify the package name and vendor name for each product.

```
{ 
  "app": { 
    "products": [ 
      { 
        "name": "default", 
        "signingConfig": "default", 
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "output": { 
          "artifactName": "customizedProductOutputName-1.0.0"  // The product name is customizedProductOutputName-1.0.0.
        }, 
        "vendor": "customizedProductVendorName"   // The vendor name is set to customizedProductVendorName.
      }, 
      { 
        "name": "productA", 
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "output": { 
          "artifactName": "customizedProductOutputNameA-1.0.0"  // The product name is customizedProductOutputNameA-1.0.0.
        }, 
        "vendor": "customizedProductVendorNameA"   // The vendor name is set to customizedProductVendorNameA.
      }, 
      { 
        "name": "productB", 
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "output": { 
          "artifactName": "customizedProductOutputNameB-1.0.0" // The product name is customizedProductOutputNameB-1.0.0.
        }, 
        "vendor": "customizedProductVendorNameB"   // The vendor name is set to customizedProductVendorNameB.
      } 
    ], 
    "buildModeSet": [ 
      { 
        "name": "debug", 
      }, 
      { 
        "name": "release" 
      } 
    ] 
  }, 
}
```

If a signature has been configured, the App Pack name of a product is the customized product name. Otherwise, it is the customized product name appended with "unsigned."

#### Defining Bundle Names for Products

You can define a bundle name for each product. If no custom bundle name is defined, a product uses the default bundle name of the project. The following is an example:

```
"app": { 
  "products": [ 
    { 
      "name": "default", 
      "signingConfig": "default",
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example00.com"  // Define the bundle name for product default.
    }, 
    { 
      "name": "productA", 
      "signingConfig": "default", 
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example01.com"  // Define the bundle name for productA.
    }, 
    { 
      "name": "productB", 
      "signingConfig": "default",
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example02.com"  // Define the bundle name for productB.
    } 
  ], 
  "buildModeSet": [ 
    { 
      "name": "debug", 
    }, 
    { 
      "name": "release" 
    } 
  ] 
}
```

#### Defining Bundle Types for Products

You can define the **bundleType** field for each product to specify its type, which can be either of the following:

- app: The product is an app.
- atomicService: The product is an atomic service.

If **bundleType** is not defined, a product is of the type specified for the project when it was created. The following is an example:

```
"app": { 
  "products": [ 
    { 
      "name": "default", 
      "signingConfig": "default",
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example00.com",   
      "bundleType": "app" // Define the bundle type for product default.
    },
    { 
      "name": "productA", 
      "signingConfig": "default",
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example01.com",    
      "bundleType": "atomicService"  // Define the bundle type for product productA.
    },
    { 
      "name": "productB", 
      "signingConfig": "default",
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example02.com",    
      "bundleType": "atomicService"  // Define the bundle type for product productB.
    } 
  ], 
  "buildModeSet": [ 
    { 
      "name": "debug", 
    },
    { 
      "name": "release"
    } 
  ] 
}
```

#### Defining Signature Information for Products

A signature file can be defined for each product. If no signature file is defined, the App Pack to generate for the product will be unsigned.

In general cases, you need to configure the signature information on the signature configuration page or in the **build-profile.json5** file of the project. For example, from the **File** > **Project Structure** > **Project** > **Signing Configs** page, configure signature information for products **default**, **productA**, and **productB**, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/jpLbV51VQAej6KJJcrMCyA/en-us_image_0000002821823271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A40AD181CDA794BECDEC909F84F97CC25E097F212DBA6BCFDB60B6B3B8BDB655)

After the signature information is configured, add the signature file for each product.

You can also define a signature file for a product in advance and then sign the product on the signature configuration page. In taking this approach, make sure the signature file used for signing is the same as the one predefined.

```
"app": { 
  "signingConfigs": [], // After the signature information is configured from the GUI, the corresponding signature configuration is automatically generated here. It is omitted in this example for simplicity.
  "products": [ 
    { 
      "name": "default", 
      "signingConfig": "default", // Define the signature file for product default.
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example00.com"  
    }, 
    { 
      "name": "productA", 
      "signingConfig": "productA", // Define the signature file for product productA.
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example01.com"  
    }, 
    { 
      "name": "productB", 
      "signingConfig": "productB", // Define the signature file for product productB.
      "compatibleSdkVersion": "26.0.1", 
      "runtimeOS": "HarmonyOS", 
      "bundleName": "com.example02.com" 
    } 
  ], 
  "buildModeSet": [ 
    { 
      "name": "debug", 
    }, 
    { 
      "name": "release" 
    } 
  ] 
}
```

#### Defining Icons and Labels for Products

You can define an icon and label for each product. If no custom icon or label is defined, a product uses the default ones of the project. The following is an example:

During builds, the **icon** and **label** settings in **products** replace the corresponding settings in the [app.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file) file. These fields can be configured in both **app.json5** and **module.json5** files. For details about the priorities, see [Configuration Priority and Build Policy](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/layered-image#configuration-priority-and-build-policy).

```
{
  "app": {
    "products": [
      {
        "name": "default",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
        "icon":"$media:default_icon", // Define the icon for product default.
        "label":"$string:default_name", // Define the label for product default.
      },
      {
        "name": "productA",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "icon":"$media:productA_icon", // Define the icon for product productA.
        "label":"$string:productA_name", // Define the label for product productA.
      },
      {
        "name": "productB",
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1",
        "runtimeOS": "HarmonyOS",
        "icon":"$media:productB_icon", // Define the icon for product productB.
        "label":"$string:productB_name",  // Define the label for product productB.
      }
    ],
    "buildModeSet": [
      {
        "name": "debug",
      },
      {
        "name": "release"
      }
    ]
  },
}
```

#### Defining Targets for Products

You can specify one or more targets for each product so that these targets are packed into the product.

Each target can be packed into one or more products. Yet, be mindful that different targets of the same module cannot be packed into the same product, unless these targets are configured with different device types or distribution rules.

In the following example, the previously defined targets are set for products as follows: The **default** target is packed into product **default**, the **free** target is packed into product **productA**, and the **pay** target is packed into product **productB**.

```
{ 
  "app": { 
    "products": [ 
      { 
        "name": "default", 
        "signingConfig": "default",
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "bundleName": "com.example00.com"  
      }, 
      { 
        "name": "productA", 
        "signingConfig": "productA",
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "bundleName": "com.example01.com"  
      }, 
      { 
        "name": "productB", 
        "signingConfig": "productB",  
        "compatibleSdkVersion": "26.0.1", 
        "runtimeOS": "HarmonyOS", 
        "bundleName": "com.example02.com" 
      } 
    ], 
  "modules": [ 
    { 
      "name": "entry", 
      "srcPath": "./entry", 
      "targets": [ 
        { 
          "name": "default",  // Pack the default target into product default.
          "applyToProducts": [ 
            "default" 
          ] 
        }, 
        { 
          "name": "free",  // Pack the free target into product productA.
          "applyToProducts": [ 
            "productA" 
          ] 
        }, 
        { 
          "name": "pay",  // Pack the pay target into product productB.
          "applyToProducts": [ 
            "productB" 
          ] 
        } 
      ] 
    } 
  ] 
}
```

#### Building a HAP and App Pack

A target is mapped to a HAP, and a product is mapped to an App Pack. If there are multiple products or targets, you can specify which product and target are to be built.

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/YcQhpDFCQuCxwPyhNtFG5w/en-us_image_0000002821743265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=18ED67256893ABA98F128BFD90C3038808CF4F44F2DB7AFED6038C9875E6532B) in the upper right corner, specify the product and target to be packaged, and click **Apply**. For example, select the **free** target of the entry module in product **ProductA**.

- Product: product to be built.
- Build Mode: build mode.
- Product Info: bundle name and signature information.
- Target Select: target of each module. A target can be selected only when it is included in the defined product. If no target is available, "No Target to apply" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/nGapFK6fSIWDaLxmi647VQ/en-us_image_0000002792863352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=08C0BD9C44EB1D979DD9FF716B3A060E160EEC7D5213F06C2CA6607D1AFA2D7B)

Execute the build task:

- To build an App Pack, choose Build > Build Hap(s)/APP(s) > Build APP(s) on the menu bar. In this example, based on the configuration file and preceding settings, DevEco Studio builds and generates an APP Pack for ProductA, but not for products default and ProductB.
- To build HAPs for all targets of a product, choose Build > Build Hap(s)/APP(s) > Build Hap(s) on the menu bar.

To build a HAP for a specific target of a module, click the module name in the project directory, and then choose **Build** > **Make Module'*Module name*'**. In this example, based on the preceding settings, DevEco Studio builds and generates a HAP for the **free** target of the entry module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/_MGEaFtzQy6KiIFpha1TYA/en-us_image_0000002821823261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A7B40D793741BF578A39CE26CF1C75BC692FF88A48315670791A54DF3BD9AEB)

#### Debugging and Running a Target

To debug and run a target, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/DVIFvMm7TSyFuQeJQswFzA/en-us_image_0000002793023326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5FB91DE386BF338D9ECF48A280E51837AABE8D30DC6D8EBAB773968732DB861) in the upper right corner, select an option for **Module Target** of the selected product, and click **Apply**. Note that only one target can be run and debugged per module at any given time.

For the selected targets to be debugged and run successfully, be sure to select only those that belong to the selected product.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/4sgAcZNgQLaTQAo2prfWYg/en-us_image_0000002821823265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9FCBB18070B9FF494E095E63C8DE6925E969852C0D1D0CEB3C308EBA30282F9)

#### Understanding Multi-Product Build Targets

- align target
  The align target is the highest priority target in the build process. Once set for a project, it is automatically selected for building if it exists in the target module. The align target applies to the entire project; only one can be configured, through the CLI or the configuration file.
  - Example of configuring an align target through the CLI:
    ```
    hvigorw -c properties.ohos.align.target=target1 assembleHap
    ```
  - Example of configuring an align target through the hvigor-config.json5 configuration file:
    ```
    "properties": {
      'ohos.align.target': 'target1'
    },
    ```

- fallback target
  The fallback target is used for building when a specified target is not found for a module. If it is not set, the default target is used by default. One or more fallback targets can be configured, and they apply to the entire project. If an array of fallback targets are configured, the one that matches first in the array takes effect.
  - Example of configuring a fallback target through the CLI:
    ```
    hvigorw -c properties.ohos.fallback.target=target1,target2 assembleHap
    ```
  - Example of configuring a fallback target through the hvigor-config.json5 configuration file:
    ```
    "properties": {
      'ohos.fallback.target': ['target1', 'target2']
    }
    ```

- For both the align target and fallback target, CLI configuration takes precedence over the configuration file.

- The align target and fallback target configured through the configuration file work with the DevEco Studio Build menu, but not the Run menu. To debug them, use the hdc command line tool instead.

The priority order of targets is as follows: align target > CLI-specified module target > dependent parent module target > fallback target > default target.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/bH5ZtrhiTLKYH6c5Y7OYjQ/en-us_image_0000002793023328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6DC518075B062CA3CEACEC5C751C5679853B051BDBCD95524E6710881B64F37)

Example:

Suppose a project dependency chain is entry -> lib1 -> lib2, and you need to build multiple products A, B, C, with the target configurations in the project as follows:

entry: A, B, default

lib1: B, C, default

lib2: A, C, default

If you specify the align target as A and the fallback target as C, then, the build command for the HAP is:

```
hvigorw --mode module -p module=entry -c properties.ohos.align.target=A -c properties.ohos.fallback.target=C assembleHap
```

The target selection for the build is as follows: entry@A, lib1@C, lib2@A.

The preceding descriptions apply only to the non-ohosTest mode. In ohosTest mode, the target for dependencies is fixed at **default**, and other targets are not effective.

#### Configuring Multi-Target Dependencies Using a Plugin

Since version 26.0.0, the plugin **@ohos/hvigor-multi-target-package-plugin** can be used to customize dependencies (**dependencies** and **dynamicDependencies**) based on the **target**, **product**, and **buildMode** dimensions to build multi-target products.

#### Installing and Importing the Plugin

1. The plugin @ohos/hvigor-multi-target-package-plugin is available on the npm central registry. Configure the registry address in the .npmrc file.
  ```
  @ohos:registry=https://repo.harmonyos.com/npm/
  ```
2. Configure the plugin dependency in the hvigor-config.json5 file of the project.
  ```
  // hvigor-config.json5
  "dependencies": {
    "@ohos/hvigor-multi-target-package-plugin": "7.0.0"
  },
  ```
3. Run Sync. DevEco Studio will automatically install the dependency.
4. Import the plugin in the project-level hvigorfile.ts file. The following is an example:
  ```
  // Project-level hvigorfile.ts
  import { appTasks } from '@ohos/hvigor-ohos-plugin';
  import { assembleSeqPlugin } from '@ohos/hvigor-multi-target-package-plugin';
  
  export default {
    system: appTasks, /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins: [assembleSeqPlugin()] // Register the plugin.
  }
  ```
5. Run Sync again to import the plugin. After successful import, added tasks ending with Seq appear in the Hvigor task tree.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/ko5NHpwvQaWVsATVtmbC0A/en-us_image_0000002821743269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EA2C130D12A536B7D0153178A9BD95EAD1ECFB472BD5173A4437037EABC6FA5)

#### Configuring Dependencies

After installing and importing the plugin, you can configure multi-target dependencies for code development, compilation, and packaging.

- Field configuration specifications
  Dependencies can be configured based on three dimensions: **target**, **product**, and **buildMode**. The configuration fields are as follows, where *xxx* indicates the name of a target, product, or build mode.
  - target: *xxx*TargetDependencies or *xxx*TargetDynamicDependencies
  - product: *xxx*ProductDependencies or *xxx*ProductDynamicDependencies
  - buildMode: *xxx*BuildModeDependencies or *xxx*BuildModeDynamicDependencies
- Configuration location and scope
  Dependencies in different dimensions must be configured in specific **oh-package.json5** files. Incorrect configuration will not take effect.
  | Dependency Dimension | Configuration Location | Description |
  | --- | --- | --- |
  | target | Module-level **oh-package.json5** file | This dependency can be configured only at the module level. |
  | product | Project-level **oh-package.json5** file | This dependency can be configured only at the project level. |
  | buildMode | Project-level or module-level **oh-package.json5** file | NOTE: You are advised to select either the project level or the module level for unified configuration and avoid mixed-level configuration. The plugin does not merge **buildMode**-level dependencies configured in both the project-level and module-level **oh-package.json5** files. |

- Dependency priority
  **target** level > **product** level > **buildMode** level

- Configuration example
  ```
  // Project-level oh-package.json5
  "phoneProductDependencies": {
      "dialog": "1.0.1"
  },
  "debugBuildModeDependencies": {    // Configure either at the project level or module level.
    "dialog": "1.0.0"
  }
  "phoneProductDynamicDependencies": {
    "dialog": "1.0.1"
  },
  "debugBuildModeDynamicDependencies": {    // Configure either at the project level or module level.
    "dialog": "1.0.0"
  },
  
  // Module-level oh-package.json5
  "debugBuildModeDependencies": {    // Configure either at the project level or module level.
    "dialog": "1.0.0"
  },
  "phoneTargetDependencies": {
    "dialog": "1.0.2"
  },
  "debugBuildModeDynamicDependencies": {    // Configure either at the project level or module level.
    "dialog": "1.0.0"
  },
  "phoneTargetDynamicDependencies": {
    "dialog": "1.0.2"
  }
  ```

#### Customizing the Product Version

For HARs or HSPs, when different targets use different dependencies, you can add suffixes to the version numbers of different targets in the **assemble-seq-plugin-config.json5** file to avoid confusion caused by the same version number used by different targets.

In the following example, the version numbers generated for the two targets are **${version}*.default** and **${version}*.phone**, where *${version}* is the value of the **version** field in the module-level **oh-package.json5** file.

```
// assemble-seq-plugin-config.json5 file, which is stored in the root directory of each module.
{
  "targets": [
    {
      "name": "default",
      "output": {
          "versionSuffix": ".default"
      }
    },
    {
      "name": "phone",
      "output": {
        "versionSuffix": ".phone"
      }
    }
  ]
}
```

#### Compiling and Packaging

After configuration, locate and double-click the task ending with **Seq** in the Hvigor task tree of DevEco Studio to complete compilation and packaging.
