---
title: "C++调试启动报错问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0006
fileName: app-debugging-faq-0006
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试 > 常见问题"
updated: "2026-10-27 03:15:22"
---
# C++调试启动报错问题排查

**Q：启动C++调试时出现错误，提示“Failed to connect to unix-abstract-connect://*********.sock: Connection shut down by remote side while waiting for reply to initial handshake packet”。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/bm17iQ-ERzSJ5DUg6e2Wfg/zh-cn_image_0000002766071482.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F4BA9826253FB4BF81A4C08CAEBB7ABBA1ECD5DCA7A403A7C1F76A48666E811)

A

：解决措施如下：

1. 如果设备镜像与DevEco Studio版本不匹配，请尝试更换设备镜像版本以解决问题。
2. 签名使用了release证书，请更换为debug证书。
3. 到设备路径 /data/local/tmp/ 下，删除debugserver文件夹，并重启设备。
4. MacOS下 /etc/hosts文件被修改，在/etc/hosts文件后添加如下内容：
  ```
  127.0.0.1 localhost
  255.255.255.255 broadcasthost
  ::1 localhost
  ```
  重启电脑使修改生效。

**Q：启动C++调试时出现错误，提示“com.huawei.bitfun.utils.DapRuntimeException: server already exited”。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/pxJZtdAZSmaRqjS7BZuFkQ/zh-cn_image_0000002795310523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=923A118BA1D28A0BCE7EF99F79F28C4E425A99E662A9106A0866C94AC337967A)

**A**：使用的sdk与DevEco Studio内置的sdk版本差异过大，请更新sdk或使用DevEco Studio内置的sdk进行调试。
