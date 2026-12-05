---
title: "How do I import a third-party library in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-21
fileName: faqs-ndk-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-11-11 07:46:01"
---
# How do I import a third-party library in ArkTS?

**Solution**

To reference a third-party library in ArkTS, you must have **xxx.so**, **index.d.ts**, and **oh-package.json5**. You can find **index.d.ts** and **oh-package.json5** in the C++ template or create them manually. In the **oh-package.json5** file in the root directory of the module to be called, declare the root directory of the third-party library. Then, use the import statement to reference the third-party library declared in **oh-package.json5**. Note that only the .so library that is adapted for the native environment can be referenced in this way. When building the .so library, you need to implement the service functions, register the native functions, and provide the native interface file **index.d.ts** and configuration file **oh-package.json5**.

1. Move the .so file to the directory of the corresponding architecture in the libs folder. In a pure ArkTS project, move the libc++\_xxx.so file generated during third-party library compilation to this directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/lYaQVBdwRRqH04JxN2yz9w/en-us_image_0000002592204384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7738238011F869D1ECE4711C1BB3693E32EF9EBBD2F04945694C0D1B51FBFF3)
2. Create a directory in src/main/cpp/types and place index.d.ts and oh-package.json5 to the directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/eqU2q1q9R7e2VrpiQJ-urQ/en-us_image_0000002592364306.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CFF80645E8A8D749558151F01E965A2010622BB8DEC2EB9984B0B82F74DA193)
3. In the oh-package.json5 file of the module, declare the root directory of the third-party library.
  ```
  "dependencies": {
    "libimportthirdpartylibraries.so": "file:./src/main/cpp/types/libimportthirdpartylibraries",
    "libapplication.so": "file:./src/main/cpp/types/libapplication"
  },
  ```
4. Reference and call the dependencies declared in oh-package.json5 in the code.
  ```
  import testNapi from 'libimportthirdpartylibraries.so';
  import myNapi from 'libapplication.so';
  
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
            .onClick(() => {
              console.info(`MyTest NAPI 2 + 3 = ${myNapi.add(2, 3)}`);
              console.info(`MyTest NAPI 2 - 3 = ${testNapi.sub(2, 3)}`);
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```

Check the execution result.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/kphzcj6URSCvTnM4hhTDyA/en-us_image_0000002622843819.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4B1A654BA1D28DE32AFC68127472674071CF2565C864F97C67F1571AA3F7AF8)

**Reference**

[Referencing a Third-Party .so Library on the ArkTS Side](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls#referencing-a-third-party-so-library-on-the-arkts-side)
