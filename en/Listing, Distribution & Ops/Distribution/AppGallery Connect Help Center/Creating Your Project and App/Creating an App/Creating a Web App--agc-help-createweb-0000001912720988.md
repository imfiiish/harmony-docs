---
title: "Creating a Web App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createweb-0000001912720988
fileName: agc-help-createweb-0000001912720988
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Creating Your Project and App > Creating an App"
updated: "2026-02-11 03:46:08"
---
# Creating a Web App

If you want to release your app on AppGallery or use services provided by AppGallery Connect, create an app in AppGallery Connect.

#### Before You Start

[Register as a Huawei developer](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [pass identity verification](https://developer.huawei.com/consumer/en/doc/start/atpopb-0000001062836624).

#### Creating an App

1. Sign in to AppGallery Connect and click Development and services.
2. Find and click your project.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114607.92382295494852996780798033077226:50001231000000:2800:48F1AEE5C4060A1366D91CB5F69D371B62A1B3381CAC8675ECCAC7B13D268B06.png)
3. If there is no app in the project, click Add app under Project settings > General information.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114607.99990826312790511254355907566500:50001231000000:2800:32A677074934DBBA49E4E0F92B787FC569210BF4A5A37EDD9BCA97E1609906CD.png)
  If an app exists in the project, expand the app list on the top and click **Add app**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114607.73051004602520423066505738818003:50001231000000:2800:BDDFAD1B776ED2DB0F3D54F7DA2771273FC4D8C3CBC848028702A222927C74D6.png)

1. Set parameters on the displayed page and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114607.65438547738271910816923824330419:50001231000000:2800:1A747803E7E14DC370B527389B79FCBE6843812CC4E39833CC9B09CD8A66D204.png)
  | Parameter | Description |
  | --- | --- |
  | Platform | Select **Web**. |
  | App name | An app name cannot contain vulgar or sensitive words related to pornography, gambling, and drugs. |
2. Add the AppGallery Connect SDK base package to your app as prompted.
  If your web app needs to integrate AppGallery Connect development services, copy the app configuration in the code snippet to the code for initializing the app (for example, the bottom of
  <body>
  ). If no integration is required, skip this step.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114607.80057145171597076526028296518948:50001231000000:2800:08ABC2B655F3D698EF620B2F9AA0B791EC696CC0A073D372DD8D8C60A5DA1725.png)
  If you modify the product or app information or change the settings of a development service, go to **Project settings** > **General information** and obtain the updated code snippet from the **SDK configuration** field in the **App information** area.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.96927769533221654609940690904079:50001231000000:2800:AD6F00A9B41D72C7FFC4AF63DE6EF492A973831991564204FFA251CE9B400108.png)
3. Click Finish. On the Project settings > General information page displayed, you can view the information about the created web app, including the app name, app ID, and OAuth 2.0 client ID (credential).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.79658361504550854426492539081133:50001231000000:2800:31EFC9C4EB47E0B41B1B8E74FB7087E8A785BAC543AFD9610D40FF502A6B87BF.png)

#### Configuring an App

After the web app is created, you can go to **Project settings** > **General information** to further configure the app information, including uploading an app icon, adding a callback URL, and configuring website restrictions. Complete these configurations as needed.

1. Upload an app icon in the App logo area. The icon must be a square of 216 x 216 px, in PNG format, and no larger than 500 KB.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.99598480026627921059982644738461:50001231000000:2800:16AA869C069C4825422AE5B350D288123EC67065641A2D503C84511B49AAB498.png)
  The app icon is displayed only on the callback page. You can configure it as needed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.20792701047431713470973641015942:50001231000000:2800:D92F26D2E8A7BC2FA714290EEFE12C801911C95D20D794F7290C14C530528823.png)
2. Set Callback URL to the callback URL of the app.
  - You can add a maximum of 50 callback URLs.
  - Each callback URL must be a valid URL starting with http:// or https:// and can contain a maximum of 255 characters. It cannot contain GET parameters, but can contain an IP address and a port number.
  - The full URL path must be matched.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.86284029908523591271866408459069:50001231000000:2800:305122E173C36266D4A328F90FAE544FBED0E91B2BABB0DE208F0DA9B37931AF.png)
3. To restrict access to the APIs of your web app so that only specified websites or IP addresses can call them, configure the allowed domain-based URLs in Access restrictions.
  You can set one or more URLs separated with a comma (,). The wildcard character (*) is supported.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260211114608.34473132809833448691647931535144:50001231000000:2800:A4A7914885B9AA17E3C9323D3FB6795F94959E70B05B2ACE84B23C2A51B4F993.png)
4. If you need to integrate SDKs of AppGallery Connect services, please refer to Getting Started with Web. To integrate other Huawei services, see the relevant development guide.
