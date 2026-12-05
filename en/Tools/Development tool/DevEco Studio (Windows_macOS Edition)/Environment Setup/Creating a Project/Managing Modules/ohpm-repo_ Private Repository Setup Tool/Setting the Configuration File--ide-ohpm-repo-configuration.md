---
title: "Setting the Configuration File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration
fileName: ide-ohpm-repo-configuration
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:45"
---
# Setting the Configuration File

The **config.yaml** file is a key configuration file for ohpm-repo. You can use it to modify the default parameter settings, start the plugin, and extend functionality. This file is located in the **conf** directory under the directory where the ohpm-repo tool package is decompressed. ohpm-repo reads this file by default when running the **install** command.

Methods of modifying the configuration file after ohpm-repo is started successfully:

- A configuration file is specified when you run the install command before starting ohpm-repo for the first time: Find the specified configuration file, modify the file content, run the install command again to specify the modified configuration file, and then run the start command to start ohpm-repo.
- No configuration file is specified when you run the install command before starting ohpm-repo for the first time: By default, use the configuration file in the conf directory in the path where the ohpm-repo package is decompressed. Modify the file content and run the install and start commands again.

#### Default Settings

```
##### server configuration section #####
listen: localhost:8088        # You are advised to change it to a specific IP address or domain name.
# listen:
# - localhost:8088            # Listen on the local loopback address.
# - http://localhost:8088     # Listen on the local loopback address.
# - 0.0.0.0:8088              # Listen on all local addresses (INADDR_ANY).
# The protocol can be HTTP or HTTPS. The default protocol is HTTP.
# port: 1-65535 (Windows)/1024-65535 (Linux or macOS)

# Optional (mandatory when the listen value is an HTTPS address)
https_key: ''                 # Path of the key used by the HTTPS service (If this parameter is not configured, the default value '' is used.)
https_cert: ''                 # Path of the crt used by the HTTPS service (If this parameter is not configured, the default value '' is used.)

##### server deploy root section #####
deploy_root: ''                # Installation root directory. Only absolute paths are supported, and the directory must exist.

##### server numeric limit section #####
max_package_size: 500          # Maximum size of a package to be uploaded, (0, 500] in MB. If this parameter is not set or set to 0, the default value 500 is used.
max_extract_size: 800          # Maximum size of a package after decompression, in MB. If this parameter is not set or set to 0, the default value 800 is used.
max_extract_file_num: 30000    # Maximum number of files after decompression. If this parameter is not set or set to 0, the default value 30000 is used.
max_batch_package_num: 200     # Maximum number of .har and .tgz packages in the root directory of the ZIP package during batch upload. The value falls within (0,1000] and defaults to 200. If this parameter is not set or set to 0, the default value is used.
user_rate_limit: 100           # User access frequency control, (0, 10000] in times/h. If this parameter is not set or set to 0, the default value 100 is used.
fetch_timeout: 60              # Request/response timeout interval, (0, 3600] in seconds. If this parameter is not set or set to 0, the default value 60 is used.
keep_alive_timeout: 60         # Timeout interval for keeping a TCP connection, (0, 3600] in seconds. If this parameter is not set or set to 0, the default value 60 is used.
api_timeout: 60                # API timeout interval, (0, 3600] in seconds. If this parameter is not set or set to 0, the default value 60 is used.
upload_api_timeout: 300        # Timeout interval for the third-party package upload API, (0, 3600] in seconds. If this parameter is not set or set to 0, the default value 300 is used.
upload_lock_hour: 24           # Period (in hours) within which a new third-party package with the same name cannot be uploaded after all versions of a third-party package are removed. Value range: (0, 168]. If this parameter is not set or set to 0, the default value 24 is used.
upload_max_times: 100          # Maximum upload times of a single user within 24 hours. Value range: (0, 100000]. If this parameter is not set or set to 0, the default value 100 is used.
operation_log_retention: 100   # Retention period (in days) of operation logs in the database. If this parameter is not set or set to 0, the default value 100 is used.

##### metadata storage section #####
## The data storage type can be either filedb or mysql. Only one type can be configured.
db:                         # The value must be a YAML array.
  type: filedb
  config:                   # If you want to change the storage path and retain the old data, migrate the data files from the old path to the new path.
    path: ./db              # Local data storage path. If this parameter is not set, the default value <deploy_root>/db is used.

#db:                        # The value must be a YAML array.
#  type: mysql
#  config:
#    host: "localhost"      # Database host address
#    port: 3306             # Database port; value range: (0,65535]
#    username: tctAdmin         # Name of the account for signing in to the database
#    password: "password"   # Password of the account for signing in to the database (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
#    database: "repo"       # Database name

##### storage section #####
## The file storage type can be fs, sftp, or custom. Only one type can be selected.

store:                               # The value must be a YAML array.
  type: fs
  config:                            # If you want to change the storage path after uploading resources, migrate the data from the old path to the new path.
    path: ./storage                  # Storage path of the published third-party library. If this parameter is not set, the default value <deploy_root>/storage is used.
    #server: http://localhost:8088   # Address for downloading the repository. If this parameter is not set, the default value is used.

# If the file storage type is set to sftp, a maximum of three SFTP servers can be configured.
#store:                               # The value must be a YAML array.
#  type: sftp                         # The type of store can be sftp only when the type of db is mysql.
#  config:
#    location:
#      -
#        name: test_one_sftp          # Host name, which must be unique.
#        host: "localhost"            # Host address
#        port: 22                     # Host port; value range: (0,65535]
#        read_username: "read"        # Name of the user with read permission on the host
#        read_password: "password"    # Password of the user with read permission on the host (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
#        write_username: "write"      # Name of the user with write permission on the host
#        write_password: "password"   # Password of the user with write permission on the host (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
#        path: /source22              # File path relative to the SFTP root directory. The path must start with a slash (/) and the path folder must exist.
#      -
#        name: test_two_sftp
#        host: "localhost"
#        port: 24
#        read_username: "read"
#        read_password: "password"
#        write_username: "write"
#        write_password: "password"
#        path: /source24
#    #server: http://localhost:8088   # Address for downloading the repository. If this parameter is not set, the default value is used.

#store:
#  type: custom                                            # custom is a custom storage plugin type. For details about the development process of the custom storage plugin, see the guide document.
#  config:
#    export_name: CustomStorage                            # Class name of the export plugin
#    plugin_path: plugins/CustomStorage.js                 # Absolute path of the plugin or a path relative to the ohpm-repo software package. You are advised to place the plugin in the plugins directory of the software package.
#    custom_field: "test"                                  # Custom field. Obtain its value by importing the getStorageConfigInfo method from libs/common/getStorageConfigInfo.js.
#    #server: http://localhost:8088                        # Address for downloading the repository. If this parameter is not set, the default value is used.

##### use_reverse_proxy section #####
# The options are true and false (default). If a reverse proxy is used, set this to true. The client IP address will be obtained from the x-forwarded-for field in the request header.
use_reverse_proxy: false

##### uplink section #####
uplink_cache_path: ./uplink      # Cache path. If this parameter is not set, the default value <deploy_root>/uplink is used.
uplink_cache_time: 168           # Cache duration (in hours) for remote package metadata. Default: 168. Value range: (0, 8760].
uplink_ca_files: ''              # Paths to CA certificate files used to verify the validity of server-side certificates for uplink configurations. Multiple paths are supported and shall be separated with commas (,). This parameter defaults to ''.

##### log section #####
logs_path: ./logs                # Log path. If this parameter is not set, the default value <deploy_root>/logs is used.

##### log level section #####
# Log level: The log levels are all, trace, debug, info, warn, error, fatal, mark, and off in ascending order.
# For run, operate, and access log files, if the log level is not configured or is incorrectly configured, the default log level info is used.
loglevel_run: info
loglevel_operate: info
loglevel_access: info

##### auth plugin section #####
# (Optional) Configuration of the custom authentication plugin
#auth_plugin:
#  name: CustomAuth              # Name of the authentication plugin
#  path: plugins/CustomAuth.js   # Absolute path of the plugin or path relative to the ohpm-repo software package. You are advised to place the plugin in the plugins directory of the software package.

##### verify plugin section #####
# (Optional) Configuration of the verification code validation plugin
#verify_plugin:
#  type: onlySend                      # Plugin implementation type, which can be onlySend (the plugin only sends verification codes; code generation and validation are completed automatically by the system) or custom (the plugin handles code generation, sending, and validation)
#  name: CustomVerify                  # Plugin name
#  path: plugins/CustomVerify.js       # Absolute or relative path (relative to the ohpm-repo package directory) to the plugin. You are advised to place the plugin in the plugins directory of the package.
#  length: 6                           # Length of the verification code. The value falls within [4, 12] and defaults to 6. This parameter takes effect only in onlySend mode.
#  liveTime: 300                       # Validity period of the verification code, in seconds. The value falls within [1, 3600] and defaults to 300. This parameter takes effect only in onlySend mode.
#  receiver: email                     # Terminal that receives the verification code, which can be email (email address) or phone (phone number), corresponding to the email address and phone number in user information.

##### fieldCheck plugin section #####
# (Optional) Custom metadata rule check plugin configuration
#field_check_plugin:
#  config_file_path:  plugins/fieldCheckPlugin/CustomExtensionValidationConfig.json  # Absolute path of the field check configuration file or path relative to the ohpm-repo software package. You are advised to save the file to the plugins/fieldCheckPlugin directory of the software package.
#  check_func_dir: plugins/fieldCheckPlugin                                          # Absolute path of the directory where the field check function file is located or path relative to the ohpm-repo software package. You are advised to set the directory to the plugins/fieldCheckPlugin folder.

##### content check plugin #####
# (Optional) Configuration of the package content check plugin
#content_check_plugin:
  # (Required for the check) The environment variables must contain the ark_disasm executable file and tar command line tool.
  # Check scope: bytecode HARs and HSPs to be published
#  name: 'OHMUrlCheck'

##### Log level for checking compatibility fields such as compatibleSdkVersion #####
# The options are close, info, warn (default), and error.
compability_log_level: warn

##### Whether to allow the removal of packages that are depended on by other components #####
# The options are true and false. The default value is false.
allow_remove_depended_packages: false
```

#### Configuration Options

#### listen

The value is in three-segment format, that is, **<proto>://<host>:<port>**, where **<proto>** is optional. The default value of **<proto>** is **http**. Example:

- (By default) Listen to the loopback address of the local host:
  ```
  listen: localhost:8088
  # Or listen: http://localhost:8088
  ```
- (Recommended) Listen to a specific address:
  ```
  listen: https://<IP address of the host where ohpm-repo is deployed>:8088
  ```
- Listen on all addresses. (If you choose to listen on all addresses, **server** in the [store](#en-us_topic_0000001745376470_store) configuration option must be configured.)
  ```
  listen: 0.0.0.0:8088
  # Or listen: http://0.0.0.0:8088
  ```

You are advised to set **listen** to a specific address. **proto** supports HTTP and HTTPS protocols. The default protocol is HTTP. To ensure the security of the ohpm-repo link, you are advised to use HTTPS. If you choose to use HTTPS, you must complete the [https](#en-us_topic_0000001745376470_https) configuration.

#### https

If you configure [listen](#en-us_topic_0000001745376470_listen) to use HTTPS, you must configure **https_key** and **https_cert**.

- https_key: private key file of the SSL certificate
- https_cert: SSL certificate file

Configurations for reference:

```
https_key: ./ssl/server.key
https_cert: ./ssl/server.crt
```

In the production environment, you must use certificates issued by a trusted CA to avoid browser security warnings caused by self-signed certificates.

#### deploy_root

Deployment directory of ohpm-repo, which stores file data generated during running

- If the **<deploy_root>** field is empty, the default path is as follows:
  Windows: **~/AppData/Roaming/Huawei/ohpm-repo**
  Others: **~/ohpm-repo**
- If the **<*deploy_root*>** field is not empty, the path must be an **absolute path** and the folder to which the path points **must exist**.
- The path cannot be set to the root directory where the ohpm-repo installation package is decompressed.

Configurations for reference:

```
deploy_root: ''
```

#### Server

Service-related configurations:

- max_package_size: maximum size of a package to be uploaded, in MB. If this parameter is not set or set to 0, the default value 500 is used. The value range is (0, 500].
- max_extract_size: maximum size of a package after decompression, in MB. If this parameter is not set or set to 0, the default value 800 is used.
- max_extract_file_num: maximum number of files after decompression. If this parameter is not set or set to 0, the default value 30000 is used.
- max_batch_package_num (added since ohpm-repo 6.0.1): maximum number of .har and .tgz packages in the root directory of the ZIP package during batch upload. The value falls within (0, 1000] and defaults to 200. If this parameter is not set or set to 0, the default value is used.
- user_rate_limit: maximum user access frequency, in times/s. If this parameter is not set or set to 0, the default value 100 is used. The value range is (0, 10000].
- fetch_timeout: request/response timeout interval, in seconds, for requesting uplink data when uplink is used. If this parameter is not set or set to 0, the default value 60 is used. The value range is (0, 3600].
- keep_alive_timeout: timeout interval for maintaining a TCP connection, in seconds. If this parameter is not set or set to 0, the default value 60 is used. The value range is (0, 3600].
- api_timeout: API request/response timeout interval, in seconds. If this parameter is not set or set to 0, the default value 60 is used. The value range is (0, 3600].
- upload_api_timeout: request/response timeout interval for the third-party package upload API, in seconds. If this parameter is not set or set to 0, the default value 300 is used. The value range is (0, 3600].
- upload_lock_hour: lock-out period (in hours) during which third-party packages of the same name are prohibited from being uploaded after all versions of a third-party package are removed. If this parameter is not set or set to 0, the default value 24 is used. The value range is (0, 168].
- upload_max_times: maximum upload times of a single user within 24 hours. If this parameter is not set or set to 0, the default value 100 is used. The value range is (0, 100000].
- operation_log_retention: retention period (in days) of operation logs in the database. If this parameter is not set or set to 0, the default value 100 is used.

Configurations for reference:

```
max_package_size: 500
max_extract_size: 800
max_extract_file_num: 30000
max_batch_package_num: 200
user_rate_limit: 100
fetch_timeout: 60
keep_alive_timeout: 60
api_timeout: 60
upload_api_timeout: 300
upload_lock_hour: 24
upload_max_times: 100
operation_log_retention: 100
```

**db** is the configuration option of metadata storage, and **store** is the configuration option of file storage. **db** supports FileDB local storage and MySQL database storage. **store** supports file storage, SFTP storage, and custom storage. **db** and **store** cannot be used together randomly and must comply with the mapping in Table 1.

| db: Metadata Storage | **Corresponding store Type: Third-Party File Storage** |
| --- | --- |
| FileDB | File storage |
| MySQL (supported since ohpm-repo 1.1.0) | File storage, SFTP storage (supported since ohpm-repo 1.1.0), custom storage (supported since ohpm-repo 2.2.0) |

#### db

Stores data such as user information and running status generated during the running of ohpm-repo. FileDB local disk storage and MySQL database storage are supported.

**Local disk storage**

By default, local disks are used for storage. The configuration is as follows:

- type: storage plugin name, which is filedb.
- config: plugin configuration. The options are as follows:
  - path: address for storing database files. The default value is ./db. Both relative and absolute paths are supported. If a relative path is configured, it is resolved with deploy_root as the root directory.

If you want to change the storage path of database files and retain the old data, migrate the data files from the old path to the new path.

Configurations for reference:

```
db:                
  type: filedb     
  config:
    path: ./db
```

**MySQL storage**

- type: plugin name. Set this parameter to mysql.
- config: plugin configuration. The options are as follows:
  - host: address of the database host
  - port: database port
  - username: database username
  - password: database user password (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
  - database: database name

Configurations for reference:

```
db:                         
  type: mysql
  config:
    host: "localhost"
    port: 3306
    username: "tctAdmin"
    password: "password"
    database: "repo"
```

To prevent potential security risks, you are advised to use a database account with non-highest permissions for connection.

#### store

Stores resource files such as third-party libraries and metadata. Local disk storage, SFTP storage, and custom plugin storage are supported.

**Local disk storage**

By default, local disks are used to store files. The configuration is as follows:

- type: plugin name, which is fs.
- config: plugin configuration. The options are as follows:
  - path: storage root directory. The default value is ./storage. Both relative and absolute paths are supported. If a relative path is configured, it is resolved with deploy_root as the root directory.
  - server: address for downloading the repository content. If host in [listen](#en-us_topic_0000001745376470_listen) is 0.0.0.0 and the local host has multiple network interfaces, this option is mandatory.
    - The format of server is as follows: <**proto** in [listen](#en-us_topic_0000001745376470_listen)>://<host>:<**port** in [listen](#en-us_topic_0000001745376470_listen)>.
    - If the value of host in [listen](#en-us_topic_0000001745376470_listen) is not 0.0.0.0, server uses the full value of listen by default. For example, if the value of listen is 127.0.0.1:8088, the default value of server is http://127.0.0.1:8088.
    - If host in [listen](#en-us_topic_0000001745376470_listen) is set to 0.0.0.0, the default value of host in server is determined as follows: If the local host has only one network interface, the default value is the IPv4 address of the network interface. If the local host has multiple network interfaces, the default value is the IPv4 address of the first detected network interface. In this case, you are advised to manually change the value of host to the correct local IP address or domain name. For example, if listen is 0.0.0.0:8088, set server to http://<*local IP address*/*domain name*>:8088.
    - If the ohpm-repo service needs to be accessed through the reverse proxy, this field must be set to the domain name of the reverse proxy server, and [use_reverse_proxy](#section1074004784011) must be set to true.

If you want to change the storage path after uploading resources, you need to migrate the data in the old path to the new path.

Configurations for reference:

```
store:
  type: fs
  config:
    path: ./storage
    #server: http://localhost:8088
```

**SFTP storage**

SFTP can be used to store files only when MySQL is used to store data. The specific configuration is as follows:

- type: plugin name, which is sftp.
- config: plugin configuration.
  - location: A maximum of three SFTP services can be configured. The value must be a YAML array. The detailed configuration is as follows:
    - name: SFTP service name, which must be unique.
    - host: address of the SFTP service host.
    - port: SFTP service port.
    - read_username: name of the user with read permission.
    - read_password: password of the user with read permission. (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
    - write_username: name of the user with write permission.
    - write_password: password of the user with write permission. (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
    - path: file path relative to the SFTP root directory. The path must start with a slash (/) and the folder to which the path points must exist.
  - server: address for downloading the repository content. If host in [listen](#en-us_topic_0000001745376470_listen) is 0.0.0.0 and the local host has multiple network interfaces, this option is mandatory.
    - The format of server is as follows: <**proto** in [listen](#en-us_topic_0000001745376470_listen)>://<host>:<**port** in [listen](#en-us_topic_0000001745376470_listen)>.
    - If the value of host in [listen](#en-us_topic_0000001745376470_listen) is not 0.0.0.0, server uses the full value of listen by default. For example, if the value of listen is 127.0.0.1:8088, the default value of server is http://127.0.0.1:8088.
    - If host in [listen](#en-us_topic_0000001745376470_listen) is set to 0.0.0.0, the default value of host in server is determined as follows: If the local host has only one network interface, the default value is the IPv4 address of the network interface. If the local host has multiple network interfaces, the default value is the IPv4 address of the first detected network interface. In this case, you are advised to manually change the value of host to the correct local IP address or domain name. For example, if listen is 0.0.0.0:8088, set server to http://<*local IP address*/*domain name*>:8088.
    - If the ohpm-repo service needs to be accessed through the reverse proxy, this field must be set to the domain name of the reverse proxy server, and [use_reverse_proxy](#section1074004784011) must be set to true.

Configurations for reference:

```
store:                               
  type: sftp                         
  config:
    location:
      - 
        name: test_one_sftp          
        host: "localhost"           
        port: 22                     
        read_username: "read"   
        read_password: "password" 
        write_username: "write"   
        write_password: "password" 
        path: /source22
      -
        name: test_two_sftp
        host: "localhost"
        port: 24
        read_username: "read"
        read_password: "password"
        write_username: "write"
        write_password: "password"
        path: /source24
    #server: http://localhost:8088
```

**Custom storage**

Custom plugins are used for storage. The specific configuration is as follows:

- type: plugin name, which is custom. custom is a custom storage plugin type. For details about the custom storage plugin development process, see Storage Plugin Customization.
- config: plugin configuration. The options are as follows:
  - export_name: class name of the export plugin to be written.
  - plugin_path: an absolute path of the plugin or a path relative to the ohpm-repo software package. You are advised to place the plugin in the plugins directory of the software package.
  - custom_field: user-defined field. You can obtain the value of the user-defined field by using the getStorageConfigInfo method of libs/common/getStorageConfigInfo.js in the decompressed package of ohpm-repo.
  - server: address for downloading packages from the local repository.
    - If the value of host in [listen](#en-us_topic_0000001745376470_listen) is not 0.0.0.0, server uses the full value of listen by default. For example, if the value of listen is 127.0.0.1:8088, the default value of server is http://127.0.0.1:8088.
    - If host in listen is set to 0.0.0.0, the default value of host in server is localhost, for example, http://localhost:8088. You are advised to manually change the value of host to the IP address/domain name of the local host. For example, if the value of listen is 0.0.0.0:8088, set server to http://<*Local IP address/domain name*>:8088.
    - If the ohpm-repo service needs to be accessed through the reverse proxy, this field must be set to the domain name of the reverse proxy server. When ohpm-repo is deployed in multi-instance mode, a reverse proxy server must be configured, and use_reverse_proxy must be set to true.

Configurations for reference:

```
store:
  type: custom                                            
  config:
    export_name: "MyStorage"                              
    plugin_path: "plugins/storagePlugin/MyStorage.js"        
    custom_field: "test"                                  
    #server: http://localhost:8088
```

#### use_reverse_proxy

- use_reverse_proxy: whether to use the reverse proxy. The options are true and false. The default value is false. If a reverse proxy is used, use_reverse_proxy must be set to true, and the client IP address will be obtained from the x-forwarded-for field in the request header.

```
use_reverse_proxy: false
```

When **use_reverse_proxy** is set to **true**, be sure to update the **x-forwarded-for** value in your reverse proxy configuration. This update is only necessary at the outermost proxy if there is a chain of proxies involved. Skipping the update could incur the risk of **x-forwarded-for** data manipulation. Here's how you can update **x-forwarded-for** in your reverse proxy configuration:

```
proxy_set_header x-forwarded-for $remote_addr
```

#### uplink

- uplink_cache_path: path for caching remote packages. The default path is ./uplink. Both relative and absolute paths are supported. If a relative path is configured, it is resolved with deploy_root as the base directory.
- uplink_cache_time: time for caching remote package metadata, in hours. The default value is 168. The value range is (0, 8760].
- uplink_ca_files: paths to CA certificate files used to verify the validity of server-side certificates for uplink configurations. Multiple paths are supported and shall be separated with commas (,). This parameter defaults to ''.

Configurations for reference:

```
uplink_cache_path: ./uplink
uplink_cache_time: 168
uplink_ca_files: ''
```

#### logs

- logs_path: log storage path. The default path is ./logs. Both relative and absolute paths are supported. If a relative path is configured, it is resolved with deploy_root as the base directory.

Configurations for reference:

```
logs_path: ./logs
```

#### loglevel

Custom log level. The configuration is as follows:

- loglevel_run: storage level of run log files. The default level is info. Only logs whose levels are higher than the specified level are stored in run log files.
- loglevel_operate: storage level of operate log files. The default level is info. Only logs whose levels are higher than the specified level are stored in operate log files.
- loglevel_access: storage level of access log files. The default level is info. Only logs whose levels are higher than the specified level are stored in access log files.

- The log levels are all, trace, debug, info, warn, error, fatal, mark, and off in ascending order.
- For run, operate, and access log files, if the log level is not configured or is incorrectly configured, the default log level info is used.

Configurations for reference:

```
loglevel_run: info
loglevel_operate: info
loglevel_access: info
```

#### auth_plugin

ohpm-repo 2.3.0 and later versions support custom authentication plugins (the ohpm CLI 1.8.0 or later is required), allowing you to develop custom authentication plugins to connect to your own user information system. For details about the process of developing a custom authentication plugin, see the [instructions for developing a custom authentication plugin](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-custom-auth-plugin).

Parameter description:

- name: plugin name, which is the implementation class name defined in the CustomAuth.js plugin file. If the implementation class is CustomAuth, set this parameter to CustomAuth.
- path: storage path of the compiled CustomAuth.js plugin file. The value can be an absolute path or a relative path. The base of the relative path is the root directory where the ohpm-repo tool package is decompressed.

Example configuration (disabled by default):

```
#auth_plugin:
#  name: CustomAuth              
#  path: plugins/CustomAuth.js
```

#### verify_plugin

Since ohpm-repo 6.0.1, custom login verification plugins are supported, allowing you to implement the verification code function for login. Verification codes can be sent to users via email addresses or phone numbers. For details about how to develop a custom login verification plugin, see [Custom Login Authentication Plugin](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-custom-sign-plugin).

Parameter description:

- type: plugin implementation type, which can be onlySend or custom. For onlySend, the system automatically generates and validates verification codes, and the plugin is only responsible for sending them. For custom, the plugin takes charge of generating, sending, and validating verification codes.
- name: name of the implementation class defined in the custom plugin file CustomVerify.js. If the implementation class is CustomVerify, the value of name is also CustomVerify.
- path: path to the compiled plugin file CustomVerify.js. The value can be an absolute path or a relative path (relative to the root directory of the decompressed ohpm-repo package).
- length: length of the verification code. The value falls within [4, 12] and defaults to 6. This parameter takes effect only when type is set to onlySend.
- liveTime: validity period of the verification code, in seconds. The value falls within [1, 3600] and defaults to 300. This parameter takes effect only when type is set to onlySend.
- receiver: Terminal that receives the verification code, which can be email (email address) or phone (phone number), corresponding to the email address and phone number in user information.

Example configuration (disabled by default):

```
#verify_plugin:
#  type: onlySend                      # Plugin implementation type
#  name: CustomVerify                  # Name of the verification code validation plugin.
#  path: plugins/CustomVerify.js       # Absolute or relative path (relative to the ohpm-repo package directory) to the plugin. You are advised to place the plugin in the plugins directory of the package.
#  length: 6                           # Length of the verification code.
#  liveTime: 300                       # Validity period of the verification code.
#  receiver: email                     # Terminal that receives the verification code, which can be email (email address) or phone (phone number), corresponding to the email address and phone number in user information.
```

#### field_check_plugin

Since version 5.1.3, ohpm-repo supports custom metadata validation rules, allowing you to create customized validation rules for specific fields in **oh-package.json5**. For details about how to develop the custom metadata rule check plugin, see [Custom Metadata Rule Check Plugin Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-custom-metadata-rule-validation-config).

Parameter description:

- config_file_path: path of the field check configuration file. The value can be an absolute path or a relative path. The baseline of the relative path is the root directory where ohpm-repo is decompressed. You are advised to save the file to the plugins/fieldCheckPlugin directory of the software package. The default value is plugins/fieldCheckPlugin/CustomExtensionValidationConfig.json.
- check_func_dir: directory where the field validation function file is stored. The value can be an absolute path or a relative path. The base path of the relative path is the root directory where ohpm-repo is decompressed. You are advised to set the directory to the plugins/fieldCheckPlugin folder. The default value is plugins/fieldCheckPlugin.

Example configuration (disabled by default):

```
#field_check_plugin:
#  config_file_path:  plugins/fieldCheckPlugin/CustomExtensionValidationConfig.json   
#  check_func_dir: plugins/fieldCheckPlugin
```

#### content_check_plugin

Since version 5.2.0, ohpm-repo supports consistency checks for the OHMUrl version in third-party library bytecode files. This feature verifies that the OHMUrl version number in the **module.abc** file within the bytecode HAR package matches the actual version number in the HAR package's metadata. It will block the upload of packages with inconsistent versions to prevent potential runtime crashes.

The consistency check relies on the ark_disasm tool and the system's built-in tar extraction utility. The ark_disasm tool, which is used to disassemble the **module.abc** file, is included in the command-line tools package. Please download the [command-line tools](https://developer.huawei.com/consumer/en/download/command-line-tools-for-hmos) and add the path to the ark_disasm tool (default path: **command-line-tools/sdk/default/openharmony/toolchains**) as well as the path to the tar utility to your system environment variables. (For Linux and macOS, ensure the path to the bsdtar utility is added to your system environment variables.) If you encounter any errors related to ark_disasm during the third-party library upload process, please contact the administrator to ensure your DevEco Studio version is compatible with the ark_disasm tool.

Parameter description:

- name: fixed to OHMUrlCheck.

Example configuration (disabled by default):

```
#content_check_plugin:
#  name: 'OHMUrlCheck'
```

#### compability_log_level

- compability_log_level: level of check logs for compatibility fields such as compatibleSdkVersion. The options are close, info, warn, and error. The default value is warn. The reference configuration is as follows:

```
compability_log_level: warn
```

#### allow_remove_depended_packages

- allow_remove_depended_packages: indicates whether to allow removal of packages dependent by other components. The options are true and false. The default value is false. The reference configuration is as follows:

```
allow_remove_depended_packages: false
```

#### About deploy_root

**deploy_root** indicates the deployment directory of ohpm-repo, which can be configured through the **<[deploy_root](#en-us_topic_0000001745376470_deploy_root)>** field in the configuration file.
