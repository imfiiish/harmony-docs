---
title: "Template File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-template-file
fileName: ide-ohpm-repo-template-file
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Storage Plug-in Customization"
updated: "2026-12-03 06:52:01"
---
# Template File

The template file contains two files required by the storage plugin: **CustomStorage.ts** and **tsconfig.json**.

#### Plug-in Template CustomStorage.ts

```
import {StoragePlugin} from '../libs/plugins/storage/customStorage/StoragePlugin';  // This default reference address of the interface class StoragePlugin is used if the CustomStorage.ts plug-in file is stored in the default location (in the plugins folder in the root directory where ohpm-repo is decompressed).
import {getStorageConfigInfo} from '../libs/common/getStorageConfigInfo';           // This default reference address of the getStorageConfigInfo method is used if the CustomStorage.ts plug-in file is stored in the default location (in the plugins folder where ohpm-repo is decompressed).
export class CustomStorage implements StoragePlugin {
  async init(): Promise<void>{
    // Reference format of the store configuration option in the configuration file
    // store:
    //   type: custom    // The storage type of store is custom (user-defined).
    //   config:         // Configuration information: export_name and plugin_path are mandatory.
    //     export_name: ExampleDemo          // Plug-in class name, for example, ExampleDemo
    //     plugin_path: ../plugins/storage/customStorage/ExampleDemo.js    // Location of the plug-in file
    //     configInfo1: "info1";             // (Optional) Customized configuration information 
    //     configInfo2: "info2";             // (Optional) Customized configuration information
    //     ...
    // You can use the getStorageConfigInfo() function to obtain the customized configuration information at store.config in the config.yaml configuration file.
    const configStorageInfo = await getStorageConfigInfo();
    //For example, when configInfo1 and configInfo2 are defined at store.config, the information can be read.
    const configInfo1 = configStorageInfo.configInfo1 as string; //The obtained value of configInfo1 is info1.
    const configInfo2 = configStorageInfo.configInfo2 as string; //The obtained value of configInfo2 is info2.
  };

  /**
   * Saving data to specified storage based on the local path of the file
   * @param srcPath: local path of the file to be uploaded
   * @param packageInfo: (Optional) Detailed information about the package to be uploaded, including the package name (including the organization name) and package version. The package name is packageInfo.packageName, and the package version is packageInfo.version.
   * @returns Information returned after the uploaded file is saved: The information can be used to identify the file, facilitating file deletion and reading.
   */
  async save(srcPath: string, packageInfo: any): Promise<string>{
    let savedResponse: string;
    return savedResponse;
  };

  /** Locating the file based on the information returned after the file is uploaded, deleting the file, and returning the deletion result
   * @param savedResponse: information returned after the uploaded file is saved
   * @returns Deletion result: true indicates that the deletion is successful.
   */
  async delete(savedResponse: string): Promise<boolean>{
    let isDeleteSuccess: boolean;
    return isDeleteSuccess;
  };

  /**
   * Locating the file based on the information returned after the file is uploaded and obtaining the file content (data format: buffer)
   * @param savedResponse: information returned after the uploaded file is saved
* @returns Obtaining the file content (data format: buffer)
   */
  async download(savedResponse: string): Promise<Buffer>{
    let fileContent: Buffer;
    return fileContent;
  };

 /**
   * Obtaining the file download URL based on the result character string generated after the file saving
   * @param savedResponse Result string after the file saving
   */
  async getDownloadUrl(savedResponse: string): Promise<string>{
    let fileDownloadUrl: string;
    return fileDownloadUrl;
  };
}
```

#### Configuration File tsconfig.json for TS Compilation

```
// The tsconfig.json file specifies the compilation options and the files required for the compilation in the root directory. The custom plugin file (.ts) is compiled into a .js file.
{
  "include": [
    "plugins/*" // Location of the plug-in file
  ],
  "compilerOptions": {
    "target": "es2016",
    "experimentalDecorators": true,
    "emitDecoratorMetadata": true,
    "module": "commonjs",
    "rootDir": "./plugins",
    "typeRoots": [
      "./node_modules/@types"
    ],
    "types": [
      "node",
    ],
    "resolveJsonModule": true,
    "outDir": "./plugins/outDir",   // Output location of the file after the compilation
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "alwaysStrict": true,
    "strict": false,
    "noImplicitReturns": true,
    "skipLibCheck": true
  }
}
```
