---
title: "param"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/param-tool
fileName: param-tool
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Debugging Commands"
updated: "2026-12-02 11:52:51"
---
# param

The param tool enables you to operate system parameters. It is valid only for standard-system devices.

#### Environment Setup

- You have obtained the hdc tool to run hdc shell commands.
- The device is properly connected.

#### Commands

| Command | Description |
| --- | --- |
| -h | Obtains the commands supported by param. |
| ls [-r] [name] | Displays the information about the system parameter that matches the given name. If **-r** is specified, the information is obtained based on the parameter permission; otherwise, the parameter information is directly obtained. |
| get [name] | Obtains the value of the system parameter with the given name. If no name is specified, the values of all system parameters are returned. |
| set name value | Sets the value for the system parameter with the given name. |
| wait name [value] [timeout] | Waits for the system parameter with the given name to match the specified value. Fuzzy match is supported. For example, **"*"** indicates any value, and **"val*"** indicates matching of only the first three val characters. **timeout** indicates the waiting time, in seconds. If it is not set, the default value 30s is used. |
| save | Persistently saves the parameters to the workspace. |

#### -h

- Obtains the commands supported by the param tool.
  ```
  param -h
  ```

#### ls

- Displays the information about the system parameter that matches the given name.
  ```
  param ls [-r] [name]
  ```
  **Example**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/EGU5rRmeQMuCYQNh-i7MTQ/en-us_image_0000002800269906.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA7BC0C90A0C870C1B75A5808D29759CCBF55EC65229BD4162068F1C66B8F163)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/3oTr8HAmR96O2hVl0D9Yqw/en-us_image_0000002800109970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CFFD941E66851219FAD8744487EF1BDD2555B08D8141F4C1858C220F5778F28)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/y8PzL3NVSCSPTVHn0i70ow/en-us_image_0000002828549865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=255D3C3FBC09FE35AFADD11B0C8D8B6BF0A6CB355B8B3E38150532AC87EF22E2)

#### get

- Obtains the value of the system parameter with the given name.
  ```
  param get [name]
  ```
  **Example**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/-54SAFfpT-KgIMUq--MdIg/en-us_image_0000002828669793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=00C84F0AC1D9B80FF8DDAA29B5DA831D7457BDD0A195179BAEF0BE27775920DD)

#### set name value

- Sets the value for the system parameter with the given name.
  ```
  param set name value
  ```
  **Example**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/9o6RFU24QeiDQQl_GuzaxA/en-us_image_0000002800269908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=E03981E24709D831762500722A28F098D7C4D07663F6436900DA081897B50E98)

#### wait name

- Waits for the system parameter with the given name to match the specified value.
  ```
  param wait name [value] [timeout]
  ```
  **Example**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Mg7DzVXGRy-BNY8NGAl8fQ/en-us_image_0000002800109972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=736C31122EA850DCB5E7CA22302A092F26DB1FA36E84C756ACEC574B77E82ADC)

#### save

- Persistently saves the parameters to the workspace.
  ```
  param save
  ```
  **Example**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/htCh_UTaTr-qaJYPjMCVUA/en-us_image_0000002828549867.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=76CCCFC0FCD15216933BAA15DAF08C2F180922D2CB8B11808F4720EA20239C1A)

#### System Parameter Error Codes

**Error code description**

For details about the error codes, see [system parameter](https://gitcode.com/openharmony/docs/blob/master/en/device-dev/subsystems/subsys-boot-init-sysparam.md#system-parameter-error-codes).
