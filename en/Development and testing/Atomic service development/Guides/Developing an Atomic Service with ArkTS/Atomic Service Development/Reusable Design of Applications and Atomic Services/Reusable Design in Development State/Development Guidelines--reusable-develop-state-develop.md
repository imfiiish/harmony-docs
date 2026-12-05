---
title: "Development Guidelines"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/reusable-develop-state-develop
fileName: reusable-develop-state-develop
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Reusable Design of Applications and Atomic Services > Reusable Design in Development State"
updated: "2026-11-19 02:50:19"
---
# Development Guidelines

This section describes the code reuse development process in a single-team scenario, where the atomic service bundle is split and the application supports on-demand loading.

1. Create an application project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/pQQOioLpS-yoO4BrdcMjbQ/en-us_image_0000002152570144.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=423F04A820630F9119512765E02E2BC38F95B480AEE94F6E5C82377121B09698)

1. Add an atomic service product to the build-profile.json5 file in the project root directory.
  ```
  {
      "name": "atomicServiceHsp",
      "compatibleSdkVersion": "5.0.0(12)",
      "bundleName": "com.atomicservice.5765880207853289681",
      "bundleType": "atomicService",
      "runtimeOS": "HarmonyOS"
  }
  ```
  Here **bundleName** should be replaced with the bundle name of the requested atomic service in AppGallery Connect.

1. Create a signature file for the atomic service product.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/AZNqV2idS1CUGRh0Wkoeqw/en-us_image_0000002152570148.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9EAB1E453E718F5A3EFEEEA820B918F212661CCA47A683A38DD2A8D13B70234)

1. Configure this signature file.
  ```
  {
      "name": "atomicServiceHsp",
      "signingConfig": "atomicServiceHsp",
      "compatibleSdkVersion": "5.0.0(12)",
      "bundleName": "com.atomicservice.5765880207853289681",
      "bundleType": "atomicService",
      "runtimeOS": "HarmonyOS",
      "icon": "$media:app_icon"
  }
  ```

1. Right-click the project's AppScope directory, create a resource directory named resourceAtomicServiceHsp for the atomic service product, and add the corresponding resource files for the atomic service's label and icon.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/P7BUpu1gTzOZmV52RkdvUg/en-us_image_0000002152570152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=326570D0CAAD747319B427B34AC44A1D4451136219C8ABE936FC222F1AD99B3F)

1. Configure the atomic service product's resource directory, label, icon, and version in the build-profile.json5 file at the project root.
  ```
  {
      "name": "atomicServiceHsp",
      "signingConfig": "atomicServiceHsp",
      "compatibleSdkVersion": "5.0.0(12)",
      "bundleName": "com.atomicservice.5765880207853289681",
      "bundleType": "atomicService",
      "runtimeOS": "HarmonyOS",
      "icon": "$media:app_icon",
      "label": "$string:app_name",
      "versionCode": 1000000,
      "versionName": "1.0.0",
      "resource": {
        "directories": [
          "./AppScope/resourceAtomicServiceHsp"
        ]
      }
  }
  ```

1. Change the product selected for the current project to the atomic service product (atomicServiceHsp).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/LR6PQI8ZRtet7HlbcWpX5Q/en-us_image_0000002188008989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C8EEA9DFABD162BA081E144DEFD6BFD4A913184457F60C61E4A2F9B68D15D82)

1. Create modules related to the atomic service.
  **atomicServiceHsp**: an entry module that serves as the entry point for the atomic service and contains a UIAbility.
  **hsp**: a shared module that hosts the implementation of the atomic service's home page and can be reused by applications.
  **subPkgHsp**: a shared module that hosts the atomic service's sub-bundle page (level-2 page) and can be reused by applications.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/XnbxAU0UQCS8dh6YATPaeQ/en-us_image_0000002188008993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=C05753512D2C53B9EAD3D8099EF2014DBD5EB7AD3149F45C51D61B4507CD85EE)

1. Implement all pages for the atomic service.
  Implement an empty page in the atomicServiceHsp module:
  ```
  // src/main/ets/pages/Index.ets
  @Entry
  @Component
  struct Index {
    pageStack : NavPathStack = new NavPathStack();
  
    build() {
      Navigation(this.pageStack){
      }
      .hideNavBar(true)
    }
  }
  ```
  Implement the atomic service home page in the hsp module:
  ```
  // src/main/ets/components/PageOneHsp.ets
  @Builder
  export function PageOneHspBuilder() {
    PageOneHsp()
  }
  @Component
  struct PageOneHsp {
    pathStack: NavPathStack = new NavPathStack()
    build() {
      NavDestination() {
        Column() {
          Button('Sub-bundle page').margin({ top: 20 })
        }
      }
      .title('Home page')
      .margin({ top: 100 })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
  Configure the [system routing table](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation#system-routing-table) in the hsp module's **resources/base/profile/router_map.json** file:
  ```
  {
    "routerMap": [
      {
        "name": "PageOneHsp",
        "pageSourceFile": "src/main/ets/components/PageOneHsp.ets",
        "buildFunction": "PageOneHspBuilder",
        "data": {
          "description" : "this is PageOne"
        }
      }
    ]
  }
  ```
  Configure the system routing table in the hsp module's **module.json5** file:
  ```
  {
    "module": {
      "name": "hsp",
      "type": "shared",
      "description": "$string:shared_desc",
      "routerMap": "$profile:route_map",
      "deviceTypes": [
        "phone",
        "tablet"
      ],
      "deliveryWithInstall": true,
    }
  }
  ```
  Implement the atomic service's level-2 page in the subPkgHsp module:
  ```
  // src/main/ets/components/SubPkgPageOneHsp.ets
  @Builder
  export function SubPkgPageOneHspBuilder() {
    SubPkgPageOneHsp()
  }
  @Component
  struct SubPkgPageOneHsp {
    pathStack: NavPathStack = new NavPathStack()
    build() {
      NavDestination() {
        Column(){
          Text('Sub-bundle page').margin({ top: 100 })
        }.width('100%').height('100%')
      }
      .title('Sub-bundle page')
      .margin({ top: 100 })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
  Configure the system routing table in the subPkgHsp module's **resources/base/profile/router_map.json** file:
  ```
  {
    "routerMap": [
      {
        "name": "SubPkgPageOneHsp",
        "pageSourceFile": "src/main/ets/components/SubPkgPageOneHsp.ets",
        "buildFunction": "SubPkgPageOneHspBuilder",
        "data": {
          "description" : "this is SubPkgPageOneHsp"
        }
      }
    ]
  }
  ```
  Configure the system routing table in the subPkgHsp module's **module.json5** file:
  ```
  {
    "module": {
      "name": "subPkgHsp",
      "type": "shared",
      "description": "$string:shared_desc",
      "routerMap": "$profile:route_map",
      "deviceTypes": [
        "phone",
        "tablet"
      ],
      "deliveryWithInstall": true,
    }
  }
  ```

1. Configure the atomic service bundle dependencies and preloading relationships, and implement cross-module page routing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/_HF3u0qIRFyNxQGUd6JZbg/en-us_image_0000002188008985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6A8B03F6EA9F992D5909D4F6746B4CA3FFA1715C3C57E4B1B0910E3E35A770A)
  - The atomicServiceHsp module's home page is empty, as its loading relies on the hsp module. Therefore, you need to configure the necessary dependencies in the atomicServiceHsp module's oh-package.json5 file. During distribution, the HAP built by the atomicServiceHsp module and the HSP from its dependent module are downloaded and installed at the same time.
  - Bundle splitting reduces the size of the atomic service bundle. Additionally, since the subPkgHsp module has no dependencies on other modules, there is no need to configure dependencies between it and the other two modules. During distribution, the HSP built from the subPkgHsp module can be downloaded and installed independently.
  - To avoid the 1-2 second delay in bundle loading when first navigating from the atomic service home page to its sub-bundle page, configure preloading for the subPkgHsp module in the atomicServiceHsp module's module.json5 file.
  Configure the dependency in the atomicServiceHsp module's **oh-package.json5** file:
  ```
  {
    "name": "atomicservicehsp",
    "version": "1.0.0",
    "description": "Please describe the basic information.",
    "main": "",
    "author": "",
    "license": "",
    "dependencies": {
      "hsp": "file:../hsp"
    }
  }
  ```
  Add the logic to automatically route to the hsp module's **PageOneHsp.ets** within the atomicServiceHsp module's **Index.ets**:
  ```
  // src/main/ets/pages/Index.ets
  @Entry
  @Component
  struct Index {
    pageStack : NavPathStack = new NavPathStack();
  
    build() {
      Navigation(this.pageStack){
      }.onAppear(() => {
        this.pathStack.pushPathByName("PageOneHsp", null, false);
      })
      .hideNavBar(true)
    }
  }
  ```
  Add logic to the hsp module's **PageOneHsp.ets** to route to the subPkgHsp module's SubPkgPageOneHsp page when the button is clicked:
  ```
  @Builder
  export function PageOneHspBuilder() {
    PageOneHsp()
  }
  @Component
  struct PageOneHsp {
    pathStack: NavPathStack = new NavPathStack()
    build() {
      NavDestination() {
        Column() {
          Button('Sub-bundle page').onClick(() => {
            this.pathStack.pushPathByName("SubPkgPageOneHsp", null, false);
          }).margin({ top: 20 })
        }
      }
      .title('Home page')
      .margin({ top: 100 })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
  Configure the preloading of the subPkgHsp module in the atomicServiceHsp module's **module.json5** file:
  ```
  "atomicService": {
    "preloads": [
      {
        "moduleName": "subPkgHsp"
      }
    ]
  },
  ```
  Once the above steps are completed, the atomic service development is finished. The following explains how to reuse the atomic service's code in an application.

1. To reuse the code, edit the build-profile.json5 file in the project root directory and use applyToProducts to apply both the atomic service hsp module and subPkgHsp module to the application's product (default).
  ```
  {
      "name": "hsp",
      "srcPath": "./hsp",
      "targets": [
          {
              "name": "default",
              "applyToProducts": [
                  "default",
                  "atomicServiceHsp"
              ]
          }
      ]
  },
  {
      "name": "subPkgHsp",
      "srcPath": "./subPkgHsp",
      "targets": [
          {
              "name": "default",
              "applyToProducts": [
                  "default",
                  "atomicServiceHsp"
            ]
          }
      ]
  }
  ```

1. Implement button-click navigation to the atomic service home page in the entry module's Index.ets:
  ```
  // Index.ets
  @Entry
  @Component
  struct Index {
    pageStack: NavPathStack = new NavPathStack();
    build() {
      Navigation(this.pageStack) {
        Column() {
          Button('Reuse code').onClick(() => {
            this.pathStack.pushPathByName("PageOneHsp", null, false);
          })
            .margin({ top: 20 })
        }
      }
      .title('Application home page')
    }
  }
  ```
  The above completes code reuse for both the application and atomic service during the development phase.
