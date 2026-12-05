---
title: "ohpm-repo encrypt_password"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-encrypt_password
fileName: ide-ohpm-repo-encrypt_password
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:55"
---
# ohpm-repo encrypt_password

Encrypts the entered password.

#### Command Format

```
ohpm-repo encrypt_password [options]
```

#### Description

Encrypts the data read from the standard input using the specified encryption component and outputs the ciphertext in the standard output.

#### Options

#### crypto_path

- Value type: string
- Mandatory parameter

You must append the **--crypto_path <string>** parameter to the **encrypt_password** command to specify the path of the encryption component. If the specified path contains a valid encryption component, it is used to encrypt the entered password. If the path points to an empty directory, a new encryption component is generated in that directory and then used for encryption.

#### Example

Run the following command:

```
ohpm-repo encrypt_password --crypto_path D:\encryptPath
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/pQmJn25pQLSG66krHRegcw/en-us_image_0000002792863564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C28593E2EA6D56452B1C32EBBA1176A4229094ADBF2E3FCB10A93289693BD54)
