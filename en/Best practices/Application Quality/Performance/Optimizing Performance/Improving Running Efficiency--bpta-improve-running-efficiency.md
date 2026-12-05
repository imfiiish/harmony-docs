---
title: "Improving Running Efficiency"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-improve-running-efficiency
fileName: bpta-improve-running-efficiency
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:54"
---
# Improving Running Efficiency

During development, you can optimize some code snippets that affect performance to improve running efficiency. The following summarizes some high-performance writing methods and suggestions.

#### Variable Declaration

- For variables that will not be changed at the initial stage, use const to declare constants. Constants include basic types and reference types. const ensures that the address does not change, which greatly reduces value assignment errors caused by misoperations to avoid changing the original logic and detects errors in time during editing.
- For the number type, the compiler distinguishes the int and double types during optimization. When initializing a variable of the number type, you need to specify the number type. Initialize the variable to 0 if it is expected to be an integer and to 0.0 if it is expected to be a decimal. Do not initialize a variable of the number type to undefined or null.
- ESObject is mainly used for type annotation in ArkTS and TS/JS cross-language calling scenarios. In non-cross-language calling scenarios, using ESObject will introduce unnecessary cross-language calls, causing extra performance overhead. Therefore, you are advised to reduce the use of ESObject in non-cross-language calling scenarios and introduce explicit types for annotation.

#### Property Access

- In scenarios where higher performance is required, you are advised to reduce property lookups for variables by storing global variables as local variables, because local variables are accessed faster than global variables. Repeated access to the same variable causes unnecessary consumption, especially in loops, which affects performance greatly.
- In ArkTS, the private, protected, and public accessible modifiers are provided for the properties of the class structure. By default, the accessible modifier for a property is public. Appropriate accessible modifiers improve code security and readability.

#### Numerical Calculation and Data Structure

- Where only numerical operations are involved, use TypedArray. TypedArray is an array-like object that provides a mechanism for accessing raw binary data in a memory buffer. TypedArray can be used to improve data processing efficiency during image data processing and data computing for encryption and decryption. This is because TypedArray is implemented based on ArrayBuffer and can greatly improve performance.
- Select a proper data structure to improve operating efficiency. For example, use Record as a temporary container to process property access logic, or use HashMap to implement quick data read and write operations on key values. HashMap is a high-performance container class provided by ArkTS. It is implemented using a red-black tree at the bottom layer for efficient data read and write operations.

#### Reducing Excessive export * in the Same File and Applying Lazy Loading

- Dependent module parsing uses the depth-first traversal mode. The system searches for the module from the first import statement in the entry file to the last module that does not have any import statement. After the export variables of the module are connected, the system returns to the upper-level module to continue this step. Therefore, reduce excessive export * in the same file to shorten the time consumed during dependent module parsing and file execution.
- When there are many exposed functions or variables in the utility class, you are advised to use variables as required and apply lazy loading. This can reduce the execution time of the .ets file in this phase, that is, reduce the initialization process of all export variables in the file.

#### Improving Running Efficiency Through Path Expansion

In traditional HAR import, even if only a single variable in the HAR is required, the loading and execution of all modules in the dependency chain are triggered, causing performance waste. The ArkTS compiler provides the **expandImportPath** ([project-level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section111543473013) and [module-level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section8368152412552)) configuration item. By modifying the configuration item, the compiler converts the indirect package name import to the precise file path import, and skips the intermediate modules. This optimization eliminates redundant module parsing and initialization and reduces unnecessary resource consumption in the cold start phase.

Import path expansion skips the execution of intermediate modules. If the service logic depends on the order of module execution, modifications might lead to service exceptions. For details, see the [side effects of import path expansion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-module-side-effects#side-effects).

#### Scenario Case

Without path expansion

In the following example, even if only the **typeNum** variable is used, all associated modules (such as **Animals.ets**) are still loaded and executed when the HAR is imported using **import**, which brings unnecessary performance overhead.

```
// entry\src\main\ets\pages\Index.ets
// Before optimization: Namespace Import
import { hilog } from '@kit.PerformanceAnalysisKit';
import * as library from 'library';

hilog.info(0x0000, 'testTag', 'library.typeNum is %{public}d', library.typeNum);

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('HelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          this.message = 'Welcome';
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

```
// library\src\main\ets\Animals.ets
import { hilog } from '@kit.PerformanceAnalysisKit';

export * from './Birds';

export * from './Fish';

export * from './Mammals';

export * from './TypeNum';

hilog.info(0x0000, 'testTag', 'library Animals.ets execute.');
```

```
// library\src\main\ets\Birds.ets
import { hilog } from '@kit.PerformanceAnalysisKit';

export const birds: string = 'Butterflies';

hilog.info(0x0000, 'testTag', 'library Birds.ets execute.');
```

```
// library\src\main\ets\Fish.ets
import { hilog } from '@kit.PerformanceAnalysisKit';

export const fish: string = 'carp';

hilog.info(0x0000, 'testTag', 'library Fish.ets execute.');
```

```
// library\src\main\ets\Mammals.ets
import { hilog } from '@kit.PerformanceAnalysisKit';

export const mammals: string = 'cat';

hilog.info(0x0000, 'testTag', 'library Mammals.ets execute.');
```

```
// library\src\main\ets\TypeNum.ets
import { hilog } from '@kit.PerformanceAnalysisKit';

export const typeNum: number = 4;

hilog.info(0x0000, 'testTag', 'library TypeNum.ets execute.');
```

```
// library\Index.ets
export { MainPage } from './src/main/ets/components/MainPage';

export * from "./src/main/ets/Animals";
```

Add the following module dependency library to the **oh-package.json** file:

```
// entry\oh-package.json5
"dependencies": {
  "library": "file:../library"
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/acn6IKKySbWvj0dSBKTyZw/en-us_image_0000002795404062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=05477539D5B247852B4B95E81918324E41128D72CA3259B0CE0061C45AFFBA2A)

With path expansion

You can configure the ([project-level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section111543473013) or [module-level](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section8368152412552)) **expandImportPath** to enable path expansion and change the import mode to **import { typeNum } from 'library'**. This enables the import statement in the source code to point to the actual definition file of the referenced symbol during compilation. As shown in the following figure, only **TypeNum.ets** is executed. The trace comparison before and after the modification shows that the cold start performance is improved.

```
// entry\src\main\ets\pages\Index.ets
// After optimization: Named Space Import
import { hilog } from '@kit.PerformanceAnalysisKit';
import { typeNum } from 'library';

hilog.info(0x0000, 'testTag', 'library.typeNum is %{public}d', typeNum);

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('HelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          this.message = 'Welcome';
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/LzaDt98rQAyNWEygMnSFDA/en-us_image_0000002795564006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDF912394C9B37E4E66BE67B30C2166CE63C6013DDD9790729C1BADE059D21A8)
