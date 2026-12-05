---
title: "手动签名"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual
fileName: ide-signing-manual
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 配置调试签名"
updated: "2026-11-28 01:32:59"
---
# 手动签名

#### 功能介绍

HarmonyOS应用/元服务通过数字证书（.cer文件）和Profile文件（.p7b文件）来保证应用/元服务的完整性。在申请调试证书和调试Profile文件前，需要通过DevEco Studio生成密钥（存储在格式为.p12的密钥库文件中）和证书请求文件（.csr文件）。

基本概念

- 密钥：格式为.p12，包含非对称加密中使用的公钥和私钥，存储在密钥库文件中，公钥和私钥用于数字签名和验证。
- 证书请求文件：格式为.csr，全称为Certificate Signing Request，包含密钥对中的公钥和通用名称、组织名称、组织单位等信息，用于向AppGallery Connect申请数字证书。
- 数字证书：格式为.cer，由华为AppGallery Connect颁发。
- Profile文件：格式为.p7b，包含HarmonyOS应用/元服务的包名、数字证书信息、描述应用/元服务允许申请的证书权限列表，以及允许应用/元服务调试的设备列表（如果应用/元服务类型为Release类型，则设备列表为空）等内容，每个应用/元服务包中均必须包含一个Profile文件。

#### 生成密钥和证书请求文件

**DevEco Studio 6.1.0 Beta2及以上版本**

1. 在主菜单栏单击**Build > Generate Key** **and CSR**。
2. 在**Generate Key****and CSR**界面，可以单击**Select an existing key**选择已有的密钥库文件（存储有密钥的.p12文件），若没有密钥库文件则进行填写。下面以新创建密钥库文件为例进行说明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/hhJ1wT32S1OGupj-gKyh8Q/zh-cn_image_0000002792862780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A76F76855C19A9688D09CFE35D35FC30F710DFF288894FF920E76BE463CE9112)
3. 在**Generate Key**窗口，填写密钥库信息后，点击**Next**。
  - Keystore Name：填写p12文件名称，仅允许包含字母、数字、下划线（_）、中划线（-）、句号（.）。
  - Select file save path：设置密钥库文件存储路径。
  - Key store password：设置密钥库密码，必须由大写字母、小写字母、数字和特殊符号中的两种以上字符的组合，长度至少为8位。请记住该密码，后续签名配置需要使用。
  - Confirm password：再次输入密钥库密码。
  - Alias：密钥别名。请记住该别名，后续签名配置需要使用。
  - Advance Setting：密钥库文件的高级设置，选填。
    - Validity(years)：选填，证书有效期，建议设置为25年及以上，覆盖应用/元服务的完整生命周期。
    - First and last name：选填，通用名称，可填写应用名称或开发者姓名等。
    - Organizational unit：选填，组织单位，可填写部门名称或个人开发等。
    - Organization：选填，组织名称，可填写公司全称或开发者姓名等。
    - City or locality：选填，城市或地区。
    - State or province：选填，州或省。
    - Country code(XX)：选填，国家码。
    First and last name、Organizational unit、Organization、City or locality、State or province填写要求小于64个字符，不可使用双引号（"）、斜杠（\）、反引号（`）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/BlnY8gq5QpuIqZBv4q4dAw/zh-cn_image_0000002821822683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB11618672298CA7356F040B393184BF8188445D83598843F65C304BBD50222C)
4. 在**Generate****Certificate Request File (CSR)**窗口，设置CSR文件名和CSR文件存储路径后，点击**Finish**。
  - CSR File Name：填写CSR文件名称，仅允许包含字母、数字、下划线（_）、中划线（-）、句号（.）。
  - Select file save path：设置CSR文件存储路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/EIjsP2PBQVuPLIL_LtQ-zw/zh-cn_image_0000002792862784.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EC6F2BD11423F654652271DA1AAD3AE66CCD65CF9B22BA8F65C6A5B2A25C69B)
5. 创建CSR文件成功，可以在存储路径下获取生成的密钥库文件（.p12）、证书请求文件（.csr）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/h12iLzHPTFuQUX8OLUEDmA/zh-cn_image_0000002793022740.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D57D8120DD1CB4F729BFC930B321983B16FE80140EF7180C6A02BAA2E09B471)

**DevEco Studio 6.1.0 Beta2以下版本**

1. 在主菜单栏单击**Build > Generate Key** **and CSR**。
  如果本地已有对应的密钥，无需新生成密钥，可以在**Generate Key**界面中单击下方的Skip跳过密钥生成过程，直接使用已有密钥生成证书请求文件。
2. 在**Key store file**中，可以单击**Choose Existing**选择已有的密钥库文件（存储有密钥的.p12文件）；如果没有密钥库文件，单击**New**进行创建。下面以新创建密钥库文件为例进行说明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/dS55Ek0nQUGD-JvE3N6dmw/zh-cn_image_0000002793022744.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=97514AD9F370A02B2C2D557FD27B9A5828B21C6F23E413BAE686CB0AD9321ABA)
3. 在**Create Key Store**窗口，填写密钥库信息后，单击**OK**。
  - Key store file：设置密钥库文件存储路径，并填写p12文件名。
  - Password：设置密钥库密码，必须由大写字母、小写字母、数字和特殊符号中的两种以上字符的组合，长度至少为8位。请记住该密码，后续签名配置需要使用。
  - Confirm password：再次输入密钥库密码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/lRfGzvrXQiiseqIYx2pP4A/zh-cn_image_0000002821742683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F6309F706E3A018AEC2A4892D1BC2643A88A20EB8BEE28B6575A5DB59996352)
4. 在**Generate Key****and CSR**界面，继续填写密钥信息后，单击**Next**。
  - Alias：必填，别名，用于标识密钥名称。请记住该别名，后续签名配置需要使用。
  - Password：必填，密码，与密钥库密码保持一致，无需手动输入。
  - Validity(years)：选填，证书有效期，建议设置为25年及以上，覆盖应用/元服务的完整生命周期。
  - First and last name：选填，通用名称，可填写应用名称或开发者姓名等。
  - Organizational unit：选填，组织单位，可填写部门名称或个人开发等。
  - Organization：选填，组织名称，可填写公司全称或开发者姓名等。
  - City or locality：选填，城市或地区。
  - State or province：选填，州或省。
  - Country code(XX)：选填，国家码。
  First and last name、Organizational unit、Organization、City or locality、State or province要求：字符长度为（0，64），且不可使用双引号（"）、斜杠（\）、反引号（`）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/mYxrwnbZTkulYpkLmKt7Kw/zh-cn_image_0000002793022748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BDFDDCBBE6496212F48F43CC3A4D13B6FDC6A89A933C85EDE55E28857B8699B)
5. 在**Generate Key****and CSR**界面，设置CSR文件存储路径和CSR文件名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/lRTRJrtwTFClUiW6QbOx0Q/zh-cn_image_0000002821822685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C4DABCE50665802676FBF212B53932FDA328FD25102A5D53212659738C78F80)
6. 单击**Finish**，创建CSR文件成功，可以在存储路径下获取生成的密钥库文件（.p12）、证书请求文件（.csr）和material文件夹（存放密码加密材料等）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/6KBXJWAiQdOlJIN7INqWRg/zh-cn_image_0000002793022752.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=27E2AFEA138D6B00CF0E9486D35785FF327FF14D404F90DCB3331E675A28D458)

#### 申请调试证书

使用上述生成的证书请求文件（.csr），在AGC中申请和下载调试证书，将生成的证书保存至本地，供申请调试Profile文件使用，具体请参考

申请调试证书

。

如您未在AGC中注册该应用，申请前需要在AGC中注册，具体请参考[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。

#### 申请调试Profile文件和添加权限信息

1. （可选）如需使用ACL权限，在AGC中[申请ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138)。同时，在DevEco Studio配置文件中添加权限信息。
  - 若应用因特殊场景要求使用受限开放权限，请务必在此步骤进行申请，否则应用将在审核时被驳回。受限开放权限可申请的特殊场景请参考受限开放权限。
  - 确保应用申请受限开放权限时提供的场景和功能信息准确。如果应用内使用的受限开放权限超出您申请的范围，或申请权限后使用的功能和场景超出可使用的范围，将影响应用上架。
  在需要使用权限的模块的module.json5（Stage模型）/config.json（FA模型）文件中添加“requestPermissions”/“reqPermissions”字段，并在字段下添加对应的权限名等信息，以在Stage模型工程中增加"ohos.permission.ACCESS_DDK_USB"权限为例。
  ```
  {
    "module": {
      "requestPermissions": [{
        "name": "ohos.permission.ACCESS_DDK_USB",
      }],
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/kiatBKSxSE-1WFRldJt_tg/zh-cn_image_0000002821742693.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=912AEA4ABB481273740200A89F9957EDFE8CE916222CF28EE2A4B6F576151319)
2. 使用上述生成的调试证书，在AGC中申请和下载Profile，将生成的Profile保存至本地，供配置签名使用，具体请参考[申请调试Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278)。

#### 配置签名信息

1. 在File > Project Structure > Project > Signing Configs窗口中，取消勾选“Automatically generate signature”和“Associate with registered application”，分别配置密钥(.p12文件)、Profile(.p7b文件)和数字证书(.cer文件)的路径等信息，配置完毕后点击Apply。
  - Store file：选择密钥库文件，文件后缀为.p12，该文件为生成密钥和证书请求文件中生成的.p12文件。
  - Store password：输入密钥库密码，该密码与生成密钥和证书请求文件中填写的密钥库密码保持一致。
  - Key alias：输入密钥的别名信息，与生成密钥和证书请求文件中填写的别名保持一致。
  - Key password：输入密钥的密码，与生成密钥和证书请求文件中填写的Store Password保持一致。
  - Sign alg：签名算法，固定为SHA256withECDSA。
  - Profile file：选择申请调试Profile和添加权限信息中生成的Profile文件，文件后缀为.p7b。
  - Certpath file：选择申请调试证书中生成的数字证书文件，文件后缀为.cer。
  - Store file、Profile file、Certpath file三个字段支持配置相对路径，以项目根目录为起点，配置文件所在位置的路径名称。
  - 密钥库文件、密钥库密码、密钥别名、密钥密码、Profile文件、数字证书文件必须配套使用，否则会导致签名失败。若失败请根据报错信息进行修改，再进行签名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/tTeEuEdnSw-Puxr9U-gLmw/zh-cn_image_0000002821742689.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=835621CAA6E13A597CDA5D46CF04A65B5BFBAE6FF2DA7FD987904D4E335AD327)
2. 配置完成后查看签名信息。
  方式一：配置完成后，将鼠标悬停在**Provisioning Profile: DevEco Manage Profile**后![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/VxJhmDQYRcOekbM0RdEr0Q/zh-cn_image_0000002792862776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F224436B08CBA4382A5CC2F8D87AA451FDAEAD660DDB4AECFE5775815C8CFC81)，可查看证书有效期、包名（bundle name）、企业名称（common name）、ACL权限（acl）、开放能力（capability）相关信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/1SwGHLUzQj-nU_-yvkHeZw/zh-cn_image_0000002792862772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDA7CFE2BA897E064BC48D58D1AC5D60098A7D023FBAC522214E3D3CF0DA5D83)
  方式二：26.0.1之前版本，进入工程级build-profile.json5文件，在“signingConfigs”下查看到配置成功的签名信息。从26.0.1版本开始，根据${default}所在的签名文件（build-profile.json5/sign-config.json5）进行查看。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/k-FLvcjESV21cBgKAr5SAA/zh-cn_image_0000002821742681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED8B7FB14EC286EEF1257E588B462E29B25D881ABB93BD0088CA2B53AC384268)
