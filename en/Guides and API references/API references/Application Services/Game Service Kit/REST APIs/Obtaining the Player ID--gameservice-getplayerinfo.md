---
title: "Obtaining the Player ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-getplayerinfo
fileName: gameservice-getplayerinfo
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > REST APIs"
updated: "2026-12-02 11:54:52"
---
# Obtaining the Player ID

#### Function

- Authenticates an access token.
- Passes an access token to the Huawei server to obtain the player information such as **gamePlayerId** and **teamPlayerId**.

#### Scenario

The game has obtained the access token and needs to parse and authenticate it. Then the game uses the access token to obtain information such as **gamePlayerId** and **teamPlayerId** of the player from the Huawei server.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server->Huawei game server
- **API URL**: https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi
  Please use TLS 1.2 or a later version.
- **Data format**:
  - Request: Content-Type: application/x-www-form-urlencoded (form mode)
  - Response: Content-Type: application/json

#### Request Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| method | Yes | String | This parameter must be set to **external.hms.gs.getPlayerInfo**. |
| accessToken | Yes | String | Access token obtained by calling the Account Kit API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token). |

#### Request Example

```
POST /gameservice/api/gbClientApi HTTP/1.1
Content-Type: application/x-www-form-urlencoded
User-Agent: PostmanRuntime/7.24.0
Host: jos-open-api.cloud.huawei.com
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 717
// The values of all request parameters must be URL-encoded before being concatenated.
method=external.hms.gs.getPlayerInfo&accessToken=******
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| rtnCode | Yes | int | Result from the server. **0**: The information is obtained successfully. **-1**: Failed to obtain the information. **2**: The access token is invalid. **3001**: Invalid parameter. |
| acctInfo | No | LoginAcctInfo | Player ID, which will be returned upon successful retrieval. |
| bindInfo | Yes | BindPlayerInfo | Official game account information associated with **PlayerId**. |
| errMsg | No | String | Error message. |

- LoginAcctInfo
  | Parameter | Mandatory | Type | Description |
  | --- | --- | --- | --- |
  | gamePlayerAcct | No | PlayerAcct | **gamePlayerId** information. In the interconnection scene, **gamePlayerId** is returned by default. |
  | teamPlayerAcct | No | PlayerAcct | **teamPlayerId** information. In the association scene, **teamPlayerId** is returned by default. |
  - PlayerAcct
    | Parameter | Mandatory | Type | Description |
    | --- | --- | --- | --- |
    | id | Yes | String | Player ID. |
    | compatibleType | Yes | int | Compatibility type. **0**: **gamePlayerId** is incompatible with **openId** and **playerId**, or **teamPlayerId** is incompatible with **unionId**. **1**: **gamePlayerId** is compatible with **playerId**. For games running HarmonyOS 4 or earlier, **playerId** is used as the player ID. For games running HarmonyOS 5.0 or later, **playerId** is used as **gamePlayerId**. **2**: **gamePlayerId** is compatible with **openId**. For games running HarmonyOS 4 or earlier, **openId** is used as the player ID. For games running HarmonyOS 5.0 or later, **openId** is used as **gamePlayerId**. **4**: **teamPlayerId** is compatible with **unionId**. For games running HarmonyOS 5.0 or later, **unionId** is used as **teamPlayerId**. |
    | idType | Yes | int | Player ID type. **1**: gamePlayerId **2**: teamPlayerId |
    | bindType | Yes | int | Indicates whether an official game account can be associated. **0**: no **1**: yes |
- BindPlayerInfo
  | Parameter | Mandatory | Type | Description |
  | --- | --- | --- | --- |
  | bindMode | No | int | Association mode. **0**: developer level **1**: game level |
  | thirdOpenId | No | String | Official game account ID. |

#### Response Example

```
HTTP/1.1 200 OK
Date: Tue, 19 May 2023 06:28:02 GMT
Content-Type: application/json; charset=utf-8
Transfer-Encoding: chunked
Connection: keep-alive
Content-Encoding: gzip
Server: elb
{
    "acctInfo": {
        "gamePlayerAcct": {
            "id": "B7******5E",
            "compatibleType": 0,
            "idType": 1,
            "bindType": 0
        }
    },
    "bindInfo": {
        "bindMode": 0,
        "thirdOpenId": "0234***56895"
    },
    "rtnCode": 0
}
```

#### Example

```
Java
package okhttp.com.post;
import com.alibaba.fastjson.JSONObject;
import okhttp3.*;
import java.io.IOException;
public class GetTokenInfoTest {
    private static Integer RETURN_CODE_SUCCEED = 0;
    /**
     * Used for local debugging.
     */
    public static void main(String[] args) {
        String method = "external.hms.gs.getPlayerInfo"; // Fixed value.
        String accessToken= "xxxx"; // Use the access token obtained by the game client.
        getPlayerInfoService(method, accessToken);
    }
    /**
     * Obtain player ID information based on the access token.
     *
     * @param method Pass external.hms.gs.getPlayerInfo.
     * @param accessToken Access token obtained when the game client calls the API of the Account Kit server.
     */
    private static void getPlayerInfoService(String method, String accessToken) {
        OkHttpClient client = new OkHttpClient().newBuilder().build();
        RequestBody mFormBody = new FormBody.Builder().add("method", method)
            .add("accessToken", accessToken)
            .build();
        Request request = new Request.Builder().url("https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi")
            .post(mFormBody)
            .build();
        try {
            Response response = client.newCall(request).execute();
            if (response.isSuccessful()) {
                JSONObject object = JSONObject.parseObject(response.body().string());
                if (RETURN_CODE_SUCCEED.equals(object.get("rtnCode")) && object.get("acctInfo") != null) {
                    JSONObject acctInfo = JSONObject.parseObject(object.get("acctInfo").toString());
                    if (acctInfo != null){
                        if (acctInfo.get("gamePlayerAcct") != null) {
                            JSONObject gamePlayerAcct = JSONObject.parseObject(acctInfo.get("gamePlayerAcct").toString());
                            System.out.println("gamePlayerId: " + gamePlayerAcct.get("id"));
                            System.out.println("gamePlayer compatibleType: " + gamePlayerAcct.get("compatibleType"));
                        }
                        if (acctInfo.get("teamPlayerAcct") != null) {
                            JSONObject teamPlayerAcct = JSONObject.parseObject(acctInfo.get("teamPlayerAcct").toString());
                            System.out.println("teamPlayerId: " + teamPlayerAcct.get("id"));
                            System.out.println("teamPlayer compatibleType: " + teamPlayerAcct.get("compatibleType"));
                        }
                    }
                    JSONObject bindInfo = JSONObject.parseObject(object.get("bindInfo").toString());
                    if (bindInfo != null) {
                        System.out.println("bindMode: " + bindInfo.get("bindMode"));
                        System.out.println("thirdOpenId: " + bindInfo.get("thirdOpenId"));
                    }
                } else {
                    System.out.println("rtnCode: " + object.get("rtnCode"));
                    System.out.println("rtnMsg: " + object.get("errMsg"));
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
```

```
C#
using System;
using System.IO;
using System.Net;
using System.Text;
using System.Web;
namespace cXdemo
{
    class Program
    {
        static void Main(string[] args)
        {
            // This parameter must be set to external.hms.gs.getPlayerInfo.
            string method = "external.hms.gs.getPlayerInfo";
            // The access token obtained from the Player object.
            string accessToken = "xxxxx";
            // Request API.
            requestgameInfo(method, accessToken);
        }
        static void requestgameInfo(string method, string accessToken)
        {
            var requestUrl = "https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi";
            HttpWebRequest request = WebRequest.Create(requestUrl) as HttpWebRequest;
            request.Method = "post";
            request.ContentType = "application/x-www-form-urlencoded";
            StringBuilder data = new StringBuilder();
            data.Append("method=" + HttpUtility.UrlEncode(method));
            data.Append("&accessToken=" + HttpUtility.UrlEncode(accessToken));
            byte[] byteData = Encoding.UTF8.GetBytes(data.ToString());
            request.ContentLength = byteData.Length;
            Stream postStream = request.GetRequestStream();
            postStream.Write(byteData, 0, byteData.Length);
            postStream.Close();
            WebResponse response = request.GetResponse();
            StreamReader reader = new StreamReader(response.GetResponseStream(), Encoding.UTF8);
            string strJson = reader.ReadToEnd();
            Console.WriteLine(strJson);
            reader.Close();
            response.Close();
        }
    }
}
```

```
PHP
class get_token_info
{
    /**
     * Obtain player information based on the access token.
     *
     * @param string $method Pass external.hms.gs.getPlayerInfo.
     * @param string $accessToken Use the access token in the Player object of the client.
     */
    public function call_https(string $method, string $accessToken): void
    {
        $data = array("method" => $method, "accessToken" => $accessToken);
        $curl = curl_init();
        curl_setopt_array($curl, array(
            CURLOPT_URL => 'https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_ENCODING => '',
            CURLOPT_MAXREDIRS => 10,
            CURLOPT_TIMEOUT => 0,
            CURLOPT_FOLLOWLOCATION => true,
            CURLOPT_CUSTOMREQUEST => 'POST',
            CURLOPT_SSL_VERIFYHOST => false,
            CURLOPT_SSL_VERIFYPEER => false,
            CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
            CURLOPT_POSTFIELDS => http_build_query($data),
            CURLOPT_HTTPHEADER => array(
                'Content-Type: application/x-www-form-urlencoded'
            ),
        ));
        $response = curl_exec($curl);
        if (curl_error($curl)) {
            throw new Exception(curl_error($curl));
        }
        curl_close($curl);
        $result = json_decode($response, true);
        var_dump($result);
    }
}
$get_token_info = new get_token_info();
$method = "external.hms.gs.getPlayerInfo"; // Fixed value.
$accessToken = "xxxxx"; // Use the access token in the Player object of the client.
$get_token_info->call_https($method, $accessToken);
```

```
Python
from typing import Any
import requests
import urllib.parse
class GetTokenInfoSolution:
    def get_token_info(self, method, accessToken):
        url = "https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi"
        params: dict[str, Any] = {
            'method': method,
            'accessToken': accessToken
        }
        encodedParams = urllib.parse.urlencode(params)
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        response = requests.post(url, headers=headers, data=encodedParams)
        print(response.text)
if __name__ == "__main__":
    # This parameter must be set to external.hms.gs.getPlayerInfo.
    input_method = 'external.hms.gs.getPlayerInfo'
    # Use the access token in the Player object of the client.
    input_accessToken = 'xxx'
    function = GetTokenInfoSolution()
    function.get_token_info(input_method, input_accessToken)
```
