---
title: "How do I share an HSP in an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-69
fileName: faqs-package-structure-69
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-11-20 03:44:05"
---
# How do I share an HSP in an application?

To share an HSP in an application, you must upload the HSP package to a private repository. Since HSPs cannot be directly published to a private repository, they must first be converted into .tgz files as follows:

1. Set the build mode to release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/bzvHaJM8SeandFBBqyr3Ag/en-us_image_0000002622684159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=8156A2D41D3023031080795F9B571D5B62E8E98BE59441D43E7BED4C312B1BE7)
2. Select the root directory of the HSP and choose Build > Make Module {*libraryName*} to start the build.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/aotg4c7MREmXTbEU_c2FTw/en-us_image_0000002592364504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B1D06D069E742FD5CFCE60FACF52D821BC81328E9C9AD955157FFFEDDF4C2B4)
3. After the build is complete, the HSP is generated in the build directory, where the .tgz file is used for uploading to the private repository. For details, see Publishing Third-Party Libraries to ohpm-repo.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/4FZA-queSq2VoApxMV1eMA/en-us_image_0000002592204586.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E0163CC99E2BF613B12A50506FF71C86A9BFA0A65B1312A801A7AD850F3972A)
4. Upload the .tgz file to the repository. Then, use the ohpm install command to install the dependency into the project. Be sure to add the dependency in the dependencies field of the oh-package.json5 file. Once installed, the shared methods of the HSP will be available for use in the application.

**Reference**

[Creating an HSP Module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp#section79378499185)
