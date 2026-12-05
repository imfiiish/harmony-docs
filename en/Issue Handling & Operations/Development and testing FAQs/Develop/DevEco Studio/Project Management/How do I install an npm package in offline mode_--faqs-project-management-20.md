---
title: "How do I install an npm package in offline mode?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-20
fileName: faqs-project-management-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:29"
---
# How do I install an npm package in offline mode?

Prerequisites

- A PC with Internet access is available.
- A PC in the offline environment with Node.js installed is available.
- The PC in the offline environment has the Verdaccio tool installed.

1. On the PC with Internet access, use npm-pack-all to package all dependencies into .tgz files.
  1. Install npm-pack-all: npm install -g npm-pack-all.
    This will also install the husky package, which is a dependency for npm-pack-all.
  2. Download the required dependencies: npm install -g *bundleName*. The following figure uses webpack as an example, that is, npm install -g webpack.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/BsNTNiJ9RaKQvQQGeJULQQ/en-us_image_0000002229758193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=20EA238A16DAB808C7B761217E6A731C376DDD284B1BD700F2D800314941D0DE)
  3. Run the cd C:\Users\*User name*\AppData\Roaming\npm\node_modules\*bundleName* (for example, webpack) command to go to the global npm package path, and then run the npm-pack-all command to create a .tgz file.
2. Transfer the .tgz file to the PC in the offline environment. Then, run the npm install *XXXX*.tgz command on that PC to install the .tgz file.
3. After successfully installing the .tgz file, configure the npm registry path on the offline PC to the local path.
  1. On the PC in the offline environment, run the verdaccio command.
  2. After the command is executed successfully, a local npm server is set up. In a new CLI, run the npm config set registry http://127.0.0.1:4873 command to set the npm registry. Then, run the npm config get registry command to check whether the setting is successful.![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Y_hxSNpbS76ZkyjIA-rqrg/en-us_image_0000002194317944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D5760EE025E2452B4F7E949F43CB524CA23CD616610CB1C64A7C3B6FAC5B2E7)
4. With the local npm server set up, you can update your project's npm dependencies even in the offline environment.
  1. Go to the project directory and run npm install to install or update npm dependencies.
  2. Note: If the error message "404 Not Found 'xxx'" is displayed during the installation, the required dependencies are missing. In this case, you will need to copy the missing dependency files from an online environment and follow the same process as described above.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/beKzaNTbQx-vBQOw6OiKbA/en-us_image_0000002229603725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=E075DD85C519440627B75E895FC9D4560D9EB6FE9CAE5BC9CE9DC1360FB764D7)
