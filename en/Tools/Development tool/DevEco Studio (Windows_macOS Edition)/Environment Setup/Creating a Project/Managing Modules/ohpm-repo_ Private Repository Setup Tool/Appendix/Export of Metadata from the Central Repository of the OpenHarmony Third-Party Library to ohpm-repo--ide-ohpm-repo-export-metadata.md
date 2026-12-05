---
title: "Export of Metadata from the Central Repository of the OpenHarmony Third-Party Library to ohpm-repo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-metadata
fileName: ide-ohpm-repo-export-metadata
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix"
updated: "2026-12-03 06:51:56"
---
# Export of Metadata from the Central Repository of the OpenHarmony Third-Party Library to ohpm-repo

You can run the **export_pkginfo** and **batch_download** commands to export all packages from the central repository of the OpenHarmony third-party library in batch, and run the **batch_publish** command to upload the exported library to the deployed ohpm-repo instance in batch.

Ensure that you have run the **ohpm-repo install** and **ohpm-repo start** commands before running the following commands.

#### Obtaining the List of All Released Packages

Run the [export_pkginfo](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-export-pkginfo) command to export the list of packages released in the OpenHarmony Third-Party Library Repository.

```
ohpm-repo export_pkginfo --public-registry <Registry address of the central repository of OpenHarmony third-party libraries> --http-proxy <Optional proxy address>
```

Command output:

```
PS C:\Users\xxxxx\Desktop> ohpm-repo export_pkginfo  --public-registry https://ohpm.openharmony.cn/ohpm/
...
[xxxx-xx-xxTxx:51:46.664] [INFO] DEFAULT - Export 912 packages names success: save to "C:\Users\xxxxx\Desktop\pkgInfo_1712069506662.json".
```

```
// The pkgInfo_1712069506662.json file contains the list of packages of the public repository.
{
  "packageNameArray": [
    "@ohos/lottie-turbo@1.0.0",
    "@ohos/lottie-turbo@1.0.0-rc.0",
    "@ohos/lottie-turbo@1.0.0-rc.1",
    ...
  ]
}
```

#### Downloading Third-Party Packages in Batch

Run the [batch_download](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-batch-download) command to download all packages recorded in the **pkgInfo_xxx.json** file generated in the previous step.

If you only need to download some packages from the central repository, you can manually modify the **pkgInfo_xxx.json** file to specify the packages to be downloaded.

```
ohpm-repo batch_download <pkgInfo_xxx.json address> --public-registry <Registry address of the central repository of OpenHarmony third-party libraries> --http-proxy <Proxy address> --not-use-proxy <No proxy is used>
```

Command output:

```
PS C:\Users\xxxxx\Desktop> ohpm-repo batch_download C:\Users\xxxxx\Desktop\pkgInfo_1712069506662.json --public-registry https://ohpm.openharmony.cn/ohpm/
...
[2024-04-02T23:16:59.217] [INFO] default - A total of 912 package(s) successfully obtain download url.
[2024-04-02T23:16:59.217] [INFO] default - A total of 912 package(s) are successfully downloaded.
[2024-04-02T23:16:59.217] [INFO] default - A total of 912 package(s) are converted successfully.
[2024-04-02T23:16:59.217] [INFO] default - Packing the .zip file. . .
[2024-04-02T23:16:59.475] [INFO] default - save the .zip file to : "C:\Users\xxxxx\Desktop\batch_download_1712071006796.zip".
```

#### Batch Upload

Run the **batch_publish** command to upload all packages in the **batch_download_*xxx*.zip** package generated in the previous step to ohpm-repo in batch.

1. The batch_download_*xxx*.zip file contains the pkgInfo.json file, which records the file name, package name, organization, uploader, and tag of each package. The pkgInfo.json file is used to specify a user in the ohpm-repo database as the actual uploader of a package during batch upload and upload the tag of the package at the same time.
2. If a package in the OpenHarmony Third-Party Library Repository belongs to an organization (for example, A), and the ohpm-repo database has a designated uploader, but organization A does not exist in the ohpm-repo instance, the actual uploader of the package is regarded as empty after the batch_download command is executed and the system prompts the user to create organization A. During batch upload, a message is displayed, indicating that organization A does not exist in the ohpm-repo instance. The user needs to manually create organization A. To automatically add the organization, use the optional parameter --force in the batch_publish command to select an administrator as the owner of organization A and upload the package after organization A is automatically created.
3. Since ohpm-repo 5.3.0, multiple repositories can be configured for batch upload. The batch_publish command will, by default, publish packages downloaded via batch_download to a repository named ohpm within ohpm-repo. If the ohpm repository does not exist, an error is reported. In this case, use the --target-repo option of batch_publish to specify a target repository.

```
ohpm-repo batch_publish <batch_download_xxx.zip file address > --force
```

Command output:

```
PS C:\Users\xxxxx\Desktop> ohpm-repo batch_publish C:\Users\xxxxx\Desktop\batch_download_1712071006796.zip --force
...
[xxxx-xx-xxTxx:50:29.100] [INFO] default - all 912 package(s) are successfully published
[xxxx-xx-xxTxx:50:29.101] [WARN] default - You are using "filedb" to store data. If you have already started a repository service, please run `ohpm-repo restart` to restart the service.
```

If the data storage type of the ohpm-repo instance is **filedb**, run the **ohpm-repo restart** command to restart the ohpm-repo service so that data in the cache of the ohpm-repo instance can be refreshed. This operation will affect users who are using the ohpm-repo service. Notify them in advance.
