---
title: "Accessing the Network Using the Emulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-access-network
fileName: ide-emulator-access-network
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Using the Emulator"
updated: "2026-12-03 06:51:26"
---
# Accessing the Network Using the Emulator

#### Accessing the Internet

Emulators can access the Internet through the network of the local computer.

The emulator leverages the local computer's Ethernet or WLAN connection, sharing the same network resources. If the network connection fails, check whether local network access is restricted (for example, on a corporate intranet). If network access is restricted, configure a network proxy on the emulator by following the instructions in [Network](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-more-features#section206461549731).

If a digital certificate is required to access the network, install the digital certificate by following the instructions in [How do I install a digital certificate for initiating HTTPS requests](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-27).

Since the emulator's virtual Ethernet remains in a connected state, disconnecting the local computer's network or the Wi-Fi within the emulator will not put the emulator into a fully disconnected network state.

Since version 26.0.0, [network disconnection simulation](#section115741355151910) is supported.

#### Accessing the Local Network

Create a network server on the local computer. The emulator can access the server on the local computer through 10.0.2.2:<*localPort*>. 10.0.2.2 is the default gateway of the emulator.

#### Enabling Mutual Access Between Two Emulators

If two emulators need to communicate with each other, perform the following steps:

1. Run emulators A and B on the local computer. The device IP address of the emulator is 10.0.2.15.
2. On emulator B, set the server to listen for 10.0.2.15:<serverPort>.
3. On the local computer, set redirection from the local computer (localhost:<localPort>) to emulator B (10.0.2.15:<serverPort>). For example:
  ```
  hdc -t 127.0.0.1:5555 fport tcp:<localPort> tcp:<serverPort>
  ```
  **127.0.0.1:5555** is the HDC service port number of emulator B, which can be queried using the **hdc list targets** command.
4. On emulator A, set the client to connect to 10.0.2.2:<localPort>. 10.0.2.2 indicates the default gateway of the emulator.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/ElwBQ_F-Syyi2BI3flbR6A/en-us_image_0000002821741939.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AC38ADEB9F3FCD4E1039D9AFC9CDFFA2B4BF11097FE1B18E8A28BECDEFA084E)

#### Network Disconnection Simulation

Since version 26.0.0, the emulator supports network disconnection simulation. After launching the emulator, swipe down to open the control center and enable airplane mode to simulate network disconnection and debug app behaviors under this condition.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/vzcd15fYRLGYSzDkB-lpKA/en-us_image_0000002792862030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F259EDC98F11A4C968FF958728038E7024AE2EF064DC5E1405554149B529E4DF)
