---
title: "设置应用内默认值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-setvalue-0000002694923357
fileName: remoteconfig-hos-arkts12-setvalue-0000002694923357
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 远程配置"
updated: "2026-10-09 13:46:04"
---
# 设置应用内默认值

您可以在远程配置对象中设置应用程序内的默认值，以便您的应用程序在连接到远程配置服务之前按照预期运行。如果云端未设置参数值，则可以使用本地默认值。

当前支持两种类型的默认值：

- XML资源文件类型的默认值
  在工程的resources/profile中增加一个远程配置默认值的xml文件，其中键值对为<value key="testkey">testvalue</value>，例如文件configdefault.xml。
  ```
  <remoteconfig>
       <value key="test1">test1</value>
       <value key="test2">true</value>
       <value key="test3">123</value>
       <value key="test4">123.456</value>
       <value key="test5">test-test</value>
  </remoteconfig>
  ```
  调用
  RemoteConfig.applyDefault
  传入默认值，传入后立即生效。
  ```
  RemoteConfig.applyDefault(ResourceTable.Profile_configdefault);
  ```
- Record<string, object>：键值对对象，以Map形式传入默认参数。
  调用
  RemoteConfig.applyDefault
  传入默认值，传入后立即生效。
  ```
  let map:Record<string,Object> = {};
  map["a"] = 1;
  map["b"] = "str";
  RemoteConfig.applyDefault(map);
  ```

#### 更多信息

您可以在HarmonyOS 开发者中心[设置新的云端配置项](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-setcloudconfig-0000002694843251)，并根据业务逻辑配置不同的值，然后在应用中所需位置[获取云端配置项](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-obtainconfig-0000002664883510)，从而灵活更新应用中的信息。
