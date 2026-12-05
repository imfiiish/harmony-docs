---
title: "What should I do if the command execution is suspended on the daemon startup log or the compilation error 'ReferenceError, TransformStream is not defined in hvigorfile: XXX' is reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-183
fileName: faqs-compiling-and-building-183
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:44"
---
# What should I do if the command execution is suspended on the daemon startup log or the compilation error "ReferenceError, TransformStream is not defined in hvigorfile: XXX" is reported?

**Symptom**

After the command is executed in the pipeline or command line, the following information is displayed in the daemon log:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/_4XkC7vkS_6_wcqCy_yqOQ/en-us_image_0000002345811941.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7EF8590AC47C2C169B0DD37F51C5FA0F4810D0141E2D3273493FC369BA17458)

Or, a compilation error is reported in the pipeline or command line:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/enm17LBFTLCGJe7R4KuTpg/en-us_image_0000002312015854.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD2850D2E7C4EEEDF9DA043DE3FFAB621F6B46D4549FDA79C9925E618D5C9B2E)

**Possible Causes**

The build system requires Node.js v18.0.0 or later. For details, see [Setting the Node.js Environment Variables](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section159168531288).

**Solution**

1. Check the Node.js version.

On Windows, open Command Prompt or PowerShell and run the following command. On macOS or Linux, open Terminal and run the following command.

```
node -v
```

Check the version output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/tL_o0d68TeSoGTc0FSV6MA/en-us_image_0000002284561689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3067BD13CD7E339AE322F6C35F3AD5582EE8562ECE0299316E9D7D9DC2502B6)

2. If the Node.js version is earlier than v18.0.0, consider using the Node.js package provided by DevEco Studio or Command Line Tools to configure system variables.

On Windows, open the environment variable settings and add the path of Node.js to **Path** under system variables. If the Node.js path is configured using the **NODE_HOME** variable, update the variable value accordingly. If Node.js of another version already exists in the system, add the Node.js path provided by the tool to the beginning of the Path variable to ensure that this version is used first. When using **NODE_HOME** to configure, check whether Path contains **%NODE_HOME %/bin** (Windows) or **$NODE_HOME/bin** (Mac/Linux) to ensure that the configuration takes effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/CxaOrXQ5SqG8mVy7CM1hBw/en-us_image_0000002284693797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=E38B44C373164FA6A934CF256DB857D74E1F3B9DE29BB9A82AE77EDE74FD5B06)

On macOS or Linux, you can set the Node.js environment variables by referring to [Setting the Node.js Environment Variables](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section159168531288).

Path of Node.js in DevEco Studio: **DevEco Studio installation directory*/DevEco Studio/tools/node**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/JqSq9X4PS-mrHa6dBzmBnw/en-us_image_0000002284546061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9610B0866034643FF34C104128AF35EA2AF0C0D7A44653AEA56410AD6FC04B2)

Path of Node.js in the Command Line Tools package: **Command Line Tools installation directory*/command-line-tools/tool/node**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/c5hOYCeMRfCkVN-EVxzPEQ/en-us_image_0000002284672673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E44E2191860CA3B4A1E7ED40E461D3CC4BE1A061CA457DF3BB745780446A5B7)

3. Upgrade the Node.js version in use to match the one provided by DevEco Studio or Command Line Tools. Run **node -v** in the specified path to check the version, and download the corresponding version from the Node.js official website: https://nodejs.org/dist/v18.20.1/.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/uCO6nydPSf2KbCpShnY_TQ/en-us_image_0000002277140989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A36313AE565F829CB4552B17E0A27BB26C44DCE36E5DEB212E4A97104F6A1708)
