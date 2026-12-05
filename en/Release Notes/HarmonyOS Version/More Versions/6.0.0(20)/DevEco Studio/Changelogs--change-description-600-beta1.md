---
title: "Changelogs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/change-description-600-beta1
fileName: change-description-600-beta1
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > DevEco Studio"
updated: "2026-09-14 03:12:08"
---
# Changelogs

#### Changes Introduced in DevEco Studio 6.0.0 Beta3

#### Hot Reload No Longer Supports the Initial Addition or Complete Removal of the this Variable Within Arrow Functions

After DevEco Studio is upgraded to 6.0.0 Beta3 or later, an error will be thrown during hot reload if you perform an initial addition or a complete removal of the **this** variable within an arrow function.

**Change Impact**

Hot reload no longer supports the initial addition or complete removal of the **this** variable within arrow functions.

For example, if you write the following code:

```
// test.ets
class Foo {
  str: string = "this is string"
  test() {
    let a = () => {
      console.log(this.str)
    }
    a()
  }
}
let foo = new Foo()
```

Use the hot reload mode for debugging. During debugging, modify the code as follows:

```
class Foo {
  str: string = "this is string"
  test() {
    let a = () => {
      console.log("this is change")
    }
    a()
  }
}
let foo = new Foo()
```

Applying hot reload will trigger the following error:

```
compile error: 10706001 Unsupported Change in Hot Reload 
compile error: Error Message: Found lexical variable added or removed in 'xxxxx', not supported! 
compile error: [Patch] Found unspported change in file, will not generate patch!
```

**Adaptation Guide**

If you need to add the **this** variable for the first time or completely remove it from an arrow function during hot reload, you must recompile the project and perform debugging.

#### Changes Introduced in DevEco Studio 6.0.0 Beta1

#### Language Switching Changes and Plugin Incompatibility After DevEco Studio Platform Upgrade

Following the base platform upgrade to IntelliJ 2024.3.3 in DevEco Studio 6.0.0 Beta1, the mechanism for switching languages has changed and certain plugins may no longer be functional.

**Change Impact**

1. New language plugin mechanism: In previous versions, the interface language depends on the manual enablement or disablement of language plugins in the Plugins tab. In the new version, the Chinese language plugin is built-in and enabled by default, and the method for switching the display language is updated.
2. Plugin incompatibility: Plugins that have not been updated to support IntelliJ 2024.3.3 may become unavailable for use.

**Adaptation Guide**

1. To switch the display language of DevEco Studio, navigate to the menu bar and go to File > Settings... > Appearance & Behavior > System Settings > Language. Select Chinese, click Apply, and then click Restart in the pop-up dialog to apply the change.
2. Replace your current plugins with versions are compatible with the IntelliJ 2024.3.3 platform.

#### ArkTS Log Location Adjustment

After DevEco Studio is upgraded to 6.0.0 Beta1 or later, the ArkTS log location is changed as follows.

| **Scenario** | **Hvigor Log Parameter** | **Output Location** | **ArkTS Log Info (Before)** | **ArkTS Log Info (After)** |
| --- | --- | --- | --- | --- |
| ArkTS error | --info | stdout | null | info |
| stderr | info, warn, error | warn, error |  |  |
| --warn | stdout | null | null |  |
| stderr | info, warn, error | warn, error |  |  |
| --error | stdout | null | null |  |
| stderr | info, warn, error | error |  |  |
| Successful compilation | --info | stdout | info, warn | info |
| stderr | error | warn, error |  |  |

**Change Impact**

When you specify the log level via the [level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-set-options#section85176471028) field in the **hvigor-config.json5** file or using the [command line](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline#section682961710111), printed logs at different levels will change as follows:

- ArkTS error scenarios:
  - --info: The info logs are redirected from stderr to stdout.
  - --warn: The info logs are no longer printed.
  - --error: The info and warn logs are no longer printed.
- Successful compilation scenarios:
  - The ArkTS warn logs are redirected from stdout to stderr.

**Adaptation Guide**

Find the updated log location according to the preceding table and perform adaptation.

#### Gradle Version Change for ArkUI-X Projects

After DevEco Studio is upgraded to 6.0.0 Beta1 or later, ArkUI-X projects created with earlier versions will encounter build failures.

**Change Impact**

If an ArkUI-X project is created using a version earlier than DevEco Studio 6.0.0 Beta1, upgrading to Beta1 or later will cause the compilation to fail. The process will terminate with the following error message: "Could not open settings generic class cache for settings file".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/lbPSeRo8Ql-9YRIAZbrYKA/en-us_image_0000002391137566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130352Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D9C9E86F3050DBB9499B54D0CD7EF0617D60778144AC9F4B4EBF7679FBC388E)

**Adaptation Guide**

- Method 1: Upgrade the Gradle version.
  Modify **distributionUrl** in **gradle-wrapper.properties** to upgrade Gradle to 8.4.
  ```
  distributionUrl=https\://repo.huaweicloud.com/gradle/gradle-8.4-bin.zip
  ```

- Method 2: Specify JDK 17.
  If JDK 17 is installed, you can use the **org.gradle.java.home** variable in the **gradle.properties** file to specify Java 17.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/e-ZDddwOQYCxEvj0dZKlSQ/en-us_image_0000002457140953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130352Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE523F719AEE0B3A06C893EE360B014DB9E95D23AA6502E7E1D4B7AA6ED7818E)
