---
title: "Creating an Application Clone"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone
fileName: app-clone
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Typical Scenarios Development"
updated: "2026-12-02 11:47:03"
---
# Creating an Application Clone

Application clone allows multiple instances of the same application to be installed on one device, enabling simultaneous login and independent operation for multiple accounts. When users log in with two different accounts to a social media or a game application simultaneously, they do not have to switch accounts, reducing frequent logins.

After an application is cloned, multiple applications with the same icon are displayed on the home screen. An application with a lower corner mark is a cloned application.

Relationship between the main application and the cloned application:

- These two applications share the same program. For example, when the main application is updated, the cloned one is synchronously updated, including icon, label, and new features.
- Both applications are independent of each other in terms of feature enabling, related configurations, and data.
- When the main application is uninstalled, all cloned applications will also be uninstalled. However, uninstalling a cloned application does not affect the main application.

The following figure shows the effect of cloned applications.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/uzFz7-yHQ2qHlL5hmTis6Q/en-us_image_0000002800108616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=B41A1B3E7D79114DD419ADCDFF91B2BE2E2751D89D2EC02BA9D1AFA02B81AC6B)

#### Constraints

The input method application cannot create an application clone.

#### How to Develop

1. Configure the application clone.
  Configure the [multiAppMode](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#multiappmode) field in the **AppScope/application.json5** configuration file in the project. The code snippet is as follows:
  ```
  {
    "app": {
      // ...
      "multiAppMode": {
        "multiAppModeType": "appClone",
        "maxCount": 2
      }
    }
  }
  ```
2. Clone an application.
  - Build and package the configured project and install it on the device.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/hJgehyoUQS-ubDGlrkz8iw/en-us_image_0000002828548511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=B39EBF395FAFBE36972402D9770C7F584FF5057D25A0AF53ECB66DB12A626B88)
  - Choose **Settings** > **System** > **App Clone**, and tap **Create**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/tgL6g0OmTbGWWeAfwFKMYQ/en-us_image_0000002828668437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=701B8BB5F05F5D8BBA731DE900BFE0577E77B551E2D9E1EAC1630232C3AC0437)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/SJmPJ9SRTIaFKAg8tLfU1w/en-us_image_0000002800268556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=82072E7B2071A3A2C6C68A6036C08DF4ED2EA9E2D19337698B6162ECB946EACA)
  - Return to the home screen and check whether the application is cloned.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/LT4jJkatR_WcPp761Jl9dQ/en-us_image_0000002800108616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=2956D0AFBF38809E3292EE79365CF23F227275A742E30F77AE36103367FB2C7B)
    The three cloned applications in the figure are independent of each other in terms of process, running, data, and notification.
