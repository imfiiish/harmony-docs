---
title: "Storage Plugin Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-plugin-configuration
fileName: ide-ohpm-repo-plugin-configuration
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Storage Plug-in Customization"
updated: "2026-12-03 06:52:00"
---
# Storage Plugin Configuration

Since version 2.2.0, ohpm-repo supports custom storage plugins (the ohpm CLI tool 1.7.0 or later is required), allowing you to develop custom storage plugins to connect to your own storage system. If you want to store third-party package files in ohpm-repo on Huawei Cloud Object Storage Service (OBS) or other cloud storage platforms, perform the following steps to customize a storage plugin:

When you use a custom storage plugin to connect to your storage system, if there is network communication involved, use the HTTPS protocol to ensure secure data transmission.

#### Preparations

1. Download and decompress the ohpm-repo tool package.
2. Go to the root directory where ohpm-repo is deployed and move the tsconfig.json template file to the root directory where ohpm-repo is decompressed.
3. You are advised to save the CustomStorage.ts file in the template file to the plugins folder in the root directory where ohpm-repo is decompressed.

#### Editing the CustomStorage.ts File to Implement the StoragePlugin Interfaces

Open the **CustomStorage.ts** template file and compile code to implement the interface class StoragePlugin and implement the following basic functions: **init**, **save**, **delete**, **download**, and **getDownloadUrl**. The name of the implementation class CustomStorage can be customized.

When the custom storage plugin is used, the **db** storage location must be **MySQL**.

The interface class StoragePlugin contains the following five functions, which need to be implemented in the implementation class:

```
// The interface class of storage plugins is defined as follows:
export interface StoragePlugin {
 
  /**
   * Initializing the plugin
   */
  init(): Promise<void>;
 
  /**
   * Uploading files
   * @param srcPath Local path of the file to be uploaded
   * @param packageInfo: Detailed information about the package to be uploaded, including the package name (including the organization name) and package version. The package name is packageInfo.packageName, and the package version is packageInfo.version.
   * @returns Response information
   */
  save(srcPath: string, packageInfo: any): Promise<string>; 
  /**
   * Deleting files
   * @param savedResponse Response value of the uploaded file
   * @returns Deletion result: true indicates that the deletion is successful.
   */
  delete(savedResponse: string): Promise<boolean>;
 
  /**
   * Obtaining the data of the uploaded file
   * @param savedResponse Response value of the uploaded file
   * @returns Obtaining the file content (data format: buffer)
   */
  download(savedResponse: string): Promise<Buffer>;

   /**
   * Obtaining the file download URL based on the result character string generated after the file saving
   * @param savedResponse Result string after the file saving
   */
  getDownloadUrl(savedResponse: string): Promise<string>;
}
```

1. init
  Implements the initialization. You can customize some parameter information required by the plugin at **store.config** of the **config.yaml** configuration file, and can use the **getStorageConfigInfo()** function to read the custom parameter information in the configuration file.
2. save
  Implements the upload of local files. The return value is a character string, which identifies the uploaded file. The input parameters of the function are **srcPath** (local path of the file to be uploaded) and **packageInfo** (optional).
  During the implementation of the **save** method, three types of files need to be uploaded for each third-party package:
  - Package file (for the HAR package, there is one file <package_name>.har; for the .tgz package, there are two files <package_name>.har and <package_name>.hsp)
  - Metadata file (metadata.json file)
  - Documentation files (readme.md and changelog.md files)
  The file names of the latter two file types are the same in each different third-party package. Therefore, store the files in different locations or use different file names to prevent the files from being overwritten.
3. delete
  Implements the deletion of the uploaded file. The input parameter of the function is **savedResponse**, indicating the information returned after the uploaded file is saved. The input parameter information can be used to locate and delete the uploaded file. The return value indicates the deletion result and is of the Boolean type.
4. download
  Implements the reading of the uploaded file. The input parameter of the function is **savedResponse**, indicating the information returned after the uploaded file is saved. The input parameter information can be used to locate and read the uploaded file. The read information is returned with the data type of buffer.
5. getDownloadUrl
  Implements the acquisition of the download URL of the uploaded file. The input parameter of the function is **savedResponse**, indicating the information returned after the uploaded file is saved. The input parameter information can be used to locate and read the uploaded file. The obtained download URL is returned with the data type of string.

1. To implement the preceding five functions, the interface class StoragePlugin and the getStorageConfigInfo method need to be referenced for the CustomStorage.ts plugin file. Therefore, you need to correctly fill the reference addresses based on the location of the current CustomStorage.ts plugin file. The addresses of the referenced interface class and method are as follows:
  - Location of the file containing the getStorageConfigInfo method: *ohpm-repo decompression root directory*/libs/common/getStorageConfigInfo
  - Location of the file containing the interface class StoragePlugin: *ohpm-repo decompression root directory*/libs/plugins/storage/customStorage/StoragePlugin
2. If the CustomStorage.ts plugin file is stored in the default location (in the plugins folder in the root directory where ohpm-repo is decompressed), the default addresses of the interface class StoragePlugin and the getStorageConfigInfo method referenced in the CustomStorage.ts plugin file are as follows:
  - import {StoragePlugin} from '../libs/plugins/storage/customStorage/StoragePlugin';
  - import {getStorageConfigInfo} from '../libs/common/getStorageConfigInfo';

#### Using the Plugin File and Starting ohpm-repo

1. Install the necessary npm package.
  Install the typescript package and compile .ts files into .js files.
  ```
  $ npm i typescript -g
  ```
2. Compile the plugin files.
  - If CustomStorage.ts is stored in the plugins folder in the ohpm-repo installation root directory, run the compilation command in the ohpm-repo installation root directory.
    ```
    $ tsc
    ```
  - After the command is executed successfully, the compiled CustomStorage.js file is generated in the plugins/outDir folder in the directory where ohpm-repo is decompressed.
    If **CustomStorage.ts** is not stored in the **plugins** folder, modify the **include** and **outDir** parameters in the [tsconfig.json](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-template-file#section14188258114612) file. **include** and **outDir** specify the storage directory of the plugin code to be compiled and the storage location of the compiled file, respectively. Then, run the **tsc** command in the root directory where ohpm-repo is decompressed.
    ```
    // Default configuration in the tsconfig.json file
    // Default value: The plugin is stored in ./plugins, and the compiled file is stored in ./plugins/outDir.
    "include": "plugins/*"          // Location of the plugin file
    "outDir": "./plugins/outDir"    // Location of the compiled file
    ```
3. Specify the location for storing the compiled file.
  The **CustomStorage.js** file obtained after compilation must be in the same-level directory as the **CustomStorage.ts** file. Otherwise, runtime errors may occur. By default, the output is stored in **./plugins/outDir**. You need to copy the **CustomStorage.js** file to **./plugins** at the same level directory as the **CustomStorage.ts** file. (After ohpm-repo is started successfully, delete the **CustomStorage.ts** file.)
4. Edit the configuration file.
  To ensure that ohpm-repo can correctly load the custom storage plugin, you need to modify the **config.yaml** configuration file. The modification mainly involves the **store** configuration option.
  ```
  // Reference format of the store configuration option in the configuration file
  store:
    type: custom    
    config:        
      export_name: CustomStorage         
      plugin_path: plugins/CustomStorage.js    
      custom_field: "test" 
      #server: http://localhost:8088
  ```
  **Parameter description**
  - type indicates the plugin name. For a custom plugin, the value must be custom.
  - config indicates the plugin configuration option. The options are as follows:
    - export_name is mandatory and is an implementation class name defined in the CustomStorage.js plugin file. If the implementation class is CustomStorage, the value of export_name is CustomStorage.
    - plugin_path is mandatory and indicates the storage path of the compiled CustomStorage.js plugin file. The value can be an absolute path or a relative path. The base of the relative path is the root directory where the ohpm-repo tool package is decompressed.
    - custom_field is optional. Multiple configuration items are supported. Each item consists of a name and a value. The value is a string, which can be read by using the getStorageConfigInfo() function in the CustomStorage.ts plugin file. The configuration parameter custom_field has been added by referring to the preceding format of store. Therefore, the return result of the getStorageConfigInfo() function contains the attributes with the same names as the configuration options in custom_field.
    - server is optional and indicates the address for downloading the repository content. If host in the [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen) configuration option is 0.0.0.0 and the local host has multiple network interfaces, this option is mandatory.
      - The value format of server is as follows: <**proto** in [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen)>://<host>:<**port** in [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen)>.
      - If the value of host in [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen) is not 0.0.0.0, server uses the full value of listen by default. For example, if the value of listen is 127.0.0.1:8088, the default value of server is http://127.0.0.1:8088.
      - If host in listen is set to 0.0.0.0, the default value of host in server is determined as follows: If the local host has only one network interface, the default value is the IPv4 address of the network interface. If the local host has multiple network interfaces, the default value is the IPv4 address of the first detected network interface. In this case, you are advised to manually change the value of host to the correct local IP address or domain name. For example, if listen is 0.0.0.0:8088, set server to http://<*Local IP address*/*Domain name*>:8088.
      - If the ohpm-repo service needs to be accessed through the reverse proxy, this field must be set to the domain name of the reverse proxy server.
5. Deploy the ohpm-repo service.
  After the preceding operations, deploy the service based on the ohpm-repo deployment guide.
