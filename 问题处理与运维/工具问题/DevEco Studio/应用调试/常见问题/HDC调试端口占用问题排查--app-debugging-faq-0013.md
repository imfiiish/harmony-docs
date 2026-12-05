---
title: "HDC调试端口占用问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0013
fileName: app-debugging-faq-0013
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试 > 常见问题"
updated: "2026-10-27 03:15:24"
---
# HDC调试端口占用问题排查

**Q：在设备中运行HAP时，提示"Hdc server port XXXX已被使用。请配置环境变量'OHOS_HDC_SERVER_PORT'并重启DevEco Studio。"**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/zI5ZJamDTHGfPFeECKyD9Q/zh-cn_image_0000002802394017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=08011F1B2433FA536AA97CBFD6FE78E7AB5BDE9FCBF8AAC56FF0DEFACBE778EC)

**A**：HDC的默认端口8710导致服务无法启动。解决方法如下：

方式一：结束掉占用该端口的应用。

1. 运行CMD命令行工具，输入"netstat -ano | findstr 端口号"，查询占用端口号的进程PID。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/qjqmQQJVR_GT8uLBNrRP6Q/zh-cn_image_0000002802394019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=728882127FA978ED41F34668776E2EF5CC49E8C813C8FC29380F133C05CB0EBD)
2. 打开任务管理器，选择详细信息页，查看PID对应的应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/8AJAbyvfTfyhhWPzW8JPIg/zh-cn_image_0000002773154174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=45EB0999EC162575CCBBDE6D8C2D849A08041C8852BD916C5AC02FD99A82558A)
3. 结束掉对应应用后，重启DevEco Studio。

方式二：为HDC端口号设置其他的环境变量。

- Windows环境变量设置方法：
  在**此电脑 > 属性 > 高级系统设置 > 高级 > 环境变量**中，添加变量名OHOS_HDC_SERVER_PORT，变量值设置为任意未占用的端口，例如7035。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/s_XjcosWQkSll3FnY_GXiQ/zh-cn_image_0000002802353941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EE2082BB17A27E5BE74C4A2F27C5F00B09BDC641819C41DD46F9A7E64E525B6)
  环境变量配置完成后，关闭并重启DevEco Studio。
- macOS环境变量设置方法：
  1. 打开终端，执行以下命令，根据输出结果执行不同命令。
    ```
    echo $SHELL
    ```
    如果输出结果为/bin/bash，则执行以下命令以打开.bash_profile文件。
    ```
    vi ~/.bash_profile
    ```
    如果输出结果为/bin/zsh，则执行以下命令以打开.zshrc文件。
    ```
    vi ~/.zshrc
    ```
  2. 按字母"i"，进入Insert模式。
  3. 输入以下内容，添加OHOS_HDC_SERVER_PORT端口信息。
    ```
    OHOS_HDC_SERVER_PORT=7035
    launchctl setenv OHOS_HDC_SERVER_PORT $OHOS_HDC_SERVER_PORT
    export OHOS_HDC_SERVER_PORT
    ```
  4. 编辑完成后，单击Esc键退出编辑模式，然后输入":wq"并单击Enter键保存。
  5. 执行以下命令，使环境变量生效。
    如果步骤1打开的是.bash_profile文件，请执行如下命令：
    ```
    source ~/.bash_profile
    ```
    如果步骤1打开的是.zshrc文件，请执行如下命令：
    ```
    source ~/.zshrc
    ```
  6. 环境变量配置完成后，关闭并重启DevEco Studio。

方式三：如果查询端口未被占用，检查端口是否被防火墙拦截。如果被拦截，放行端口，然后重启DevEco Studio重新尝试。
