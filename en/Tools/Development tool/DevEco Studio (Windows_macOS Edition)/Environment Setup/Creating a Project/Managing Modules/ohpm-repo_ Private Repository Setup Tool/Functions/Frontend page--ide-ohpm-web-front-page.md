---
title: "Frontend page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-web-front-page
fileName: ide-ohpm-web-front-page
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:50"
---
# Frontend page

After ohpm-repo is started, you can access the ohpm-repo page using a browser. The access path is **http://*<Deployment server IP address>*:*<Listening port>** or **https://*<Deployment server IP address>*:*<Listening port>**. **http** or **https** indicates the network protocol of ohpm-repo, **<Deployment server IP address>** is the IP address of the server where ohpm-repo is deployed, and **<Listening port>** is the listening port. All these can be configured in the [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen) option of the ohpm-repo configuration file.

For example, deploy ohpm-repo on the server whose IP address is **192.168.10.10**. If you do not know the IP address of the ohpm-repo server, run the **ifconfig** command on Linux or macOS, or run the **ipconfig** command on Windows to view the IP address. In addition, set **listen** in the ohpm-repo configuration file to **0.0.0.0:8088**. The URL for accessing the ohpm-repo page is **http://192.168.10.10:8088**.

- The default administrator account is automatically created for ohpm-repo. The account name is admin and the password is 12345Qq!. To ensure the ohpm-repo account security, you are forced to change the password upon the first login. Set a new password and log in again.
- An anti-replay attack mechanism is added for APIs since ohpm-repo 5.0.2. Ensure that time is synchronized between the server where ohpm-repo is deployed and the client that accesses the ohpm-repo management page. If an error message indicating that the request is invalid is displayed, rectify the fault by referring to FAQs.

#### Home Page

The home page displays the package information stored in ohpm-repo and provides the search function, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/9jS1ya0BRpWpD9Nmoz8q8A/en-us_image_0000002821743487.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA2FC742E0E3C825855C852A1135DDF17B075AF790A646FA8CED05B3537B3435)

- Area 1: search area. The search function supports two-level filtering. You can select the target repository from the drop-down menu, then perform a fuzzy search for package names within the selected repository.
- Area 2: login and registration area. Users can log in to and register with the system. After login, users can access the background management page through this area.
- Area 3: package list area, which displays all packages that meet the search criteria. Click the summary of a package in the list to go to the package details page and view more information about the package. If ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/CyC-oXEbRMmGMMEeMTcUNA/en-us_image_0000002821823495.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=13DC4D0A58D41836DA62CB21FC88A50A74A7A391A2FA6EBEA7FC2339C5DDD64E) is displayed before the package name, you do not have the permission to access the package.

#### Package Details Page

The package details page displays details about the current package, which are primarily sourced from its internal files, along with its version history and download statistics. The following figure shows an example of this page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/lzibafuzSMaVpg8C50uDeA/en-us_image_0000002793023550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C85755794A00B1F6480BA05A119C1138931B0166DA665D1577E50270319A733)

- Area 1: area for displaying basic package information, which is obtained from the oh-package.json5 file of the package.
- Area 2: tab page area. You can select different tabs to display more information about the package.
  - Describe: displays the content of the README.md file of the package. The file records the introduction to the package by the developer.
  - Dependency: records package dependency information.
  - Dependent: records the information about dependent packages.
  - Versions: records all current version information and tag information of the package in ohpm-repo. You can click the version list to view the package information of the corresponding version and the upload time of different version packages and their number of downloads in the last week.
  - ChangesLog: displays the content of the CHANGELOG.md file of the package. The file records the update logs of the package.
- Area 3: tab details area, which displays details about the selected tab.
- Area 4: area for displaying additional information about the package, including the contributor (obtained from the author field in the oh-package.json5 file), uploader (user who uploads the package to the ohpm-repo), and downloads statistics (displayed only on the details page of the latest package version). The downloads statistics cover the weekly downloads data of all versions in the last year. You can click different positions in the weekly downloads data curve to obtain the weekly downloads data in a specified period.
