---
title: "How do I use Charles to capture packets?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-55
fileName: faqs-network-55
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:00"
---
# How do I use Charles to capture packets?

1. When Charles displays a confirmation dialog box during environment setup, click Allow to connect to the mobile phone.
2. Certificates in .crt format are not supported. You need to convert the certificates to the .pem format before installation.
3. Charles cannot capture packets of the upload and download APIs in the @ohos.request module.

Charles is a proxy tool used for network debugging and analysis, which allows you to view and debug the network communication between devices and servers. With this tool, you can monitor the network traffic of applications, modify requests and responses, and even simulate different network conditions. It provides the following functions:

- Intercepts HTTP and HTTPS network packets.
- Resends network requests to facilitate backend debugging.
- Modifies network request parameters.
- Intercepts and dynamically modifies network requests.
- Supports simulation of low-speed networks.

When using Charles to capture packets, you need to configure a Charles client proxy to forward application requests to the server. When you start Charles, it automatically sets the browser as a proxy. Once network requests are sent through the browser, Charles directly captures network packets of the network requests and their responses.

Charles can capture HTTP requests from both PCs and applications. To implement network capturing on a mobile device, you need to [configure the Charles proxy](#li9948mcpsimp). To capture HTTPS packets, you need to [download the Charles certificate](#li17228123363716) and [install the certificate](#li47368423374).

To use Charles, perform the following steps:

1. Install Charles.
2. Configure the Charles proxy.
  1. Check the IP address of Charles. Generally, the IP address is the same as the IP address of the PC.
    - To view the IP address of Charles, choose Help > Local IP Address.
    - To view the IP address of the PC, open the Run dialog box (press Win+R or click Search on the taskbar), enter cmd, and run ipconfig in the command line window.
  2. Set the debugging port number for Charles.
    - Choose Proxy > SSL Proxy Settings. In the Include area, click Add, and then add : to set Host and Port as * and add *:443 to set Host as * and Port as 443. Click OK.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/UgSOk1HDRt-pLlWbehlQkQ/en-us_image_0000002229604213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F434C54035D3093548C55B9CA8A06B641B52B045F0EF1E9604E6C3F2637698C)
    - Choose Proxy > Proxy Settings. In the HTTP Proxy area, set Port to the listening port of Charles, which is 8888 by default. Select Enable transparent HTTP proxying. Then click OK.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/XJT41nZ7RqW1hbx5nLaDlA/en-us_image_0000002194318440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=93519322309991028FEB856CF988D46F151FF28A98FA97C30337554AB053F3AC)
  3. Connect the mobile phone and PC to the same LAN. Enable manual proxy setup for Wi-Fi on the mobile phone, and set the host name and port of the server to the IP address and listening port of Charles.
    Tap the target Wi-Fi network to launch the setup screen. Select **Manual** from **Proxy**, and set the host name and port number of the proxy server to the IP address and listening port of Charles (that is, 8888). Then, enter the correct password to connect to the Wi-Fi network.
3. Download the Charles certificate.
  1. Install the Charles root certificate in a directory trusted by the PC.
    On the top menu bar, choose **Help** > **SSL Proxying** > **Install Charles Root Certificate** > **Install Certificate**. Set the storage location (the current user or local computer) and click **Next**. Select **Place all certificates in the following store**, click **Browse**, and set the certificate storage path to **Trusted Root Certification Authorities**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/-UNoRJOQSdeAD1aiAIDbPA/en-us_image_0000002194158828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC5FD4DF9A29F15640EFD585A6F374FFBB73A79975F94FADCFBA6580BAE8893A)
  2. Import the system root certificate to the mobile phone.
    Method 1: On the top menu bar, choose **Help** > **SSL Proxying** > **Install Charles Root Certificate on a Mobile Device or Remote Browser**. Access **http://chls.pro/ssl ->** via the browser of the mobile phone, and click **Download Now** to download the certificate to the mobile phone memory.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/6CynQkB2TWCZs0421-y8HQ/en-us_image_0000002229758713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE5C79F2ED41B97CDF1973AED267B11801E11F9D962BA9DC84ECDFFF04AFA01)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/2WgOPOsdS-aAUevXuHKjWA/en-us_image_0000002194318444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=786ECB2DF50E55B1F2DF96A41087E043B20B919289234A2079D5A8EF0CE3098E)
    Method 2: On the PC, choose **Help** > **SSL Proxying** > **Save Charles Root Certificate...** to save the certificate in **.pem** format to the local PC. Connect the mobile phone to the PC, and upload the PEM file to the phone through DevEco Studio (specifically, right-click the folder where the PEM file is to be uploaded, click **Upload...**, and select the PEM file).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/eJCNKJQlRhCBF-EOBGYSrw/en-us_image_0000002213656456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1769785FF1C283C86917B9116641E18D4C030920793C27A4B00276E197EB7D1)
4. Install the certificate.
  To install a certificate on a mobile phone, perform the following steps:
  On the mobile phone, go to **Settings** > **Security** > **More settings** > **Encryption and credentials**. Select **Install from storage**, and click **CA Certificate**. When you see a warning, click **Continue**, navigate to the downloaded certificate, click the certificate to install it. The certificate is successfully installed if a success message is displayed.
  | Selecting **Install from storage** | Clicking **CA Certificate** |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/bwZZ-vAlS1KYXKUzmyTOHA/en-us_image_0000002229758705.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=9010F547EB45F28AF383BD24F3037F3591BB09FD1E8B7373882874D74EB165BC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/h0IMJuT8SIi-W2bnXjqHWA/en-us_image_0000002229758709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A1FB689798251DF35CDA9318794F42736DFEEDD34CF61713755CDD3E5817F5) |
5. Filter network requests.
  Generally, the tool is expected to listen only for the requests sent by the specified directory server and filter out other network requests. To meet this requirement, you can use either of the following methods:
  1. On the main screen, press Ctrl+F to open the search box and enter the keywords to be filtered. Assume that the target address is www.charlesproxy.com. You only need to set the filter criteria in the Text to find area, select other options as needed, and click Find.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/qy7P3oW2QQGV95Ab9Q20bw/en-us_image_0000002229604209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=F16273171E3EA935775EEFC8DC5925363F7B28D2906DA25DADBA1BC1FB8DF9DA)
  2. On the menu bar of Charles, choose Proxy > Recording Settings. On the Include tab, click Add to add a project. Set the protocol information as required and start listening again. In this way, the tool listens only for network requests from the target website.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/QFGy_OEgRHaDdanuFWAA7Q/en-us_image_0000002194318436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130717Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAF499F1AC381D72B2593EF73420568FBE92E0EC0B7AFB61F27AC423281D3DF8)
