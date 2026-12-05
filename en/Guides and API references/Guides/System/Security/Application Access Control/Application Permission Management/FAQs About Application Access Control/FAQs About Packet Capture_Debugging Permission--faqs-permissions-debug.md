---
title: "FAQs About Packet Capture/Debugging Permission"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/faqs-permissions-debug
fileName: faqs-permissions-debug
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > FAQs About Application Access Control"
updated: "2026-12-02 11:53:25"
---
# FAQs About Packet Capture/Debugging Permission

#### ohos.permission.kernel.NET_RAW

**Constraints**

- This permission can be applied for only on PCs/2-in-1 devices.
- On a PC/2-in-1 device, a binary can apply for the ohos.permission.kernel.NET_RAW permission to capture network packets. To use this permission, you need to use sudo to escalate privileges for the permission to take effect.

**How to Use**

Take the [tcpdump tool](https://gitcode.host/OpenHarmonyToolkitsPlaza/tcpdump) as an example. When using the [binary sign tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/binary-sign-tool) to sign the tool, configure the ohos.permission.kernel.NET_RAW permission in the **module.json** file.

```
{
    "requestPermissions": [
        {
            "name": "ohos.permission.kernel.NET_RAW"
        }
    ]
}
```

In the hishell terminal, use **sudo** to escalate privileges and execute **tcpdump** with the ohos.permission.kernel.NET_RAW permission. After the authentication is successful, you can perform the following operations:

- You can create a socket of the PACKET type using the PF_PACKET protocol family, and directly capture raw network frames at the data link layer.
- You can use the NETLINK_ROUTE and NETLINK_GENERIC types of netlink sockets to communicate with the kernel, and query and manage network interfaces.

```
# Example
sudo ./tcpdump
```

#### ohos.permission.kernel.DEBUGGER

**Constraints**

- This permission can be applied for only on PCs/2-in-1 devices.
- Only processes with the same UID can be debugged.
- On a PC/2-in-1 device, after a binary or application requests the ohos.permission.kernel.DEBUGGER permission, it can be used as the debugging party to debug the following content with the same UID:
  1. Self-signed binaries
  2. Applications or binaries signed by the debug certificate
  3. Applications or binaries signed by the release certificate and granted the ohos.permission.kernel.ALLOW_DEBUG permission

**How to Use**

Take the [high-performance debugger LLDB](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/debug-lldb) as an example. When using the [binary signing tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/binary-sign-tool) to sign the application, configure the ohos.permission.kernel.DEBUGGER permission in the **module.json** file.

```
{
    "requestPermissions": [
        {
            "name": "ohos.permission.kernel.DEBUGGER"
        }
    ]
}
```

On the HiShell endpoint, use the LLDB tool with the ohos.permission.kernel.DEBUGGER permission to attach to the debug_bin signed by the debug certificate in ATTACH mode for debugging.

```
# Example:
# Confirming that the UIDs are consistent
UID            PID  PPID C STIME TTY          TIME CMD
20020109     50262 32365 0 17:29:41 ?     00:00:00 lldb
20020109     52219 50262 0 17:31:15 ?     00:00:00 lldb-server
20020109     57631 13564 0 17:31:15 ?     00:00:00 debug_bin

# Attaching to the target process
(lldb) process attach --name debug_bin
```

#### ohos.permission.kernel.ALLOW_DEBUG

**Constraints**

- This permission can be applied for only on PCs/2-in-1 devices.
- On a PC/2-in-1 device, a binary or application that has requested the ohos.permission.kernel.ALLOW_DEBUG permission can be debugged by another binary or application that shares the same UID and possesses the ohos.permission.kernel.DEBUGGER permission.
  In addition, when you use a real device for debugging in DevEco Studio, if the application on the PC/2-in-1 device uses the release signature and is configured with the ohos.permission.kernel.ALLOW_DEBUG permission, the application can also be attached for debugging.

**How to Use**

The following describes how to debug a PC application on a real device in DevEco Studio. You need to configure the ohos.permission.kernel.ALLOW_DEBUG permission in the **module.json5 **file of the application.

```
{
    "requestPermissions": [
        {
            "name": "ohos.permission.kernel.ALLOW_DEBUG"
        }
    ]
}
```

In the process list of the DevEco Studio debugger, you can view the process of the released application with the ohos.permission.kernel.ALLOW_DEBUG permission. Select the target process and attach it for debugging. For details, see [Debugging Your App](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-app).
