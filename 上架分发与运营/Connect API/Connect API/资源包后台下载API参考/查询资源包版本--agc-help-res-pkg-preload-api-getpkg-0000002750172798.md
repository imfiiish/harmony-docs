---
title: "查询资源包版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-getpkg-0000002750172798
fileName: agc-help-res-pkg-preload-api-getpkg-0000002750172798
lang: cn
section: "上架分发与运营 > Connect API > Connect API > 资源包后台下载API参考"
updated: "2026-10-28 09:18:28"
---
# 查询资源包版本

#### 功能介绍

查询指定游戏下所有资源包版本的详细信息。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS GET |
| 接口方向 | 开发者服务器 ->华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/games-background-assets-service/v1/open-gw/dev/{devId}/package-versions |
| 数据格式 | 请求消息：Content-Type: application/json 响应消息：Content-Type: application/json |

#### 请求参数

#### Header

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| client_id | M | String | 客户端ID，获取方法参考[API客户端方式](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section1679462873111)，其中“角色”支持勾选“APP管理员”、“管理员”、“运营”。 |
| Authorization | M | String | 认证信息，格式为“Authorization: Bearer ${access_token}”。access_token为[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712)中获取的access_token。 |

#### Path

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| devId | M | Long | 开发者ID。 |

#### Query

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| appId | M | String | 游戏APP ID，获取方法参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 |
| page | O | Int | 请求页码，默认值：1。 |
| limit | O | Int | 列表查询单页数量。取值范围[1,100]。 默认值：20。 |

#### 请求示例

```
GET games-background-assets-service/v1/open/dev/1******7/package-versions?appId=6******67&page=1&limit=10 HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| ret | M | [GbasRet](#ZH-CN_TOPIC_0000002793373725__zh-cn_topic_0000002362274745_li1750915382310) | 包含返回码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}，retcode为返回码，description为返回码描述信息。 |
| data | M | [GWOpGetPackageVersionsRspData](#ZH-CN_TOPIC_0000002793373725__zh-cn_topic_0000002362274745_li44142206420) | 资源包版本数据。 |

- GbasRet
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | code | O | Int | 返回码，请参见[错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-res-pkg-preload-api-errorcode-0000002779731973)。 |
  | msg | O | String | 返回码描述信息。 |
- GWOpGetPackageVersionsRspData
  | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
  | --- | --- | --- | --- |
  | appId | O | String | 游戏APP ID。 |
  | maxVersion | O | Int | 当前已经存在的最大版本号。 |
  | latestVersion | O | Int | 最新已发布的资源包版本号。 |
  | latestBetaVersion | O | Int | 预上线（灰度测试）的资源包版本号。 |
  | latestManifestFileDownLoadUrl | O | String | manifest文件的下载链接。 该manifest文件包含资源文件下载列表，且符合如下条件： 资源包下载任务的创建方式：API接口创建、HarmonyOS开发者中心页面创建。下载类型：extension系统托管下载、extension协同下载。CDN：使用华为CDN。资源包下载任务状态：已发布。 |
  | latestBetaManifestFileDownLoadUrl | O | String | manifest文件的下载链接。 该manifest文件包含资源文件下载列表，且符合如下条件： 资源包下载任务的创建方式：API接口创建、HarmonyOS开发者中心创建。下载类型：extension系统托管下载、extension协同下载。CDN：使用华为CDN。资源包下载任务状态：预上线（灰度测试）。 |
  | resourceVersions | O | List<[GWOpPackageVersionBrief](#ZH-CN_TOPIC_0000002793373725__zh-cn_topic_0000002362274745_li8861101113818)> | 资源包版本信息。 |
  | totalCount | O | Int | 总数。 |
  - GWOpPackageVersionBrief
    | 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
    | --- | --- | --- | --- |
    | versionId | O | String | 资源包版本ID。 |
    | packageName | O | String | 资源包文件包名。 |
    | appId | O | String | 游戏APP ID。 |
    | appName | O | String | 游戏名称。 |
    | devId | O | String | 开发者ID。 |
    | version | O | Int | 版本号。 |
    | vStatus | O | Int | 版本状态: 0：未上线1：预上线（灰度测试） 2：已发布3：已暂停 4：已终止 |
    | fStatus | O | Int | 流程状态： 0：草稿1：审核中 2：审核通过3：审核驳回 4：已撤销 |
    | fileTotalCount | O | Int | 文件总数量。 |
    | fileTotalSize | O | Int | 文件总大小（MB)。 |
    | downloadType | O | Int | 下载类型： 1：system2：extension系统托管下载 3：extension协同下载 |
    | startTime | O | Long | 开始下载时间。 |
    | endTime | O | Long | 结束下载时间。 |
    | createTime | O | Long | 创建时间。 |
    | updateTime | O | Long | 修改时间。 |
    | source | O | String | 创建来源： 1：在HarmonyOS开发者中心创建。2：使用接口方式创建。 |

#### 响应示例

```
{
    "ret": {
      "code": 0,
      "msg": "string"
    },
    "data": {
      "appId": "12345678",
      "maxVersion": 4,
      "latestVersion": 2,
      "latestBetaVersion": 0,
      "latestManifestFileDownLoadUrl": "https://jospkg-drcn.dbankcdn.cn/pub_1/GameCenter_resourcePackage_900_9/ba/v3/fLhoDjbqhnmoA2HWCvmJcw/41995a97d25b412346a55af5f4eb784b.xml#signature=01d0efcff921234f18567134ecc9d0796b4ad698be1234a0e88d05e19133b383",
      "latestBetaManifestFileDownLoadUrl": "https://jospkg-drcn.dbankcdn.cn/pub_1/GameCenter_resourcePackage_900_9/ba/v3/fLhoDjbqhnmoA2HWCvmJcw/41995a97d25b412346a55af5f4eb784b.xml#signature=01d0efcff921234f18567134ecc9d0796b4ad698be1234a0e88d05e19133b383",
      "resourceVersions": [
        {
          "versionId": "122",
          "packageName": "com.abc.test",
          "appId": "12345678",
          "appName": "资源包",
          "devId": "10086000036108307",
          "version": 1,
          "vStatus": 0,
          "fStatus": 3,
          "fileTotalCount": 1,
          "fileTotalSize": 300,
          "downloadType": 2,
          "startTime": 1752595200000,
          "endTime": 1752699999999,
          "createTime": 1748239592000,
          "updateTime": 1748243842000,
          "source": 2 
        }
      ],
      "totalCount": 0
    }
  }
```

#### 调用示例

```
public static JSONObject queryPkgVersions(String domain, String clientId, String token, String appId,
    Integer page, Integer pageSize) {
    HttpGet put = new HttpGet(domain + "/api/games-background-assets-service/v1/open-gw/dev/11/package-versions/?appId=" + appId + "&page=" + page + "&limit=" + pageSize);
    put.setHeader("Authorization", "Bearer " + token);
    put.setHeader("client_id", clientId);
    try {
        CloseableHttpClient httpClient = HttpClients.createDefault();
        CloseableHttpResponse httpResponse = httpClient.execute(put);
        int statusCode = httpResponse.getStatusLine().getStatusCode();
        if (statusCode == HttpStatus.SC_OK) {
            BufferedReader br = new BufferedReader(new InputStreamReader(httpResponse.getEntity().getContent(), Consts.UTF_8));
            String result = br.readLine();
            JSONObject object = JSON.parseObject(result);
            return object;
        }
    } catch (Exception e) {
        System.out.println(e);
    } finally {
        put.releaseConnection();
    }
    return null;
}
```
