---
title: "Releasing an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/release-atomic-service
fileName: release-atomic-service
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process"
updated: "2026-11-19 02:50:11"
---
# Releasing an Atomic Service

The basic process of releasing an atomic service is as follows:

1. Understand the requirements in [Atomic Service Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50129) and complete the self-check before release.
2. [Package the version to release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app).
3. (Optional) Before officially releasing your atomic service, release a beta version to gather real-world user feedback, identify potential issues, and make informed improvements.
4. Complete atomic service filing.
5. [Release the atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-0000002327731065).
  When releasing an atomic service, you can set whether to encrypt the distributed software package. Since atomic service packages are small in size, if a package is encrypted, the decryption operation during startup greatly affects the startup duration. To ensure quick startup of atomic services, you are advised not to encrypt atomic service packages unless otherwise required.

#### Configuring a Signature for Your Atomic Service

For the initial run of an atomic service, you must configure the certificate signature. For details, see [Preparing for Atomic Service Development](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation#section42841246144813).

Certificates used during development and debugging cannot be used for atomic service release. The process for requesting a certificate for atomic service release is similar to that for app development. Refer to [Releasing an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-guide-0000002293651514) to obtain a release certificate.

Modify the **build-profile.json5** file and add the release certificate signature.

Debug and release certificates cannot be used interchangeably.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/NMHJPWTYS3immAY3VOU3UA/en-us_image_0000002789195652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=81FB6D12DA21A027DF07D41A5BEA1526F1FB0D894ADFCEE4AC2D852CAF328B33)

#### Modifying the Default Title, Icon, and Splash Screen of an Atomic Service

- To modify the atomic service description and title:
  Navigate to the project's **entry/src/main/resources/** directory and modify the following fields in **zh-CN/element/string.json** and **base/element/string.json** files:
  - **EntryAbility_desc**: atomic service description
  - **EntryAbility_label**: atomic service title
- To modify the atomic service icon:
  The 512 × 512 icon generated using [Image Asset](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation) must be placed in the **AppScope/resources/base/media/app_icon.png** path. Failure to do so will result in rejection during the release review.

#### Building a Release Package

A release package requires a [release signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section793484619307). After creating the signature, modify **app.signingConfigs** in the **build-profile.json5** file to add a signature named **release**.

To build a release package in DevEco Studio:

1. Click the ASCF Toolkit settings button and set **Build Mode** to **release**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/MK3PEXGsRT-TBphlVpLxaw/en-us_image_0000002818195117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8C4C6E524F271A5A9F2CACBEEE7CE7552F9FF6A02AF4416FD6D9B7BFB104588)
2. Choose **Build** > **Build Hap(s)/APP(s)** > **Build APP(s)** to build the release package. The build result is stored in the **build** directory. For details about how to release the atomic service, see [Release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/BgLNWSF-QwG7FZG04S0Ypw/en-us_image_0000002789035716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=B155197C187A0B53CE1D47E76273270B6740BBAC56B72EE9E3176E6839672A32)

#### Using the ASCF Toolkit Command to Build a Release Package

Navigate to the ASCF project directory and use the following command to build:

```
ascf build assembleApp
```

#### Optimizing the Package Size to Meet Release Requirements

The single package of an atomic service must not exceed 2 MB, and the total package size must not exceed 10 MB. Therefore, you need to optimize the package size before release. Note that there is no size limit for the debug package.

1. Atomic services support [package splitting](https://developer.huawei.com/consumer/en/doc/atomic-ascf/develop-subpackages) and [asynchronous package splitting](https://developer.huawei.com/consumer/en/doc/atomic-ascf/asynchronous-subcontracting) to reduce the size of a single package.
2. Atomic services support the package composition analysis feature. Running the **ascf compile . -c -m --analyzeBundle** command will generate analysis results for package dependencies and the size of each subpackage.
  The package may be compressed during build. Always use the final package size or the result of the size check during upload as the authoritative basis for compliance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/T4dlnv90SVSI3MZk42GMkw/en-us_image_0000002818315051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=506B948D5DAB27B648ABB1C3C62A260AD20C5EF2C3DA1CD4427CC9D85041DF3E)
3. Click the address to open the browser and view the report.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/CnMEuBLiRoSvn3sM-25Uuw/en-us_image_0000002789195654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC76C2E0ECFCD52C2B2C83A546E08D75C6A7BDFFE5C06EBB8CFF20839CE7D199)

#### Package Size Optimization Suggestions

1. Use system-provided APIs and features whenever possible to reduce dependencies on third-party libraries.
2. Upload resource files such as images and videos to the cloud for storage to avoid packaging them and minimize package size. Use compressed formats like WebP for local files.
