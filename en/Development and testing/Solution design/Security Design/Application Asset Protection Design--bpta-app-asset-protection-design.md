---
title: "Application Asset Protection Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-asset-protection-design
fileName: bpta-app-asset-protection-design
lang: en
section: "Development and testing > Solution design > Security Design"
updated: "2026-11-23 13:54:23"
---
# Application Asset Protection Design

#### Overview

This topic describes the typical scenarios involved in the application asset protection design and provides recommended solutions, key points, and reference cases.

#### Typical Service Scenarios

HarmonyOS application assets include code, user data, and security keys. Database assets are on the server side and are protected by applications. HarmonyOS provides protection mechanisms.

Based on the actual asset protection service scenarios encountered during application development, the following typical scenarios are summarized for more applications to design asset protection service solutions:

|  |  |  |
| --- | --- | --- |
| **No.** | **Asset Protection Scenario** | **Description** |
| 1 | Protecting application code | Application code is protected to prevent malicious attackers from reverse engineering and theft of applications. Unprotected code may be obtained, modified, copied, or distributed by attackers. As a result, intellectual property rights are infringed or applications are used for malicious purposes, such as stealing users' personal information or committing other illegal activities. |
| 2 | Protecting user data | User data includes personal information, account information, transaction records, and location information of a user. If user data is not properly protected, attackers may obtain and maliciously use the data, for example, stealing identity and bank account information. In addition, user data protection is a key focus of regulatory requirements. Improper protection will damage the reputation of applications and HarmonyOS. |
| 3 | Protecting application keys | Keys are used to encrypt and decrypt data. Key leakage leads to data leakage and security issues. |

#### HarmonyOS Security Capabilities

#### Overview

The following figure shows the HarmonyOS security capability panorama.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ZmK9OQj3SjeNBNO6cYJ5BQ/en-us_image_0000002824004195.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0239C8939CA232C827570698337FB5C8CFE302B42C46D609221C7BE22165DA7)

**System Security**

System security is based on the secure and trusted root built based on hardware. Multiple technologies are used to build the security foundation of the HarmonyOS system at the bottom layer. These technologies include access control, vulnerability prevention and exploitation, system integrity protection, and network security protection.

**Application Security Ecosystem**

Based on the system security foundation, HarmonyOS provides multiple security protection capabilities. These capabilities cover various scenarios of application asset protection. HarmonyOS applications can use these capabilities to protect assets throughout the application lifetime.

**HarmonyOS Applications**

HarmonyOS applications, as the owner of their own assets, need to use the security capabilities provided by HarmonyOS as required and protect their assets based on the recommended asset protection design.

#### Key Technologies for HarmonyOS Asset Protection

**Code Obfuscation**

Code security is critical to mobile applications. DevEco Studio provides the code obfuscation capability by default. It is difficult to reversely analyze the obfuscated JS, TS, and ArkTS code. The obfuscation function can obfuscate names of classes, methods, and more.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/ejdF4y6_QgmFN9iMONTiww/en-us_image_0000002795404218.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=86B9D07ED411476A86B817183D60888BF2AA3CB8372FC51C54F4DD5DC5C3BCEB)

The code obfuscation solution is based on source code obfuscation. This solution converts the source code into an abstract syntax tree (AST), perform scope analysis and symbol analysis on the AST, obfuscate names and attributes, remove the log printing code, merge statements, and compress the code size. These operations effectively protect developers' core intellectual property rights without affecting the runtime performance.

Before obfuscation:

```
function getAgeInfo() {
  let age = 20;
  let name = 'jack';
  if (name) {
    return age;
  } else {
    return -1;
  }
}

console.log('' + getAgeInfo());
```

After obfuscation:

```
function getAgeInfo() {
  let c = 0x14;
  let b = 'jack';
  if (b) {
    return c;
  } else {
    return -0x1;
  }
}

console['log']('' + getAgeInfo());
```

**Application Encryption**

HarmonyOS provides an end-to-end application code protection mechanism. This mechanism is based on system security and builds kernel-level code security protection capabilities within the application lifetime.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/c33aIsqUTaSVqBuSG3i8tg/en-us_image_0000002795564164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABC5BB4350934987214408CBAE784C09BC5DB3C8392C0A99D13B4250C059403E)

Developers submit an application release request to AGC. After the request is approved, code encryption is performed on the application to be released. When an application is installed on a device, the installation file is still encrypted, effectively protecting the application. When the application is started, the file loaded by the kernel is decrypted and executed by page. The standard AES encryption algorithm is used to encrypt applications to improve application security.

**Application Package Signing**

When a signed application installation package is submitted to AGC, AGC checks the code and signs the installation package. If the application meets the release requirements, AGC re-signs the application. Only re-signed applications can be installed on devices.

HarmonyOS verifies the signature of all installed applications to ensure that the applications are from trusted sources and are complete. Signature verification is performed during application installation. If the signature verification fails, the application cannot be installed. HarmonyOS uses the root CA to verify the signature of the application installation package. The signing certificate is signed in certificate chain mode, starting from the root CA.

HarmonyOS uses the root CA certificate to verify the signature of the application installation package. The signing certificate of the application installation package must be signed from the root CA using a certificate chain.

For a debugged application, HarmonyOS also checks whether the device ID in the application debugging profile matches the current device ID. If they do not match, the application cannot be installed.

For a release application, HarmonyOS allows only the installation package approved and signed to be installed.

**Asset Store**

Asset store provides local secure storage of users' short sensitive data, such as application passwords and bank card numbers. The keys used to encrypt the asset data are stored in a secure isolation area, and only authorized applications can access and decrypt the data. The architecture is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/0nbiNsCxQ_q0P-QUk7Bmzw/en-us_image_0000002795564162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C3E3F58C088651A7C28103D520BF0F30FD314EC63FFBEFB05245D8DD65D2ADD)

Asset store also supports the following security mechanisms:

- Owner-based access control: All assets are protected by this mechanism by default.
- Access control based on the lock screen status: This mechanism provides the following protection levels in ascending order of security. The asset can be accessed after the device is powered on, after the device is unlocked for the first time, and when the device is unlocked. You can set either of the three levels as required. If no protection level is set, assets are accessible only after the device is unlocked for the first time.
- Access control based on the setting of the lock screen password: If this mechanism is enabled, assets can be accessed only after the user sets a screen lock password.
- Access control based on user authentication: The asset can be accessed if any user authentication (such as fingerprint, facial, or PIN authentication) is successful.

**Key Management**

HarmonyOS Universal KeyStore (HUKS) provides lifecycle key management capabilities, including generating, storing, using, and destroying keys, and provides attestation for the keys stored in the HUKS. HUKS ensures the security of service keys based on system security capabilities. With HUKS, services do not need to implement related functions.

The core security design of HUKS is as follows:

Keys in a secure environment: In the lifecycle of a key, the plaintext will never be exposed outside HUKS Core. For devices with a Trusted Execution Environment (TEE) or secure chipset, HUKS Core runs in the TEE or secure chipset.

Encrypted keys for storage: The service keys are encrypted based on the device root key. If supported by the device, certain keys can be further protected by a password.

Strict access control over keys: Only authorized services can access keys. For security-sensitive services, user identity authentication can be enabled for key access.

Key attestation: HUKS provides attestation for hardware-backed key storage. It proves that the key has not been tampered with, is stored in the hardware-backed HUKS Core, and has correct key attributes.

A key session is the basis for key operations in HUKS. It initializes key information and caches the service data. Cryptographic operations on data and encryption and decryption are performed in HUKS Core for security purposes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/MqqBYTHnTymD7OZLvzXvvQ/en-us_image_0000002823964213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB84CA2902C6A51691116D8F8213BF80AC9BBB2A9D1C8C80A3D3BA10332767D7)

#### Application Asset Protection Design

#### Overview

Different asset protection scenarios use different HarmonyOS security capabilities. This section describes the HarmonyOS security protection design for common asset protection scenarios.

#### Protecting Application Code

**Scenario**

Application code is the most important asset and core in the HarmonyOS application service implementation. Improper protection may cause serious intellectual property loss and security attacks.

In HarmonyOS development scenarios, application code is classified into C/C++ code and JS/TS/ArkTS code. The final compilation results are .so and .abc files. The .so file is difficult to decompile and reversely compile code. The application can determine whether to further protect the file as required. The.abc file is the bytecode compiled from ArkTS. Decompiling the.abc file is easy, and core code can be easily reverse engineered. You are advised to protect the.abc file based on the service requirements.

**Implementation**

HarmonyOS code asset protection policies:

(1) Use the basic obfuscation by default and use third-party commercial obfuscation tools in the development phase.

(2) Encrypt the application in the release phase.

(3) Decrypt the application at device runtime.

For details about code obfuscation and application encryption, see [Using Obfuscation for Code Hardening](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation) and [Application Encryption](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/code-protect).

**Key Points**

**Enabling Default Basic Code Obfuscation in DevEco Studio**

To protect code assets, the compiler enables the code obfuscation function by default to obfuscate parameter names and local variable names in code. You are advised to keep the obfuscation enabled unless otherwise specified. To disable code obfuscation, set it in the module-level **build-profile.json5** configuration file.

**Using the Custom Obfuscation Options in DevEco Studio**

DevEco Studio provides advanced obfuscation capabilities. You can configure the capabilities as follows:

1. Open your ArkTS project developed on the stage model.

2. Open the module-level **build-profile.json5** file and configure obfuscation rules under the **obfuscation** field.

3. Write obfuscation rules to the obfuscation rule file to implement the advanced obfuscation capability. **files** indicates the file paths.

In the obfuscation rule file, you can write obfuscation options and reserved options. For details about obfuscation options, see [Obfuscation Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-apply-code#obfuscation-configuration). For details about third-party hardening, see [Using Third-Party Hardening](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-apply-code#using-third-party-hardening).

**Using the HarmonyOS Application Encryption Mechanism**

After you submit the request for application release to AGC and select Encrypt for the package to release, AGC will encrypt the .abc files of the application once the request is approved. The encrypted files are decrypted in the system kernel when the application is loaded to the memory. The purpose is to protect the binary code of applications, protect your intellectual property rights, and prevent applications from running without devices.

Application encryption is implemented through the following three key capabilities:

Code encryption: encrypts .abc files, supports quick patch repair, and enables code signing.

Dynamic loading and page-based decryption: decrypts the memory page of the application loading file in the kernel to improve decryption efficiency.

Key distribution: distributes keys based on device TEE authentication through access control for platform accounts.

As the basic application security capability of HarmonyOS, the entire solution is implemented by AGC, HarmonyOS kernel, and devices. You do not need to perform any configuration or development.

Application security hardening provided by third parties

In addition to the application code protection mechanisms provided by the system, HarmonyOS also supports the security safeguarding mechanisms provided by third parties. For security-critical applications, you are advised to enable the third-party security safeguarding mechanisms as well as the system protection mechanisms. Some third-party security vendors support HarmonyOS. For details, see [Using Third-Party Hardening](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-apply-code#using-third-party-hardening).

**Reference Cases**

Application code protection is a basic capability of system application security. Applications of different verticals have different requirements and implementation modes for application security hardening. For example, financial applications have the highest security requirements. You can refer to the following actual protection cases of HarmonyOS applications.

|  |  |  |
| --- | --- | --- |
| **Obfuscation** | Basic obfuscation | Uses the default configuration of HarmonyOS ArkGuard. |
| Enhanced obfuscation | You are advised to enable this third-party feature for security-critical applications. |  |
| **Encryption (AGC)** | Code encryption | This feature is supported by default. Enable it when the application needs to be released. |
| **Packing** | Packing | Prohibited |
| **Other hardening items** | Anti-debugging | Third-party enhancement based on HarmonyOS. |
| Anti-tampering | Third-party enhancement based on HarmonyOS. |  |

**Differences from Industry Solutions**

The application security mechanisms and ecosystems of platforms vary, hence the application reinforcement solutions also differ. The differences are as follows.

|  |  |
| --- | --- |
| **Operating System** | **Application Self-Protection Strategy** |
| HarmonyOS | Application encryption (recommended) + basic obfuscation + advanced obfuscation (third-party commercial source-level obfuscation tools, which are recommended for security-critical application. However, they must meet the release requirements in AGC.) |
| Others | Packing (primary)/Application encryption (primary) + common obfuscation/advanced obfuscation (commercial source code-level obfuscation tool, which must meet the release review requirements) |

#### Protecting User Data

**Scenario**

Applications generate user data during user use. The data includes some personal information, such as name, address, phone number, email address, and also behavior data that includes use duration and function usage times. The data needs to be protected based on the type to meet regulatory and privacy requirements. This topic classifies user data into common user data and sensitive personal data, and provides corresponding protection capabilities and solutions during HarmonyOS development. Applications can classify data based on the *Personal Information Protection Law* or other data classification methods.

**Implementation**

In the HarmonyOS system, common user data is isolated by using an independent application sandbox for each application. With the application sandbox mechanism, an application cannot access the data of other applications' directories and user file directories. In addition, the visible scope of all application directories is isolated. Only the application itself and some system processes have the permission to access the directories, while other unauthorized third-party applications cannot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/6a5_2vcTQ2y4GIBSTAaogA/en-us_image_0000002795404224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130647Z&HW-CC-Expire=31536000000&HW-CC-Sign=E53CC0A7DCD6FE6B92D4414EDC2BB30016843B93857BAE7544EBD83412A76ED9)

For more sensitive user data, such as user passwords, ID card numbers, and bank card numbers, HarmonyOS provides the asset store service, which relies on the underlying TEE. Specifically, the encryption/decryption and access control verification of assets are implemented in a secure environment. Even if the system is attacked, sensitive user data will not be disclosed. For details, see [Introduction to Asset Store Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-store-kit-overview).

**Key Points**

**Performing Application Sandbox Isolation and Determining Application File Path**

The application sandbox directory defines the data range visible to an application. In the application sandbox directory, an application can access only its own files and necessary system files. The application cannot access files of other applications. This ensures application file security.

For details, see [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory).

**Using Asset Store Kit**

HarmonyOS uses the Asset Store Kit to provide secure storage and management of assets for application developers.

For details, see [Asset Store Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-store-kit).

**Differences from Industry Solutions**

You can design and use this capability by referring to similar solutions in the industry.

#### Protecting Application Keys

**Scenario**

In HarmonyOS, the keys used to encrypt and decrypt data are important and need to be protected. They are used in the following scenarios:

- Data encryption: Application keys can be used to encrypt and decrypt important data.
- Application security: Application keys can be used to protect applications from malicious attacks.
- Data integrity verification: Application keys can be used to verify data integrity and ensure that data is not tampered with during transmission or storage.
- Application identity authentication: Application keys can be used to verify the identity of an application or a server.

For details about the development guide and related cases, see [Introduction to Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview).

**Differences from Industry Solutions**

The core layer of this solution runs in the hardware security environment. There is no special difference between this solution and the standard industry solution.

#### References

*White Paper on HarmonyOS Application Security*
