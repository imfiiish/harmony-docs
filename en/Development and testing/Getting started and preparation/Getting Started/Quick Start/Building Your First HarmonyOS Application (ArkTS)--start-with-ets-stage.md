---
title: "Building Your First HarmonyOS Application (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/start-with-ets-stage
fileName: start-with-ets-stage
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Quick Start"
updated: "2026-12-02 11:47:02"
---
# Building Your First HarmonyOS Application (ArkTS)

To ensure optimal results, this guide uses [DevEco Studio 26.0.0 Release](https://developer.huawei.com/consumer/en/download/) as an example.

#### Creating an ArkTS Project

1. If you are opening DevEco Studio for the first time, click **Create Project**. If a project is already open, choose **File** > **New** > **Create Project** from the menu bar.
2. Select **Application** development (this topic uses application development as an example; for [Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/glossary#atomic-service) development, select **Atomic Service**), select the **Empty Ability** template, and click **Next** to proceed to the next configuration step.
  To develop native projects, select the Native C++ template. For details about how to use templates, see [Introduction to Project Templates](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-template).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/q83v_xocRJ21E6SG5vKFyw/en-us_image_0000002800268546.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC261328D7B31B8A3A34FCB7DAC0E6819F84CB88A84E26647BE0AB4CF87B70B8)
3. On the **Create Project** page, choose **26.0.0** as an example of **Compatible SDK**, which specifies the earliest compatible API version. Retain the default values for other parameters.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/aw4hC6kOS860RZ5-MtVCtQ/en-us_image_0000002800108608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=A21038F4B97F6F87FCE90AF07D33FE003CB323F6EFD993089E0D96AE5832B9FC)
4. Click **Finish**. DevEco Studio will automatically generate the sample code and resources that match your project type. Wait until the project is created.

#### ArkTS Project Directory Structure (Stage Model)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/nsmttbwITEymhwwp-9VihQ/en-us_image_0000002828548503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=C793F0EA72F62D1F974E294180792FE84C9478F0332CCAF8A4592343EE2153E3)

- **AppScope > app.json5**: global configuration information of the application. For details, see [app.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file).
- **entry**: HarmonyOS project module, which is built into a [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) package.
  - **src > main > ets**: a collection of ArkTS source code.
  - **src > main > ets > entryability**: entry to your application/service.
  - **src > main > ets > entrybackupability**: the capability to back up and restore data.
  - **src > main > ets > pages**: pages included in your application/service.
  - **src > main > resources**: a collection of resource files used by your application/service, such as graphics, media, strings, and layout files. For details about resource files, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).
  - **src > main > module.json5**: configuration file of the [module](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-glossary#module) This file describes the global configuration information of the application/service, the device-specific configuration information, and the configuration information of the HAP file. For details, see [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
  - **build-profile.json5**: current module information and build configuration options, including **buildOption** and **targets**.
  - **hvigorfile.ts**: module-level build script.
  - **obfuscation-rules.txt**: obfuscation rule file. With the obfuscation feature enabled, the code will be compiled, obfuscated, and compressed during builds in release mode to protect code assets. For details, see [Using Obfuscation for Code Hardening](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation).
  - **oh-package.json5**: describes the bundle name, version, entry file (type declaration file), and dependencies.
- **oh_modules**: third-party library dependency information.
- **build-profile.json5**: project-level configuration information, including **signingConfigs** and **products**. Under **products**, you can configure the current operating environment, with HarmonyOS as the default.
- **hvigorfile.ts**: project-level build script.
- **oh-package.json5**: global configuration, including **overrides**, **overrideDependencyMap**, and **parameterFile**.

#### Building the First Page

1. Use the **Text** component.
  After the project synchronization is complete, in the **Project** window, choose **entry** > **src** > **main** > **ets** > **pages** to open the **Index.ets** file, and change the page layout from relative layout (**RelativeContainer**) to linear layout (**Row**/**Column**).
  In this document, the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) and [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) components are used to create a layout for the page where text/button is used for page redirection or return. For more complex element alignment scenarios, you can use the [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer) component for layout. For details about how to select and use UI layouts, see [Layout Selection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-overview#layout-selection).
  The sample code in the **Index.ets** file is shown below:
  ```
  // Index.ets
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
2. Add a **Button** component.
  On the default page, add a **Button** component to respond to the **onClick** events and implement redirection to another page. The sample code in the **Index.ets** file is shown below:
  ```
  // Index.ets
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          // Add a button to respond to the onClick events.
          Button() {
            Text('Next')
              .fontSize(30)
              .fontWeight(FontWeight.Bold)
          }
          .type(ButtonType.Capsule)
          .margin({
            top: 20
          })
          .backgroundColor('#0D9FFB')
          .width('40%')
          .height('5%')
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
3. On the toolbar in the upper right corner of the editing window, click **Previewer**. Below is how the first page looks in the Previewer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ZiS7tdpiQu2fDsv6bODpvg/en-us_image_0000002828668429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=F84E07A8ADAA37C22815B107EF4FA184706A3930E48BB3B0DF4012368D4DE22C)

#### Building the Second Page

1. Create the second page.
  - Creating the second page file: In the **Project** window, choose **entry > src > main > ets**, right-click the **pages** folder, choose **New > ArkTS File** from the shortcut menu, name the page **Second**, and press **Enter**. Below shows the directory structure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/6iCz3_S-R2SWOIO61t6FdA/en-us_image_0000002800268548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=5866439F27A0A5EF4AB7C4F2976DC95D8C50615D2C20339F89AD13C0EFC956E1)
    You can also right-click the **pages** folder, choose **New** > **Page** > **Empty Page**, name the page **Second**, and click **Finish**. In this way, there is no need to manually configure the route for the second page (described below).
  - Configuring the route for the second page: In the **Project** window, choose **entry** > **src** > **main** > **resources** > **base** > **profile**. In the **main_pages.json** file, set the route for the second page **pages/Second** under **src**. For example:
    ```
    {
      "src": [
        "pages/Index",
        "pages/Second"
      ]
    }
    ```
2. Add **Text** and **Button** components.
  Add **Text** and **Button** components and set their styles, as you do for the first page. The following is an example of the **Second.ets** file:
  ```
  // Second.ets
  @Entry
  @Component
  struct Second {
    @State message: string = 'Hi there';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button() {
            Text('Back')
              .fontSize(30)
              .fontWeight(FontWeight.Bold)
          }
          .type(ButtonType.Capsule)
          .margin({
            top: 20
          })
          .backgroundColor('#0D9FFB')
          .width('40%')
          .height('5%')
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```

#### Implementing Page Redirection

The navigation between pages can be implemented through the [page router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router). which finds the target page based on the page URL.

To achieve better transition effects, you are advised to use [Component Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation).

1. Implement redirection from the first page to the second page.
  In the **Index.ets** file of the first page, bind the **onClick** event to the **Next** button so that clicking this button redirects the user to the second page. The sample code in the **Index.ets** file is shown below:
  ```
  // Index.ets
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          // Add a button to respond to the onClick events.
          Button() {
            Text('Next')
              .fontSize(30)
              .fontWeight(FontWeight.Bold)
          }
          .type(ButtonType.Capsule)
          .margin({
            top: 20
          })
          .backgroundColor('#0D9FFB')
          .width('40%')
          .height('5%')
          // Bind the onClick event to the button so that clicking the button redirects the user to the second page.
          .onClick(() => {
            console.info(`Succeeded in clicking the 'Next' button.`)
            // Obtain UIContext.
            let uiContext: UIContext = this.getUIContext();
            let router = uiContext.getRouter();
            // Redirect to the second page.
            router.pushUrl({ url: 'pages/Second' }).then(() => {
              console.info('Succeeded in jumping to the second page.')
  
            }).catch((err: BusinessError) => {
              console.error(`Failed to jump to the second page. Code is ${err.code}, message is ${err.message}`)
            })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
2. Implement redirection from the second page to the first page.
  In the **Second.ets** file of the second page, bind the **onClick** event to the **Back** button so that clicking this button redirects the user back to the first page. The sample code in the **Second.ets** file is shown below:
  ```
  // Second.ets
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Second {
    @State message: string = 'Hi there';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button() {
            Text('Back')
              .fontSize(30)
              .fontWeight(FontWeight.Bold)
          }
          .type(ButtonType.Capsule)
          .margin({
            top: 20
          })
          .backgroundColor('#0D9FFB')
          .width('40%')
          .height('5%')
          // Bind the onClick event to the Back button so that clicking the button redirects the user back to the first page.
          .onClick(() => {
            console.info(`Succeeded in clicking the 'Back' button.`)
            // Obtain UIContext.
            let uiContext: UIContext = this.getUIContext();
            let router = uiContext.getRouter();
            try {
              // Back to the first page.
              router.back()
              console.info('Succeeded in returning to the first page.')
            } catch (err) {
              let code = (err as BusinessError).code;
              let message = (err as BusinessError).message;
              console.error(`Failed to return to the first page. Code is ${code}, message is ${message}`)
            }
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
3. Open the **Index.ets** file and click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/c-Gnq6A3Rhq1-TwN1DLP_A/en-us_image_0000002800108610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEE131FE58E3B7F5D683303BE309870CEB14081265358BABDE5CB5BC8B5F641B) button in the previewer to refresh the file. The following figure shows an example.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/IMYQPHYlR3KPf3mg_1UoEQ/en-us_image_0000002828548505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=A70BC066063C618F3E1E09380DFD7C716198B155160754FC36C2DA5C1B9EF853)

#### Running the Application on a Real Device

1. Connect a real device running HarmonyOS to your computer. For details, see [Running Your App on a Local Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device).
2. Choose **File** > **Project Structure...** > **Project** > **Signing Configs** and select **Automatically generate signature**. When prompted, click **Sign In** to log in. Then the system will automatically sign your app/atomic service. For details, see [Configuring a Debug Signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing). The following figures show the effects.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/IcQZl-MEQiWYYmlme0V6VQ/en-us_image_0000002828668431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E167F6EDCA55D15DD42428221F55FD153A72E24974C4BEAD8AFEDB45EF6F712)
3. On the toolbar in the upper right corner of the editing window, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/mLGxieGFR6mH3JJd4hirNA/en-us_image_0000002800268550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=4476C4320944043FF2D21239F394D32560BB70DC2209A9D0C40184449D45A6D4). The following figure shows an example.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/N4Qcc9iBQmGRAGRFjzpDfQ/en-us_image_0000002800108612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130645Z&HW-CC-Expire=31536000000&HW-CC-Sign=26449973568F078D4AD5A108E4F3F0E927259C338CB48B65EAA89C928E8332EF)

Congratulations! You have successfully built your first HarmonyOS application based on ArkTS. Feel free to explore more HarmonyOS features!
