---
title: "Module-level build-profile.json5 File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile
fileName: ide-hvigor-build-profile
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuration Files"
updated: "2026-12-03 06:51:00"
---
# Module-level build-profile.json5 File

#### File Structure

The structure of the module-level **build-profile.json5** file is as follows:

```
apiType
targets
└── name
└── runtimeOS
└── config
    └── distroFilter / distributionFilter
        └── apiVersion
            └── policy
            └── value
        └── screenShape
            └── policy
            └── value
        └── screenWindow
            └── policy
            └── value
        └── screenDensity
            └── policy
            └── value
        └── countryCode
            └── policy
            └── value
    └── deviceType
    └── buildOption
    └── atomicService
        └── preloads
            └── moduleName
└── source
    └── abilities
        └── name
        └── pages
        └── res
        └── icon
        └── label
        └── launchType
    └── pages
    └── sourceRoots
└── resource
    └── directories
└── output
    └── artifactName
showInServiceCenter
buildOption
buildOptionSet
└── name
└── debuggable
└── generateSharedTgz
└── copyFrom
└── resOptions
    └── compression
        └── media
            └── enable
        └── filters
            └── method
                └── type
                └── blocks
            └── files
                └── path
                └── size
                └── resolution
            └── exclude
                └── path
                └── size
                └── resolution
    └── resCompileThreads
    └── copyCodeResource
        └── enable
        └── includes
        └── excludes
    └── ignoreResourcePattern
    └── excludeHarRes
    └── includeAppScopeRes
    └── qualifiersConfig
        └── Mcc&Mnc
        └── Locale
        └── Orientation
        └── Device
        └── ColorMode
        └── Density
└── externalNativeOptions
    └── path
    └── abiFilters
    └── arguments
    └── cppFlags
    └── cFlags
    └── targets
└── sourceOption
    └── workers
└── nativeLib
    └── filter
        └── include
        └── excludes
        └── pickFirsts
        └── pickLasts
        └── enableOverride
        └── select
            └── package
            └── version
            └── includePattern
            └── excludePattern
            └── include
            └── exclude
    └── debugSymbol
        └── strip
        └── exclude
    └── headerPath
    └── collectAllLibs
    └── excludeFromHar
    └── excludeSoFromInterfaceHar
    └── excludeSoFromBinXO
    └── librariesInfo
        └── name
        └── linkLibraries
    └── enableSoDirCollection
└── napiLibFilterOption
    └── excludes
    └── pickFirsts
    └── pickLasts
    └── enableOverride
└── arkOptions
    └── runtimeOnly
        └── sources
        └── packages
        └── excludePackages
    └── types  
    └── obfuscation
        └── ruleOptions
            └── enable
            └── files
        └── consumerFiles
    └── buildProfileFields
    └── integratedHsp
    └── transformLib
    └── branchElimination
    └── byteCodeHar
    └── bundledDependencies
    └── bundle
        └── bundledDeclare
        └── bundledAllDependencies
    └── packSourceMap
    └── autoLazyImport
    └── autoLazyFilter
        └── include
        └── exclude
    └── reExportCheckMode
    └── skipOhModulesLint
    └── expandImportPath
        └── enable
        └── exclude
    └── widget
        └── transitiveDeps
    └── apPath
    └── hostPGO
└── packingOptions
    └── asset
        └── include
        └── exclude
    └── customizedOptions
        └── basePackage
└── removePermissions
    └── name
buildModeBinder
└── buildModeName
└── mappings
    └── targetName
    └── buildOptionName
entryModules
```

#### Fields in the Configuration File

The following table lists the configuration items in the module-level **build-profile.json5** file corresponding to modules of the Ability type (HAP). For modules of the Library type (HAR and HSP), the configuration items in the **build-profile.json5** file are a subnet of the items listed below.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| apiType | String | Optional | API module type. Available options are as follows: **stageMode**: stage model. This value is recommended.**faMode**: FA model. |
| [targets](#section517483765814) | Object array | Optional | Targets. Multiple targets can be configured. The array length must be at least 1. |
| showInServiceCenter | Boolean | Optional | Whether to show in the service center. **true**: yes**false** (default): no |
| [buildOption](#section1010733210421) | Object | Optional | Build configuration of the module. The **name**, **debuggable**, and **copyFrom** fields cannot be configured. In the FA model, the **arkOptions** configuration only supports the **types** field. |
| buildOptionSet | Object array | Optional | Build option set. For details, see [Table 16](#table370712453588). The **name** item is mandatory. Each configuration is a common configuration option set of all available tools during compilation. |
| [buildModeBinder](#section642017215409) | Object array | Optional | Binding between the build mode (such as **debug** and **release**) and build configuration (**buildOption**). You can combine different build configurations and targets and bind them to a build mode, which must be defined in the project-level build mode list. |
| entryModules | String array | Optional | Entry module associated with a feature module. This parameter takes effect only for FA projects. |

#### targets

[Targets and products](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products) of the module. If specified, the array length must be at least 1.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| name | String | Mandatory | Target name. |
| runtimeOS | String | Optional | Environment for running the target. Available options are as follows: HarmonyOSOpenHarmony |
| [config](#section1967714835919) | Object | Optional | Target configuration. |
| [source](#section1838814817017) | Object | Optional | Source code of the target. |
| [resource](#table2065415762214) | Object | Optional | Resource directory contained in the target. |
| [output](#table965613111225) | Object | Optional | Configuration of the app package generated by the custom product. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| directories | String array | Optional | Resource directories. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| artifactName | String | Mandatory | Name of the app package generated by the custom product. The name can contain only digits, letters, hyphens (-), underscores (_), and periods (.). It can be a version number. |

Example configuration:

```
"targets": [
  {
    "name": "default",
    "resource": {
      "directories": ["./src/main/resources"]
    },
    "output": {
      "artifactName": "customizedTargetOutputName-1.0.0"
    }
  }
]
```

#### config

Target configuration.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [distroFilter](#section113212281909) | Object | Optional | Distribution rule on AppGallery. It is used in the FA model. |
| [distributionFilter](#section113212281909) | Object | Optional | Distribution rule on AppGallery. It is used in the stage model. |
| deviceType | String array | Optional | Type of the device that can be used as the target. The device type must be predefined in **module.json5**. In the FA model, the corresponding file is **config.json**. |
| [buildOption](#section1010733210421) | Object | Optional | Build configuration of the module. The **name**, **debuggable**, and **copyFrom** fields cannot be configured. |
| [atomicService](#section106753237212) | Object | Optional | Atomic service configuration. This field is only supported for configuration in the stage model. |

#### source

Source code range of the target.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [abilities](#section1281869320) | Object array | Optional | Abilities of the custom target. In a project of the FA model, pages in the **Ability** source code directory can be customized. |
| [pages](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-guides#section73018336472) | String array | Optional | In a project of the stage model, pages in the **pages** source code directory can be customized. The array length must be at least 1. |
| [sourceRoots](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-guides#section18668905913) | String array | Optional | Array of differentiated code spaces. This field is only supported for configuration in the stage model. The minimum array length is 1. The values in the array are subject to the following restrictions: They must be unique.They must be relative paths.They must be directories.The directories must actually exist.The directories must be at the same level as **src/main**. When there are multiple values in the array, the addressing priority is the order of the values in the array. |

Example configuration:

```
"targets": [
  {
    "name": "default",
    "source": {
       "pages": [         // Stage model
        "pages/Index"
      ],
      "abilities": [     // FA model
        {
          "name": ".MainAbility",
          "pages": [
            "pages/index"
          ]
        }
      ],
      "sourceRoots": [
        "./src/default"
      ]
    }
  }
]
```

#### distroFilter/distributionFilter

Distribution rule on AppGallery. **distroFilter** is used in the FA model, and **distributionFilter** is used in the Stage model.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [apiVersion](#section10176358110) | Object | Optional | Supported API version range. |
| [screenShape](#section1927031812114) | Object | Optional | Supported screen shapes. |
| [screenWindow](#section79432241314) | Object | Optional | Supported window resolutions when the app is running. |
| [screenDensity](#section99812302013) | Object | Optional | Supported pixel density of the screen. |
| [countryCode](#section04873351417) | Object | Optional | Code of the country or region to which the app is to be distributed. |

#### apiVersion

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| policy | String | Mandatory | Available options are as follows: **include**: The values specified will be included.**exclude**: The values specified will be excluded. |
| value | Integer array | Mandatory | API versions. The value is an array of integers, each indicating an API version, for example, **10**. |

#### screenShape

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| policy | String | Mandatory | Available options are as follows: **include**: The values specified will be included.**exclude**: The values specified will be excluded. |
| value | String array | Mandatory | Available options are as follows: **circle**: circle.**rect**: rectangle. |

#### screenWindow

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| policy | String | Mandatory | Only **include** is supported currently. **include**: The values specified will be included. |
| value | String array | Mandatory | Supported window resolutions when the app is running. The value is an array of strings, each of which is in the format of Width × Height in pixels, for example, **454*454**. |

#### screenDensity

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| policy | String | Mandatory | Available options are as follows: **include**: The values specified will be included.**exclude**: The values specified will be excluded. |
| value | String array | Mandatory | Available options are as follows: **sdpi**: screen density with small-scale dots per inch (SDPI). This value is applicable for devices with a DPI range of (0, 120].**mdpi**: screen density with medium-scale dots per inch (MDPI). This value is applicable for devices with a DPI range of (120, 160].**ldpi**: screen density with large-scale dots per inch (LDPI). This value is applicable for devices with a DPI range of (160, 240].**xldpi**: screen density with extra-large-scale dots per inch (XLDPI). This value is applicable for devices with a DPI range of (240, 320].**xxldpi**: screen density with extra-extra-large-scale dots per inch (XXLDPI). This value is applicable for devices with a DPI range of (320, 480].**xxxldpi**: screen density with extra-extra-extra-large-scale dots per inch (XXXLDPI). This value is applicable for devices with a DPI range of (480, 640]. |

#### countryCode

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| policy | String | Mandatory | Available options are as follows: **include**: The values specified will be included.**exclude**: The values specified will be excluded. |
| value | String array | Mandatory | Country/Region code defined in ISO-3166-1. Enumerated definitions of multiple countries and regions are supported. |

Example configuration:

```
"targets": [
  {
    "name": "default",
    "config": {
      "distributionFilter": {
        "apiVersion": {
          "policy": "include",
          "value": [12]
        },
        "screenShape": {
          "policy": "include",
          "value": [
            "circle",
            "rect"
          ]
        },
        "screenWindow": {
          "policy": "include",
          "value": [
            "454*454",
            "466*466"
          ]
        },
        "screenDensity": {
          "policy": "exclude",
          "value": [
            "ldpi",
            "xldpi"
          ]
        },
        "countryCode": {
          "policy": "include",
          "value": [
            "CN"
          ]
        }
      }
    },
  }
]
```

#### atomicService

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [preloads](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-guides#section206461457101917) | Object array | Optional | Module to be preloaded when the current module is running. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| moduleName | String | Optional | Name of the module to be preloaded. |

Example configuration:

```
"targets": [
  {
    "name": "default",
    "config": {
      "atomicService": {
        "preloads": [
          {
            "moduleName": "preloadSharedLibrary"
          }
        ]
      }
    }
  }
]
```

#### abilities

Custom abilities of the target.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| name | String | Mandatory | Name of the ability selected by the target. |
| [pages](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-guides#section73018336472) | String array | Optional | Page of the ability selected by the target in the FA model. |
| res | String array | Optional | Resource directory. |
| icon | String | Optional | Index of the ability icon file in the format "$media:ability_icon." |
| label | String | Optional | Name of the ability visible to users. The value is a resource index to names in multiple languages. |
| launchType | String | Optional | Launch mode of the ability. **multiton**: An ability instance is created each time the ability is started. **standard**: Same as **multiton**. You are advised to use **multiton** instead.**singleton** (default): An ability instance is created only when the ability is started for the first time.**specified**: You can determine whether to create an ability instance when the app is running. |

Example configuration:

```
"targets": [
  {
    "name": "default",
    "source": {
      "abilities": [
        {
          "name": "EntryAbility",
          "icon": "$media:layered_image",
          "label": "$string:EntryAbility_label",
          "launchType": "singleton"
        }
      ]
    }
  }
]
```

#### buildOption

Configuration of the module during build. **buildOptionSet**, **targets**, and the project-level **build-profile.json5** file support **buildOption**. Project-level build options are merged with module-level build options. For details about the merging rules and priorities, see [Rules for Combining Build Options](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section1727865610255).

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| name | String | Optional | Name of the build configuration. |
| debuggable | Boolean | Optional | Whether the build product can be debugged. Available options are as follows: **true**: The product can be debugged.**false**: The product cannot be debugged. If this field is not configured, it defaults to **false** when the release build mode is used, and defaults to **true** when other build modes are used. |
| generateSharedTgz | Boolean | Optional | Whether to generate a .tgz package when the HSP module is compiled. **true**: A .tgz package is generated.**false**: No .tgz package is generated. If this field is not set, the .tgz package is generated based on the value of **debuggable**. If **debuggable** is set to **true**, no .tgz package is generated. If **debuggable** is set to **false**, a .tgz package is generated. This field is supported since DevEco Studio 5.1.1 Beta1. NOTE: This field takes effect only for the HSP module. |
| copyFrom | String | Optional | Name of a predefined build option in the same module to copy from. This enables you to replicate an existing build option in the same module. |
| [resOptions](#section754823013348) | Object | Optional | Resource build configuration information. |
| [externalNativeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section0721057575) | Object | Optional | Native build configuration information. |
| [sourceOption](#section2611239115413) | Object | Optional | Source code configuration information. Different tags are used to classify source code so that different source code can be processed differently during build. |
| [nativeLib](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section15889929155720) | Object | Optional | Native library (.so) configuration information. |
| [napiLibFilterOption](#section08781111115517) | Object | Optional | Filter option for NAPI library (.so) files. This item is marked as deprecated and is not recommended. You are advised to use [nativeLib/filter](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section15889929155720). |
| [arkOptions](#section8368152412552) | Object | Optional | ArkTS build configuration. |
| [packingOptions](#section1744183710558) | Object | Optional | Packing configuration. This setting is only applicable to HAR modules. |
| [removePermissions](#section155111918175715) | Object array | Optional | Redundant permissions to be deleted from the dependency packages during compilation. This setting is only applicable to HAP and HSP modules and does not change their own permissions. |

#### resOptions

Resource build configuration information.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [compression](#section2095319147103) | Object | Optional | Texture compression parameters for preset image resources in the project. |
| resCompileThreads | Integer | Optional | Number of threads for resource compilation. The value range is [1, number of CPU cores of the host]. This field is supported since DevEco Studio 5.1.0 Release. |
| [copyCodeResource](#table1476161719356) | Object | Optional | Configuration for copying resource files (non-source code files) located in the **src/main/ets** directory of the module. NOTE: This field has no effect for [non-obfuscated source code HARs](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section197792874110). |
| ignoreResourcePattern | String array | Optional | Filters the names of files or folders in the **resources** directory or a custom resource directory using glob patterns. Matched files are excluded from the packaged output. This field is supported since DevEco Studio 5.1.1 Beta1. NOTE: If the rule contains a path (for example, **./src/main/a.png**), it does not take effect.If this field is not configured, the default filtering rule is used during HAP/HSP packaging: by default, .git, .svn, .scc, .ds_store, desktop.ini, picasa.ini, cvs, thumbs.db, hidden files or directories starting with a period (.), and files ending with a tilde (~) are excluded from packaging.If this field is set, the default filtering rule is overwritten. If this field is set to an empty array, no filtering rule is applied, that is, all resources are packaged. |
| excludeHarRes | String array | Optional | Names of the third-party HAR packages that do not participate in resource compilation during HAP/HSP compilation. After this field is set, the resources in the dependent HAR packages will not be packaged into the build product. Direct and indirect dependencies are supported. This field is supported since DevEco Studio 6.0.0 Beta2. NOTE: This field can be set only in the HAP/HSP module. |
| includeAppScopeRes | Boolean | Optional | Whether to package the resources in the **AppScope** directory into the build product during HSP compilation. **true** (default): Pack the resource files in the **AppScope** directory into the build product.**false**: Do not pack the resource files in the **AppScope** directory into the build product. This feature is supported since DevEco Studio 6.0.0 Beta2. NOTE: This field takes effect only for the HSP module.If this field is set to **false**, the **icon** and **label** fields in **app.json5** do not take effect for the HSP module. |
| qualifiersConfig | Object | Optional | Qualifier directories of a HAP or an HSP module. During the build, these directories are filtered, and only matching ones are packaged into the build product. Six types of qualifiers are supported (see [Table 19](#table913204942018) for details). The configured directories must meet the [requirements for qualifier directory values](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#qualifiers-directory). If a particular qualifier type is not configured to be filtered out, directories containing that qualifier type are included in the package by default. This field is supported since DevEco Studio 6.1.0 Beta1. NOTE: The value of **qualifiersConfig** cannot be **{}**. At least one qualifier type must be configured.If a qualifier type is configured, its value cannot be an empty array (**[]**), and the values in the array cannot be empty strings (**""**).Only the stage model is supported. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| enable | Boolean | Optional | Whether to pack the resource files (except .ets, .ts, and .js) in the **src/main/ets** directory into the build product. Since DevEco Studio 6.0.0 Beta2, the **enable** field is configured with the default value **false** when you create a project or module, that is, resource files in the **ets** directory are not packed by default. **true** (default): Pack the resource files in the **ets** directory into the build product.**false**: Do not pack the resource files in the **ets** directory into the build product. |
| includes | String array | Optional | When **enable** is set to **true**, this parameter specifies the resource files to be packaged. The file paths support glob patterns and must start with **/**.When **enable** is set to **false**, **includes** has no effect. This field is supported since DevEco Studio 6.0.0 Beta2. NOTE: **excludes** and **includes** are mutually exclusive. Only one of them can be configured. |
| excludes | String array | Optional | When **enable** is set to **true**, this parameter specifies the resource files that are not packaged. The file paths support glob patterns and must start with **/**.When **enable** is set to **false**, **excludes** has no effect. |

- In the src/main/ets directory of a module, only .ets, .ts, and .js files are processed during compilation. Other files are packaged as resource files in the build product, without obfuscation or encryption. If filtering is required, configure the excludes field.
- Do not store source code files in system-hidden directories starting with a period (.). Otherwise, the filtering rule may become invalid, and all files in the src/main/ets directory will be packaged as resource files in the build product without obfuscation or encryption.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| Mcc&Mnc | String array | Optional | Qualifier directories for Mobile Country Code (MCC) and Mobile Network Code (MNC). Matching directories are packaged in the build product. For example, **['mcc460']** filters out directories with other country codes and only packages directories containing **mcc460**. If this field is not configured, all MCC and MNC directories are packaged by default. |
| Locale | String array | Optional | Qualifier directories for language, script, country, or region. Matching directories are packaged in the build product. For example, **['zh_CN']** filters out other qualifier directories and only packages those containing **zh_CN**. If this field is not configured, all qualifier directories are packaged by default. |
| Orientation | String array | Optional | Qualifier directories for screen orientation. Matching directories are packaged in the build product. For example, **['vertical']** filters out other screen orientation directories and only packages those containing **vertical**. If this field is not configured, all screen orientation directories are packaged by default. |
| Device | String array | Optional | Qualifier directories for device type. Matching directories are packaged in the build product. For example, **['phone']** filters out other device type directories and only packages those containing **phone**. If this field is not configured, all device type directories are packaged by default. |
| ColorMode | String array | Optional | Qualifier directories for color mode. Matching directories are packaged in the build product. For example, **['dark']** filters out other color mode directories and only packages those containing **dark**. If this field is not configured, all color mode directories are packaged by default. |
| Density | String array | Optional | Qualifier directories for screen density. Matching directories are packaged in the build product. For example, **['sdpi']** filters out other screen density directories and only packages those containing **sdpi**. If this field is not configured, all screen density directories are packaged by default. |

If multiple types of qualifiers are configured, the directories to be packaged must meet the filtering conditions of all these qualifiers. For example, the following qualifier directories exist:

```
phone-dark-Vertical
phone-dark-Horizontal
phone-light-Horizontal
car-dark-Vertical
```

The configuration is as follows:

```
"qualifiersConfig":{
  "Device":['phone'],
  "ColorMode":['dark'],
}
```

The filtering process works as follows:

1. The Device qualifier is configured with phone, so directories matching phone are included (phone-dark-Vertical, phone-dark-Horizontal, and phone-light-Horizontal). car-dark-Vertical does not match and is filtered out.
2. The ColorMode qualifier is configured with dark, so directories matching dark are included (phone-dark-Vertical and phone-dark-Horizontal). phone-light-Horizontal does not match and is filtered out.
3. The Orientation qualifier is not configured, so directories are not filtered based on this qualifier. Both phone-dark-Vertical and phone-dark-Horizontal match.
4. The directories finally included in the build product are phone-dark-Vertical and phone-dark-Horizontal.

Example configuration:

```
"buildOption": {
  "resOptions": {
    "resCompileThreads": 2,
    "copyCodeResource": {
      "enable": true,
      "excludes": ['**/entry/src/main/ets/component/big_picture.png', '**/*.yml', '**/subDir/**'],   // includes is configured in the same way.
    },
    "ignoreResourcePattern": ['*.png' ,'abc.json'],
    "excludeHarRes": ['har'],
    "qualifiersConfig":{
      "Mcc&Mnc":['mcc460'],
      "Locale":['zh_CN'],
      "Orientation":['vertical'],
      "Device":['phone','tv'],
      "ColorMode":['dark'],
      // If "Density":['sdpi'] is not configured, all screen density directories are packaged.
    },
  }
}
```

#### sourceOption

Source code configuration. Different tags are used to classify source code so that different source code can be processed differently during build.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| workers | String array | Optional | JS/TS source code that uses the node.js worker. The source code is processed separately during build. |

Example configuration:

```
"buildOption": {
  "sourceOption": {
    "workers": [
      "./src/main/ets/common/constants/CommonConstants.ets"
    ]
  }
}
```

#### napiLibFilterOption

Filter option for NAPI library (.so) files. This field is marked as deprecated and is not recommended. You are advised to use [nativeLib/filter](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section15889929155720).

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| excludes | String array | Optional | Excluded .so files. The listed NAPI libraries will not be packed. |
| pickFirsts | String array | Optional | .so file with the highest priority. It will be packed first. |
| pickLasts | String array | Optional | .so file with the lowest priority. It will be packed last. |
| enableOverride | Boolean | Optional | Whether to allow the .so file with a higher priority to overwrite the .so file with a lower priority when these files have the same name. **true**: allowed**false** (default): not allowed |

#### arkOptions

ArkTS build configuration.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [runtimeOnly](#table19892123422118) | Object | Optional | Name of the file to be dynamically imported and its dependencies. This field is only available for the stage model. It is required when your project needs to import files or directories via variable-based relative paths or to incorporate third-party packages, ensuring these resources are included in the compilation process. For details, see [Dynamic Imports with Variable Expressions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dynamic-import#dynamic-imports-with-variable-expressions). |
| [types](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkoptions-guide#types) | String array | Optional | Custom types. It can be set to the bundle name or d.ts/d.ets file path. |
| [obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation) | Object | Optional | Code obfuscation configuration. |
| [buildProfileFields](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para) | Object | Optional | Custom build parameters obtained during running. Key-value pairs are supported. The key can contain digits, letters, underscores (_), and hyphens (-). The value type can only be string, number, or boolean. |
| integratedHsp | Boolean | Optional | Whether the HSP is an [integrated HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/integrated-hsp). **true**: yes**false** (default): no NOTE: This field is supported since API version 12.This field can be used only after **useNormalizedOHMUrl** is set to **true** in the project-level **build-profile.json5** file.This field only takes effect when configured within an HSP module. |
| transformLib | String | Optional | Bytecode instrumentation plug-in configuration, which allows you to modify the bytecode during compilation. It only supports the stage model and the format should be a relative path. The required file types for different platforms are as follows, and the file content needs to be generated on the corresponding platform, and cannot be copied and modified by changing the suffix for mixed use. For details, see [Customizing Ark Bytecode During Compilation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/customize-bytecode-during-compilation). Windows: .dll filesLinux/macOS: .so files NOTE: For HAR modules, this configuration takes effect only for bytecode HARs. |
| branchElimination | Boolean | Optional | Whether to enable code branch pruning to reduce the size of the build product. When this feature is enabled, code branches that are not executed in the release build mode will be pruned. For details, see the example in [branchElimination](#li71611425123512). **true**: enabled (this can cause changes made with **Apply Changes** to be ignored for constants declared as **const**)**false** (default): disabled NOTE: Only the projects developed using API version 11 or later based on the stage model are supported.For HAR modules, this configuration takes effect only for bytecode HARs.Only the judgment expressions of boolean constants declared with **const** and string and number constants declared with **const** are supported.Indirect imports are not supported. For example, if file A defines a constant A1, file B imports A1 and exports B1, and an .ets file imports B1 for judgment, pruning cannot be performed. |
| byteCodeHar | Boolean | Optional | Whether to build bytecode HARs. This field takes effect only in the HAR module. For details, see [Building a Bytecode HAR](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section16598338112415). **true**: supported**false**: not supported NOTE: This field is supported since API version 12.Since DevEco Studio NEXT Beta1 (5.0.3.800), when **useNormalizedOHMUrl** in the project-level **build-profile.json5** file is set to **true**, the default value of **byteCodeHar** is **true**; when **useNormalizedOHMUrl** is set to **false**, the default value of **byteCodeHar** is **false**. |
| bundledDependencies | Boolean | Optional | Whether to enable packing of multiple source code HARs, including both local and remote ones, into a single bytecode HAR. Note that the packing excludes bytecode HARs, HSPs, and npm files. **true**: enabled**false** (default): not enabled NOTE: This field is only available for [bytecode HARs](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section16598338112415).This field is supported since API version 12.Only the stage model is supported. |
| [bundle](#table94991638520) | Object | Optional | Bundle configuration, including **bundledDeclare** and **bundledAllDependencies**. This configuration is an enhanced version of **bundledDependencies**. **bundle** and **bundledDependencies** are mutually exclusive. Configure only one of them. This field is supported since version 26.0.0. |
| packSourceMap | Boolean | Optional | Whether to package the **sourceMap** file into the product when compiling the [bytecode HAR](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section16598338112415). This parameter can be configured only for HAR modules and takes effect only for bytecode HARs. **true**: Pack the **sourceMap** file into the product.**false**: Do not pack the **sourceMap** file into the product This field is supported since DevEco Studio 5.1.0 Release. NOTE: If this parameter is not set, the default value is **true** in debug mode and **false** in release mode.Packing **sourceMap** into the HAR in release mode may cause code asset leakage in the HAR. |
| autoLazyImport | Boolean | Optional | Whether to automatically add the **lazy** keyword to the import statement that complies with the lazy import syntax specifications during compilation. Note that the keyword is to be integrated directly into the source code and does not apply to the dependent bytecode HAR or HSP package. For details about lazy imports, see [Lazy Import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-lazy-import). **true**: Add the **lazy** keyword.**false** (default): Do not add the **lazy** keyword. NOTE: When this field is set to **true**, scenario identification is skipped during the compilation process, allowing the **lazy** keyword to be added to all eligible import statements across the entire source code.Only the stage model is supported. |
| [autoLazyFilter](#table1551310818378) | Object | Optional | An object that defines filtering rules to control which specific modules are automatically marked with the **lazy** keyword. This setting takes effect only when **autoLazyImport** is set to **true**. This feature is supported since DevEco Studio 6.0.1 Beta1. |
| reExportCheckMode | String | Optional | Whether to intercept errors during compilation in the following scenario: Variables imported using lazy import are exported again in the same file. **noCheck** (default): The check is not performed and no error is reported.**compatible**: Compatible mode. A warning is reported.**strict**: Strict mode. An error is reported. This field is supported since DevEco Studio 5.0.5 Release. |
| skipOhModulesLint | Boolean | Optional | Whether to skip the [ArkTS rule check](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide) of the **oh_modules** directory in the project. This field is supported since DevEco Studio 6.0.0 Beta1. **true**: Skip the ArkTS rule check.**false** (default): Do not skip the ArkTS rule check. |
| [expandImportPath](#table106074515578) | Object | Optional | Configuration options related to import path expansion. This feature is supported since DevEco Studio 6.0.0 Beta3. NOTE: The HAR modules do not support this field. |
| [widget](#table5454171012531) | Object | Optional | Widget compilation configuration. |
| apPath | String | Optional | NOTE: This item is no longer supported since API version 11. That is, its setting will no longer be effective. Path of the app hotspot information file. |
| hostPGO | Boolean | Optional | Whether to enable profile-guided optimization (PGO). Available options are as follows: **true**: enabled.**false** (default): disabled This parameter is deprecated since API version 10. |

- If branchElimination is set to true, code branch pruning works as follows:
  ```
  // BuildProfile file generated by the build process
  export const DEBUG = false;
  export const VERSION_CODE = 100;
  // Custom .ets file
  import { DEBUG } from 'BuildProfile';
  import { VERSION_CODE } from 'BuildProfile';
  if (DEBUG)
    {XXX} // This branch will be pruned during the build process.
  else
    {XXX}
  if (VERSION_CODE){XXX} // This syntax involves type conversion and does not support code pruning.
  if (VERSION_CODE === 100){XXX} // If code pruning is required, use this approach, explicitly specifying the condition as a boolean expression.
  ```

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| sources | String array | Optional | Relative path of the file or directory that the variable dynamically imports. The file or directory must exist in the project, and the file name extension must be ets or ts. |
| packages | String array | Optional | Names of the dependencies that the variable dynamically imports. They must be consistent with **dependencies** or **dynamicDependencies** configured in the project-level or module-level **oh-package.json5** file. Since DevEco Studio 5.1.1 Beta1, third-party packages in **packages** can be configured using **dynamicDependencies**. |
| excludePackages | String array | Optional | Names of the source code HARs that do not participate in variable dynamic import during HAP/HSP compilation. Both direct and indirect dependencies are supported. This field can be set only in the HAP/HSP module. This field is supported since DevEco Studio 6.0.0 Beta2. |

| Field | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| bundledDeclare | Boolean | Optional | Whether to generate a bundle declaration file when building a bytecode HAR or HSP. **true**: Enables generation.**false** (default): Disables generation. NOTE: If **bundledDeclare** is set to **true**, only the declaration files of the source code files referenced by the **main** and **oh-exports** fields in the **oh-package.json5** file are generated in the HAR by default. If the **oh-exports** field is not configured, only the declaration file of the source code file referenced by the **main** field is generated. |
| bundledAllDependencies | Boolean | Optional | Whether to bundle all dependencies into the product when building a bytecode HAR. For details, see [Merging Multiple HARs for Packaging](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section121297571296). **true**: Bundles all dependencies.**false** (default): Does not bundle all dependencies. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| include | String array | Optional | When **autoLazyImport** is set to **true**, **include** specifies the names of packages (the **name** field in the **oh-package.json5** file) to be automatically marked with the **lazy** keyword. Other packages will not be marked. Regular expressions are supported.When **autoLazyImport** is set to **false**, **include** does not take effect. NOTE: **include** and **exclude** are mutually exclusive. Only one of them can be configured.**include** does not support empty arrays or empty strings. At least one package name must be configured, and no duplicate package names are allowed. |
| exclude | String array | Optional | When **autoLazyImport** is set to **true**, **exclude** specifies the names of packages not to be marked with the **lazy** keyword. Other packages will be marked. Regular expressions are supported.When **autoLazyImport** is set to **false**, **exclude** does not take effect. NOTE: **include** and **exclude** are mutually exclusive. Only one of them can be configured.**exclude** does not support empty arrays or empty strings. At least one package name must be configured, and no duplicate package names are allowed. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| enable | Boolean | Optional | Whether to enable import path expansion. Enabling this feature can improve app runtime performance. For details about the principle and the side effects of this feature, see [Optimizing Performance with import Path Expansion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-module-side-effects#optimizing-performance-with-import-path-expansion). **true**: enabled.**false** (default): disabled. NOTE: In **import *XXX* from '*A*'**, **A** must be a local HAR module. Expansion is supported only when **A** is a package name (not a relative path or a package name plus a path). |
| exclude | String array | Optional | Aliases of dependencies in **oh-package.json5** for which import statements are not expanded. Only local HAR modules are supported. |

| Field | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| transitiveDeps | Boolean | Optional | Whether to collect the direct and indirect dependencies of the bytecode HAR on which the widget depends during widget compilation. **true**: Collects the direct and indirect dependencies.**false** (default): Does not collect the dependencies. This field is supported since DevEco Studio 6.1.1 Release. |

Example configuration:

```
"buildOption": {
  "arkOptions": {
    "runtimeOnly": {
      "sources": ["./src/main/ets/utils/Calc.ets"],
      "packages": ["myHar"],
      "excludePackages": ["har1","har2"],  // myHar depends on har1 and har2.
    },
    "buildProfileFields": {
      "buildOptionSetData": "BuildOptionSetDataRelease",
      "data": "DataRelease"
    },
    "transformLib": "./dll/example.dll",
    "branchElimination": true,
    "autoLazyImport": true,
    "autoLazyFilter": {
      "include": ['entry']
    },
    "reExportCheckMode": "compatible",
    "expandImportPath": {
      "enable": true,
      "exclude": ['localhar']
    },
  }
}
```

#### packingOptions

Packing configuration. This setting is only applicable to HAR modules. This field is supported since DevEco Studio 5.1.0 Release.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [asset](#table14927147191119) | Object | Optional | Configuration items related to asset packing. |
| [customizedOptions](#table3942836112513) | Object | Optional | Customization options for the HAR module. This field is supported since DevEco Studio 6.0.2 Beta1. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| include | String array | Optional | Files to be included in the HAR product, configured via glob patterns. NOTE: The following directories are still excluded from the HAR product even when listed in the **include** field: **node_modules**, **oh_modules**, **.preview**, **build**, **.cxx**, and **.test**. After the **include** field is configured, the **.gitignore** and **.ohpmignore** files do not take effect during source code HAR build. For details, see [Building in Debug Mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section197792874110). |
| exclude | String array | Optional | Files to be excluded in the HAR product, configured via glob patterns. NOTE: The **oh-package.json5** files are still included in the HAR product even when listed in the **exclude** field.After the **exclude** field is configured, the **.gitignore** and **.ohpmignore** files do not take effect during source code HAR build. For details, see [Building in Debug Mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section197792874110). |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| basePackage | String | Optional | Relative path to the .abc file of the bytecode HAR that requires customization. After configuration, the file with the same name in the target .abc file can be replaced during compilation to enable custom modification of the bytecode HAR. For specific instructions, see [Customizing and Modifying Partial Source Code in a Bytecode HAR](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-har#section6668121013306). |

Example configuration:

```
"buildOption": {
  "packingOptions": {
    "asset": {
      "include": ["./src/router.json5", "router.json5"],
      "exclude": ["./config/*"]
    },
    "customizedOptions": {
      "basePackage": "./basePackage/modules.abc",
    },
  }
}
```

#### removePermissions

Redundant permissions in the dependency package to be deleted during compilation of the HAP/HSP module. The permissions of the module will not be deleted. The value is an object array.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| name | String | Mandatory | Name of the permission to be deleted, which must be listed in **requestPermissions** in the **module.json** file of the dependency package. |

Example configuration:

```
"buildOption": {
  "removePermissions": [
    {
      "name": "ohos.permission.ABILITY_BACKGROUND_COMMUNICATION"
    },
    {
      "name": "ohos.permission.ACCELEROMETER"
    }
  ]
}
```

#### compression

Texture compression parameters for preset image resources in the project.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [media](#section1915545641714) | Object | Optional | Configuration for texture compression of images in the **media** folder of the resource directory. |
| [filters](#section185719543186) | Object array | Optional | File filtering configuration. NOTE: During compilation, image files are traversed and matched against the filter conditions. If a match is found, that image is processed. When both project-level and module-level filters are configured, the module-level conditions are matched first. If a match is successful at the module level, the project-level conditions are ignored. If no match is found at the module level, the process continues with the project-level conditions. |

#### media

Configuration for texture compression of images in the **media** folder of the resource directory.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| enable | Boolean | Optional | Whether to enable texture compression for images in the **media** folder. **true**: enabled.**false** (default): disabled NOTE: On Linux, ensure that the [libGL1 library is installed](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section1478651816216).Texture compression will change file names and contents of images, which can cause display issues with [layered icons](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor#layereddrawabledescriptor) and during secondary editing. Use **filters** to exclude these files to avoid potential issues. |

#### filters

File filtering configuration.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| [method](#table1568916396220) | Object | Mandatory | Method of texture compression. |
| [files](#table19762944112414) | Object | Optional | Files to be compressed. This field is used together with the **exclude** field. |
| [exclude](#table6219104952519) | Object | Optional | Files to exclude from compression in **files**. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| type | String | Mandatory | Conversion type. **astc**: adaptive scalable texture compression. It is a GPU-friendly texture format that allows for faster display on devices with less memory usage.**sut**: super compression for texture, which allows for faster display on devices with less memory usage. Compared with **astc**, it offers a higher compression ratio and less ROM usage. |
| blocks | String | Mandatory | Extended parameter of the **astc** or **sut** conversion type, which determines the image quality and compression ratio. Currently, only **"4x4"** is supported. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| path | String array | Optional | Filter condition for path matching. The value must be in glob patterns and be a relative path. |
| size | Two-dimensional array | Optional | Filter condition for size matching. The format is [min,max], which indicates files sized from **min** to **max**. Values can be numbers, strings, or strings with units (case-insensitive), for example, **[0, '1k']**.Units are defined as follows: K/k = 1024; M/m = 1024 × 1024; G/g = 1024 × 1024 × 1024; T/t = 1024 × 1024 × 1024 × 1024.The maximum value in a range can be omitted, signifying infinity, for example, **['3K']**. |
| resolution | Two-dimensional array | Optional | Filter condition for resolution matching. Example configuration: resolution:[ [ { width:32, height:32 }, // Minimum width and height { width:64, height:64 }, // Maximum width and height ], // Images with resolutions between 32 × 32 and 64 × 64 [ { width:200, height:200 }, // Minimum width and height // The second value here is omitted, indicating the maximum width and height is infinite. ], // Images with resolutions greater than 200 × 200 ] **width** and **height** must be numeric values.The maximum width and height can be omitted, signifying infinity. |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| path | String array | Optional | Same as **files/path**. |
| size | Two-dimensional array | Optional | Same as **files/size**. |
| resolution | Two-dimensional array | Optional | Same as **files/resolution**. |

Example configuration:

```
"buildOption": {
  "resOptions": {
    "compression": {
      "media": {
                "enable": true // Set whether to enable texture compression for media images.
      },
              // File filter for texture compression, which is optional. If it is not specified, texture compression is performed on all images in the resource directory.
      "filters": [
        {
          "method": {
                    "type": "sut", // Conversion type.
                    "blocks": "4x4" // Extended parameter of the conversion type.
          },
                  // Specify the files to be compressed. Only the files that meet all conditions and are not filtered by exclude can be compressed.
          "files": {
                    "path": ["./**/*"], // Specify all files in the resource directory.
                    "size": [[0, '10k']], // Specify files smaller than 10 KB.
                    // Specify images with a resolution less than 2048 x 2048.
            "resolution": [
              [
                        { "width": 0, "height": 0 }, // Minimum width and height.
                        { "width": 2048, "height": 2048 } // Maximum width and height.
              ]
            ]
          },
          // Exclude files that do not need to be compressed. Only files that meet all filter conditions are excluded.
          "exclude": {
                    "path": ["./**/*.jpg"], // Filter out all .jpg files.
                    "size": [[0, '1k']], // Filter out files smaller than 1 KB.
                    // Filter out images with a resolution less than 1024 x 1024.
            "resolution": [
              [
                        { "width": 0, "height": 0 }, // Minimum width and height.
                        { "width": 1024, "height": 1024 } // Maximum width and height.
              ]
            ]
          }
        }
      ]
    }
  }
}
```

#### buildModeBinder

Binding between the build mode (such as **debug** and **release**) and build configuration (**buildOption**). You can combine different build configurations and targets and bind them to the corresponding build mode. If **buildModeBinder** is not configured, see [Rules for Combining Build Options](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section1727865610255) for the default binding policy.

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| buildModeName | String | Optional | Build mode name, which needs to be defined in the project-level **buildModeSet**. |
| [mappings](#table4672142011561) | Object array | Optional | One-to-one mapping between targets and build configurations (**buildOption**). |

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| targetName | String | Optional | Target name. |
| buildOptionName | String | Optional | Name of the build configuration (**buildOption**). |

Example configuration:

```
"buildModeBinder": [
  {
    "buildModeName": "debug",
    "mappings": [
      {
        "targetName": "default",
        "buildOptionName": "release"
      }
    ]
  }
]
```
