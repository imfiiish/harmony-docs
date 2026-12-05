---
title: "如何获取应用指纹"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_faq-9
fileName: wearengine_faq-9
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > Wear Engine常见问题"
updated: "2026-11-30 07:14:37"
---
# 如何获取应用指纹

#### iOS手机侧应用

iOS手机侧应用没有指纹信息，需填写非空字符串作为指纹信息，更多请参考[手机侧应用发送点对点消息](https://developer.huawei.com/consumer/cn/doc/connectivity-Guides/phone-send-message-ios-0000001875158886#section795719274334)。

#### Android手机侧应用

Android手机侧应用开发时，应用指纹信息是SHA256指纹，操作如下。

1. 生成签名证书，具体请参考[配置签名证书](https://developer.huawei.com/consumer/cn/doc/connectivity-Guides/addingappid-packagename-0000001050818013#section1041814153312)。
2. 使用JDK携带的Keytool工具导出签名证书中的SHA256信息。
  **Windows系统**
  a. 打开cmd命令行工具，执行cd命令进入keytool.exe所在的目录。
  b. 执行keytool -list -v -keystore <keystore-file>命令，其中<keystore-file>为应用签名证书的完整路径。
  示例：
  ```
  cd C:\Program Files\Java\jdk\bin
  keytool -list -v -keystore C:\TestApp.jks
  ```
  **macOS系统**
  打开Terminal终端，执行命令keytool -list -v -keystore <keystore-file>，其中<keystore-file>为应用签名证书的完整路径，按提示进行操作。
  示例：
  ```
  keytool -list -v -keystore /Users/admin/Downloads/Demo.jks
  ```
3. 获取SHA256指纹，下图为Windows示例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Z6ZLjZZ2S76Cu5_eMV9rGA/zh-cn_image_0000002826632081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=C69FE16F95AE2789031FD6043B20DF1E2658C5FC2CD7EA9852486F27F1FF5EA7)

#### HarmonyOS 5.0之前版本手机侧应用

HarmonyOS 5.0之前（如HarmonyOS 2.x/3.x/4.x）版本的手机侧应用开发时，应用指纹信息是SHA256指纹。具体请参考[Android手机侧应用](#android手机侧应用)。

#### HarmonyOS 5.0及之后版本设备的应用

- Phone/Tablet/Wearable设备的应用，应用指纹信息是AppGallery Connect平台提供的APP ID值。
  登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)平台，在“开发与服务”中选择目标应用，获取“项目设置 > 常规 > 应用”的APP ID。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/CEifvqOPQNu51nzXP8QVuw/zh-cn_image_0000002826512141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=27AF9D88DDDA29577B4467DA062BAFEFACE616D5FEFA3791AFD63454792D2829)
- Lite Wearable设备的应用，应用指纹信息是应用包名_base64Encode(公钥)，操作如下。
  1. 用文本格式打开[数字证书.cer文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing)，将最后BEGIN CERTIFICATE、END CERTIFICATE以及中间信息复制到新的文本，创建一个新的.cer文件。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/LuAlD_b2RyyzUbmoBjchMA/zh-cn_image_0000002798152142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=31354D8847DF8B31A1B55AA9D3E6C7C7BE513CAADD5594E8BA0A956245FFD095)
  2. 获取公钥信息pubKey。
    **Windows系统** ：打开新的cer文件，点击“详细信息”，点击“公钥”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/KgT5F0GRTfC45G7JvAXGew/zh-cn_image_0000002797992216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E723C9BB9D2B02123D476E16389E3AD715A45EFD655AEEDC41BF72572A57A96)
    **MacOS系统**：执行openssl x509 -in test.cer -text -noout命令，其中test.cer替换为新cer文件的名称。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/r9PUzpv6Rc-fIoxA5T_L3A/zh-cn_image_0000002826632083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121157Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4067A2E16E5795E67DADB2B0C65C2E2CA6EF5614ABA57FA714F4707D86F009E)
  3. 将pubKey进行base64Encode编码。
    删除前一步获取的证书公钥信息中空格/冒号，删除后如04d929a057d784d95dcf7a15dcdea9d88aeb0a7b86fdafdf5b83bc5435917f2a3dcaa6f97b355462bc5301e00c4ed8aa4165e2111ec77f4b03abca02b06a212b，然后进行base64编码，结果为BNkXKaBX14TZXc96FdzeqdiK6wp7hv2v31uDvFQ1kX8qPcqm+Xs1VGK8UwHgDE7YqkFl4hEex39LA6vKArBqISs=。开发者可以通过第三方网站（如[tomeko.net](https://www.tomeko.net/online_tools/hex_to_base64.php?lang=en)）进行转码。
  4. 指纹信息为应用包名_base64Encode(pubKey)，例如：com.huawei.wearengine_BC5Z9/29Yn93xSa9XkQ2HN5GikugmXjor9se0VwnOENK9t4uFK4VlRpOHv4B3lphjIa7P6Sh61CFRsT0MZNhuV8=。
