---
title: "Publishing a Shared Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-har-publish
fileName: ide-har-publish
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > Developing, Publishing, and Managing Shared Packages"
updated: "2026-12-03 06:51:44"
---
# Publishing a Shared Package

#### Publishing a HAR

You can publish a HAR for it to be installed and referenced by other developers. The following describes how to publish a HAR.

To the OpenHarmony third-party library central repository mentioned below, only HARs can be published, but not HSPs. To share an HSP in an app, release it to a private repository. For details, see [ohpm-repo: Private Repository Setup Tool](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-overview).

1. Add the following files to the HAR module directory (in the same directory as the **src** folder):
  - README.md file: contains the description, reference mode, and more necessary information of the HAR.
  - CHANGELOG.md file: contains the version changes of the HAR.
  - LICENSE file: contains the license of the HAR.
2. [Rebuild the HAR module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-har#section7892044183814) to generate a .har file.
  If the **version** field in the module-level **oh-package.json5** file of the HAR package is modified, choose **Build** > **Clean Project** in DevEco Studio and then perform a full rebuild.
3. Run the following ssh-keygen command to generate public and private keys:
  ```
  ssh-keygen -m PEM -t RSA -b 4096 -f ~/.ssh_ohpm/mykey
  ```
  1. ~/.ssh_ohpm/mykey is the path to the private key file mykey. Before running the command, ensure that the directory where you want to save the private key file exists.
  2. The public key file in .pub format is stored in the same directory as the private key file.
  3. As ohpm supports only key-based authentication, be sure to enter the password when generating the public and private keys.
4. Log in to the [OpenHarmony Third-Party Library Repository](https://ohpm.openharmony.cn/#/en/home). Then click **Personal Center** in the upper-right corner of the home page, click the button to add an ohpm public key, and paste the content of the **mykey.pub** file to the public key text box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/RqcppvlqQISb-ABlGIBVNw/en-us_image_0000002821742451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=992BC80EFF1912CC2B2866FD4DBE32A28BDEC416D48EB5357B2D4ABD239A8177)
5. Open the command line tool and run the following command to set the **key_path** field in the .ohpmrc file to the path of the private key file:
  ```
  ohpm config set key_path  ~/.ssh_ohpm/mykey
  ```
6. Return to the **Personal Center** page of the [central repository for OpenHarmony third-party libraries](https://ohpm.openharmony.cn/#/en/home), copy the publish ID, and paste it to the .ohpmrc file by running the following command:
  ```
  ohpm config set publish_id your_publish_id
  ```
7. Run the following command to publish the HAR:
  ```
  ohpm publish <HAR path>
  ```

#### Publishing an HSP

To share an HSP within an app, compile to generate a .tgz package and upload the HSP to the private repository.

1. Click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/RJ54pdCoSJuihQ0bbp_BTQ/en-us_image_0000002792862542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE560F34A3C9442E89F403C1BE59F7950BCC7616DD88AB545E165AB28197365F) icon on the toolbar to switch the build mode to release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/o-psOcAFR-CGegIJytClUQ/en-us_image_0000002821822441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AEF9044216AC966AC4BF1EEF41C6B7ED7667C656BD8AFC96B644D373208235C)
2. Select the root directory of the HSP and choose **Build** > **Make Module ${*libraryName*}** to start the build.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/Ed3Bj9XAQQyXSqrawlx3tw/en-us_image_0000002793022506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=99E88D1C8292941C898203422C964DBE2F5F14BC161039D4D06D821D9A9860CB)
  After the build is complete, the .tgz file is generated in the **build** folder. You can then upload it to a private repository.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/CYeJzRZETGa2fevNDyDniQ/en-us_image_0000002821742453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=771E08A8A922B65EBC88B7B3A0294822D726C363D1B9A41014F7B20B51487C70)
3. Upload the HSP to a private repository. For details, see [Publishing Third-Party Libraries to ohpm-repo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-quickstart#section1710514092415).
