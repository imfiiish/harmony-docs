---
title: "HAR包使用常见问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/package-structure-faq-0008
fileName: package-structure-faq-0008
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构 > 常见问题"
updated: "2026-11-19 01:48:39"
---
# HAR包使用常见问题排查

**Q：每次是否都要先打包成HAR包再引用？**

**A**：不需要每次先打包成HAR包再引用，可以直接引用源码，如entry模块需要依赖foo模块的源码方式如下。在需要引入本地模块源码的模块的oh-package.json5中设置源码依赖项，即entry模块的oh-package.json5中，添加如下配置：

```
"dependencies": {
    "foo": "file:path/to/foo"  // 此处也可以是以当前oh-package.json5所在目录为起点的相对路径
  },
```

**Q：是否可以将java或jar文件打包成HAR包？**

**A**：当前不支持将java或jar打包成HAR包。HAR包是静态共享包，可以包含ArkTs/ts代码、C++库、资源和配置文件。

**Q：HAR包会被重复打包如HAR包中有so库，引用此HAR包的每个module都会拷贝一份此so库，造成包体积非常大，如何优化？**

**A**：推荐将公共资源替换成HSP动态共享包。在多包场景下，如果应用的多个HAP或HSP包使用HAR包实现代码和资源的共享，那么打包后的每个HAP或HSP包中都会存在一份共享HAR包的拷贝，导致APP包中存在冗余代码和资源。如下图示例，应用模块HAP1和HAP2/HSP1都引用了HAR2和HAR3，打包后，APP包中HAR2和HAR3存在多份重复拷贝，体积较大。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/yI_Vp5agQgWD_YWT3J61rA/zh-cn_image_0000002802054445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=A595D706CB4438222750C32048121522A40E461B8A15694B9B082DB9DDB48D6B)

这种场景下，推荐开发者使用HSP代替HAR实现代码和资源共享。如下图示例，使用HSP2对原应用进行升级改造，打包后，APP包中HAR2和HAR3只存在一份拷贝，HAR2、HAR3总大小大于HSP时，可以减小应用包大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/E_i-Sz3BTJigQvdSkXSnig/zh-cn_image_0000002772854674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=46440F9BF1E7E376D37FDE128E275D966F845271C1E635C6CDE2A1E5C1CE0654)

**Q：一个应用有多个模块，多个模块中引用同一个HAR包的不同版本是否有影响，怎么指定统一的版本？**

**A**：没有影响，每个模块都会将各自的HAR包拷贝到自己的模块，不会影响其它模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/62yTQqceSI-7rOdvLKz0pQ/zh-cn_image_0000002772694692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EF68A798312CB9F0C7E837EDB4FA477E8FBEA54AEBD26F1BDF007477DF0530F)

ohpm客户端在1.4.0版本开始支持[Override机制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-oh-package-json5#section13977152601510)，可以在项目级别的oh-package.json5（即项目根目录下的oh-package.json5）文件中添加overrides配置，可以将HAR包指定统一的版本。替换的版本既可以是一个具体的版本号，也可以是一个模糊版本，还可以是本地存在的HAR包或源码目录。

overrides必须配置在项目级别的oh-package.json5中，配置在模块级别的oh-package.json5中将不会生效。

- 如项目指定foo统一版本为1.0.1，在项目级的oh-package.json5中配置如下：
  ```
  "overrides": {
      "foo": "1.0.1"
    },
  ```
- 若本地存在foo的源码或者HAR包，想确保foo始终使用您本地的版本，可以在项目级的oh-package.json5中如下配置：
  ```
  "overrides": {
      // 本地存在"foo"的源码目录，如项目根目录下的foo目录
      // "foo": "file:./foo"
      // 本地存在"foo"的HAR文件，如项目根目录下的libs目录中的foo.har
      "foo": "file:./libs/foo.har"
    },
  ```

**Q：一个应用存在多个HAR模块，例如存在模块HARA、模块HARB、模块HARC和模块HARD，HARB中依赖并引用了HARA，HARC中依赖并引用了HARB和HARA，HARD中依赖并引用了HARC、HARB和HARA，现在希望打包完成后的包中只包含一份HARA、HARB、HARC、HARD，避免生成的HAR包冗余重复，该如何实现？**

**A**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/sayhzcUbSv2d45n0FUanig/zh-cn_image_0000002802134805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=E514C43020E067DFF77F27F32A9655B30645E6E12EFC0C423D46AF7BC5DA339B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/7WOCery8Q2GiOpOWiIjKwA/zh-cn_image_0000002802055095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=69A3999897EC1A4488954F7C0EB8666FAC358F918274714A6B1CF1C64A5151DD)

- 由于存在多个HAR模块，这些模块之间又存在重复依赖和引用的关系，由于同一个工程下，不同HAR模块之间存在继承依赖的关系，即对于工程下的模块HARA、模块HARB、模块HARC和模块HARD，先将模块中的方法、类和接口等通过export方式暴露出去，使得工程下其他模块能够访问。
- 让HARB中依赖HARA，HARC中依赖HARB，HARD中依赖HARC，从而使四个模块构成继承依赖的关系，就可以实现在HARD引用HARC、HARB和HARA，在HARC中引用HARB和HARA，在HARB中引用HARA，这样就避免生成重复HAR包的情况。
- 将最外层的HAR模块HARD先转化成HSP模块，参考链接进行相关配置HAR转HSP指导。由于HSP模块只能供应用内其他HAP模块或HSP模块引用，如果需要共其他应用的模块使用，还需要将HSP模块转化成集成态HSP，参考链接进行相关配置集成态HSP。
- 对集成态HSP模块HARD进行打包，提供给其他应用使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/YTVfGEueSdOEnoxjKnEpjQ/zh-cn_image_0000002772694976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2F8FD4B4DD07BB8A1D20324F2D0CD8E28282006A863461EC971E00BF0332BC3)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/eP75kLA_TZizp1I5emj7lQ/zh-cn_image_0000002802134807.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=E48BB403C441E64F2D699BE10C8C324EF6A8A00814CF631BFFC62001A53F0FB9)

**Q：多模块依赖场景下，如何直接打包最外层HAR包而无需逐层打包子模块HAR包？**

**A**：在多模块工程中，模块间存在多层依赖关系（如模块A依赖模块B和模块C，模块B依赖模块D和模块E，模块E依赖模块F和模块G），若使用HAR包仓库管理依赖，需要从底层模块开始逐层打包HAR包并发布到仓库，再逐层修改依赖为HAR包版本号依赖，操作步骤繁琐且耗时。通过在oh-package.json5中使用@module依赖语法，可以将模块间的依赖关系声明为源码依赖，这样在打包最外层HAR包时，所有依赖模块的源码会自动编译并包含在最终HAR包中，无需逐层打包和发布子模块HAR包。

在需要依赖其他模块的oh-package.json5中，将dependencies中的依赖项配置为@module语法。例如，项目中存在名称为Foo的模块（即build-profile.json5文件中modules节点下存在名称为Foo的模块），且该模块Foo的oh-package.json5中name为foo_test，则在依赖方的oh-package.json5中添加如下配置：

```
"dependencies": {
    "foo_test": "@module:Foo"
  },
```

通过这种方式，所有模块间依赖均以源码方式引用，直接打包最外层模块的HAR包即可，无需逐层构建和发布子模块HAR包。参考[oh-package.json5配置说明](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-oh-package-json5#section2016910347161)。

**Q：SDK的HAR包通过dependencies依赖了其他库，使用该SDK的应用即使不使用该依赖，最终产物包中也会自动包含该依赖的内容，如何解耦？**

**A**：将不需要打包进最终产物的依赖配置在oh-package.json5的devDependencies字段中，而非dependencies字段中。devDependencies中声明的依赖仅在开发阶段使用，不会被打包进HAR包产物。参考[oh-package.json5字段说明](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-oh-package-json5#section02162312018)。如果SDK除了该依赖还有其他内容需要使用，但代码中不需要该依赖，则需要将整个HAR包打包进去。
