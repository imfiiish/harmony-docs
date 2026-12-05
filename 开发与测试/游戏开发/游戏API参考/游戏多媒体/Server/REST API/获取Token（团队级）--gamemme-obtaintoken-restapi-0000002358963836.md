---
title: "获取Token（团队级）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-obtaintoken-restapi-0000002358963836
fileName: gamemme-obtaintoken-restapi-0000002358963836
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > Server > REST API"
updated: "2026-10-26 08:59:37"
---
# 获取Token（团队级）

#### 功能介绍

创建完API客户端后，您需要在您的服务器中编写一段调用此接口的代码来获取Access Token，然后在调用服务端相关API时可携带该Access Token进行身份验证。

#### 使用约束

请参见[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552)提前获取用于生成Token的客户端ID和密钥。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为服务器 |
| 接口URL | https://connect-api.cloud.huawei.com/api/oauth2/v1/token |
| 数据格式 | 请求：Content-Type: application/json 响应：Content-Type: application/json |

#### 请求参数

#### Request Header

| 参数名称 | 必选（M）/可选（O） | 类型 | 参数说明 |
| --- | --- | --- | --- |
| Content-Type | M | String | 取值为：application/json。 |

#### Request Body

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| grant_type | M | String(256) | 固定传入“client_credentials”。 |
| client_id | M | String(256) | 客户端ID，即[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552)中生成的“客户端ID”。 |
| client_secret | M | String(2048) | 客户端密钥，即[创建API客户端](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552)中生成的“密钥”。 |

#### 请求示例

```
POST https://connect-api.cloud.huawei.com/api/oauth2/v1/token
Content-Type: application/json

{
   "grant_type":"client_credentials",
   "client_id":"26********20",
   "client_secret":"************************"
}
```

#### 响应参数

返回值为JSON格式的字符串，包含参数如下。

| 参数名称 | 必选(M)/可选(O) | 数据类型 | 参数说明 |
| --- | --- | --- | --- |
| access_token | O | String | 认证Token，用于AppGallery Connect API接口调用。此参数只在获取成功时返回。 |
| expires_in | O | Long | access_token的有效期，单位：秒。此参数只在获取成功时返回。 说明： 有效期最长为48小时，如果在有效期内再次调用接口获取access_token时，新老access_token都是有效的。过期后需重新调用本接口获取新的access_token。 |
| [ret](#ZH-CN_TOPIC_0000002358963836__p1170913233715) | O | String(100) | 包含错误码及描述信息的JSON字符串，格式为{"code":*retcode*, "msg": "*description*"}。 |

**ret参数说明**

| 参数名称 | 必选（M）/可选（O） | 类型 | 参数说明 |
| --- | --- | --- | --- |
| code | M | Integer | 错误码。 203886599：客户端ID的类型不匹配。 203890688：客户端ID或密钥错误。 203890729：非法服务代码。 203890736：服务已过期。 203890740：未知错误。 |
| msg | O | String | 描述信息。 |

#### 响应示例

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
{
    "access_token": "eyJhbGciOiJIUzU****************",    
    "expires_in": 172800
}
```

#### 调用示例

```
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.Charset;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONObject;
import org.apache.http.Consts;
import org.apache.http.HttpResponse;
import org.apache.http.HttpStatus;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.entity.StringEntity;
import org.apache.http.impl.client.CloseableHttpClient;
import org.apache.http.impl.client.HttpClients;

public class GetToken {
    private static final String DOMAIN = "https://connect-api.cloud.huawei.com";

    public static String getToken() {
        String token = null;
        try {
            HttpPost post = new HttpPost(DOMAIN + "/api/oauth2/v1/token");

            JSONObject keyString = new JSONObject();
            keyString.put("client_id", "4033*****056");
            keyString.put("client_secret", "0B5FF4AC919*****6551C26E08C5B07D0FD9");
            keyString.put("grant_type", "client_credentials");

            StringEntity entity = new StringEntity(keyString.toString(), Charset.forName("UTF-8"));
            entity.setContentEncoding("UTF-8");
            entity.setContentType("application/json");
            post.setEntity(entity);

            CloseableHttpClient httpClient = HttpClients.createDefault();
            HttpResponse response = httpClient.execute(post);
            int statusCode = response.getStatusLine().getStatusCode();
            if (statusCode == HttpStatus.SC_OK) {

                BufferedReader br =
                    new BufferedReader(new InputStreamReader(response.getEntity().getContent(), Consts.UTF_8));
                String result = br.readLine();
                JSONObject object = JSON.parseObject(result);
                token = object.getString("access_token");
            }

            post.releaseConnection();
            httpClient.close();
        } catch (Exception e) {

        }
        return token;
    }
}
```
