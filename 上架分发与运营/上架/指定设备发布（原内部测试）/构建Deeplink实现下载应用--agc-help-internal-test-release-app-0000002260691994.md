---
title: "构建Deeplink实现下载应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-internal-test-release-app-0000002260691994
fileName: agc-help-internal-test-release-app-0000002260691994
lang: cn
section: "上架分发与运营 > 上架 > 指定设备发布（原内部测试）"
updated: "2026-10-09 13:45:19"
---
# 构建Deeplink实现下载应用

1. 将编译得到的各个HAP/HSP包上传至您的服务器或第三方云上，获取HAP/HSP包下载URL，下载URL必须以“https”开头。
2. 基于应用信息生成应用描述文件（例如：manifest.json5，文件名可自定义），代码如下：
  ```
  {
    "app": {
      "bundleName": "com.example.demo.a",
      "bundleType": "app",
      "versionCode": 1000000,
      "versionName": "1.0.0",
      "label": "DemoA",
      "deployDomain": "应用、图标以及描述文件部署域名",
      "icons": {
        "normal": "标准图标下载链接",
        "large": "大图标下载链接"
      },
      "minAPIVersion": "4.1.0(11)或26.0.0",
      "targetAPIVersion": "4.1.0(11)或26.0.0",
      "modules": [
        {
          "name": "module1",
          "type": "entry",
          "deviceTypes": [
            "tablet",
            "2in1",
            "phone"
          ],
          "packageUrl": "HAP包下载链接",
          "packageHash": "HAP包sha256值"
        },
        {
          "name": "module2",
          "type": "feature",
          "deviceTypes": [
            "tablet",
            "2in1",
            "phone"
          ],
          "packageUrl": "HAP包下载链接",
          "packageHash": "HAP包sha256值"
        },
        {
          "name": "module3",
          "type": "shared",
          "deviceTypes": [
            "tablet",
            "2in1",
            "phone"
          ],
          "packageUrl": "HSP包下载链接",
          "packageHash": "HSP包sha256值"
        }
      ]
    },
     "sign": "描述文件签名"
  }
  ```
  配置的应用信息如下：
  | 属性 | 数据类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | bundleName | 字符串 | M | 应用的Bundle名称。 |
  | bundleType | 字符串 | M | 应用的Bundle类型，用于区分HarmonyOS应用或元服务。 当前仅支持配置为“app”，表示HarmonyOS应用。 |
  | versionCode | 数值 | M | 应用的版本号。 |
  | versionName | 字符串 | M | 应用版本号的文字描述。 |
  | label | 字符串 | M | [应用的名称](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-component-configuration-stage)，建议与实际应用名称一致，否则会出现下载与安装过程中应用名不一致的问题。 |
  | deployDomain | 字符串 | M | 应用、图标及描述文件的部署域名，需要与icons、packageUrl以及描述文件自身下载URL中的域名一致，且不可包含协议头或端口号，否则会导致下载失败。 |
  | icons | 字符串 | M | [应用的图标](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-component-configuration-stage)，提供内部部署的图片下载地址，必须以“https”开头。 |
  | minAPIVersion | 字符串 | M | 应用运行所需SDK的API最小版本，用于判断是否与当前设备兼容。详细介绍见：https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/app-configuration-file |
  | targetAPIVersion | 字符串 | M | 应用运行所需的API目标版本，用于判断是否与当前设备兼容。 详细介绍见：https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/app-configuration-file |
  | modules | 列表 | M | 应用分包module信息列表，以数组形态组织，其中至少包括一个entry module信息。 |
  | name | 字符串 | M | module的名称，该名称在整个应用须唯一。 |
  | type | 字符串 | M | 应用module的类型，取值范围： entry：应用的主模块feature：应用的动态特性模块shared：动态共享包模块（仅支持应用内共享包） |
  | deviceTypes | 字符串 | M | 当前module可以运行在哪类设备上，取值范围： phone：手机tablet：平板2in1：PC/2in1设备 |
  | packageUrl | 字符串 | M | 当前module上传至服务器后生成的下载URL，必须以“https”开头。 |
  | packageHash | 字符串 | M | 当前module的SHA256值。例如，Windows系统下可通过**certutil -hashfile *包路径*SHA256**命令获取，Mac系统下可通过**shasum -a 256 *包路径**命令获取。 说明： “包路径”指应用HAP/HSP包在本地的存储路径。 |
  | sign | 字符串 | M | 描述文件签名。 Windows系统：可使用[验签工具](https://gitee.com/arkin-internal-testing/internal-testing)生成签名。Mac系统：可采用以下任意一种方法生成签名。将.bat文件中的命令转换成在iOS上运行的命令使用Windows模拟器运行.bat文件 |
3. 将生成的应用描述文件上传至您的服务器或第三方云上，并获取该文件的下载URL。
4. 将应用描述文件URL构建成Deeplink用于下载应用。Deeplink需要满足如下条件：
  - 仅支持页面点击行为触发拉起，不支持地址栏输入DeepLink拉起或HTML头文件自动拉起。
  - 仅支持华为浏览器拉起，且从华为浏览器拉起的所有行为，均需判断是否有用户点击行为，确认用户点击才允许拉起。
  - DeepLink格式：store://enterprise/manifest?url=https://xxx.xxx/xxx.json5
  |  |  |
  | --- | --- |
  | Schema | store:// |
  | Host | enterprise |
  | Path | manifest |
  | 参数 | 应用描述文件上传至服务器后生成的下载URL，必须以“https”开头。 示例：url=https://xxx.xxx/xxx.json5 说明： 如下载URL内包含特殊字符，还需进行特殊字符编码：declare function encodeURIComponent(uriComponent: string \| number \| boolean): string; |
5. 配置服务器，需满足如下条件：
  1. 服务器提供应用描述文件和安装包的HTTPS下载链接，并且下载链接中的域名不支持IP地址。
  2. 应用描述文件和安装包的下载链接，均需要支持通过HEAD方式请求返回文件大小。
  3. 如果服务器提供的HTTPS下载链接使用了自签证书，还需满足以下条件：
    - 用户设备需要安装服务器自签证书对应的CA证书。
    - 自签证书有效期不超过13个月，超期请及时更换。
  4. 配置服务器支持分片下载能力。建议您在配置后进行验证：构造下载请求头包含range字段，返回码为206（如下方示例图），表示服务器支持分片下载；反之则不支持。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/JaQ7higHRk-jXT87FSFgWA/zh-cn_image_0000002735617364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C98D5FAC571B75456207B8DB5BC913CC6BC0118E3F0ED5C1BA229F216C8C7AD)
  5. 配置服务器返回的响应头（如下方示例图），使得应用描述文件和应用包可正确传输下载。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/WAHbheXhRumbMiRqdOV9Ng/zh-cn_image_0000002735456368.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBBC67947F5CD4BC4BAB534C5B3E4B48DD0F6E3493A63FBCAEB9E32E6F0C8DE7)
6. 在分发页面实现下载功能，使华为浏览器解析Deeplink，触发应用的下载安装流程。
  ```
  <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Button Open DeepLink Example</title>
      <script>
        function openDeepLink() {
          let url ='store://enterprise/manifest?url=https://xxx.xxx/xxx.json5'
          window.open(url, '_parent')
        }
      </script>
    </head>
    <body>
      <button onclick="openDeepLink()">下载</button>
    </body>
  </html>
  ```
  对于应用更新场景，可以使用[openlink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12)方式直接拉起下载安装。
  ```
  private openDeepLink(deeplink: string): void {
      // deeplink格式具体见开发者文档
      let context: common.UIAbilityContext = getContext(this) as common.UIAbilityContext;
      context.openLink(deeplink).then(() => {
          console.info('openlink success.')
      }).catch((error: BusinessError) => {
          console.error('openlink failed.')
      });
  }
  ```
