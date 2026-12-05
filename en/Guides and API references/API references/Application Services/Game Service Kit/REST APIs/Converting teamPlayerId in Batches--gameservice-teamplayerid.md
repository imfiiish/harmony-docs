---
title: "Converting teamPlayerId in Batches"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-teamplayerid
fileName: gameservice-teamplayerid
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > REST APIs"
updated: "2026-12-02 11:54:59"
---
# Converting teamPlayerId in Batches

#### Function

This API is used to transfer a game on HUAWEI Developers from one account to another. The game assets belong to the receiving account.

The transferring account or the receiving account can call this API to submit information like **teamPlayerId** (associated with the game before the transfer) to the Huawei server in batches and obtain the corresponding **teamPlayerId** in batches after the transfer.

#### Constraints

- Before calling this API, ensure that the transferring account or the receiving account has completed [transferring an app](https://developer.huawei.com/consumer/en/doc/app/game-center-transfer-0000002660168715). Otherwise, neither account will have the permission to convert **teamPlayerId**.
- A maximum of 1,000 **teamPlayerId** records can be obtained in a single API call.
- Call this API with an interval longer than 3 seconds.

#### Prototype

- **Protocol**: HTTPS POST
- **Direction**: Your server->Huawei game server
- **API URL**:
  - China site: https://connect-api.cloud.huawei.com/api/jas/open/players/player-accounts/team-player/convert
    The domain name used for calling the API of [obtaining a token](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-obtain_token-0000001158365043) must be the same as that of this API. For example, if this API uses **connect-api.cloud.huawei.com**, the API of [obtaining a token](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-obtain_token-0000001158365043) must use **[https://connect-api.cloud.huawei.com/api/jas/open/players/player-accounts/team-player/convert](https://connect-api.cloud.huawei.com/api/jas/open/players/player-accounts/team-player/convert)**.
- **Data format**:
  - Request: Content-Type: application/json
  - Response: Content-Type: application/json

#### Request Parameters

#### Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| client_id | Yes | String | Client ID used for authentication. For details about how to obtain it, please refer to [Creating an API Client](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-getstarted-0000001111845114#section103mcpsimp). |
| Authorization | Yes | String | Authentication information in **Authorization: Bearer ${**access_token**}** format. Replace **access_token** with that obtained in [Obtaining a Token](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-obtain_token-0000001158365043). |
| appId | Yes | String | App ID of the game. For details about how to obtain it, please refer to [Viewing App Information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-view-app-info-0000002282674569). |

#### Body

The request body carries related information in JSON format. The following table lists the parameters involved.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| srcCpId | Yes | Long | ID of the developer who transfers the game. For details about how to obtain the ID, please refer to [Viewing App Information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-view-app-info-0000002282674569). |
| dstCpId | Yes | Long | ID of the developer who receives the game. For details about how to obtain the ID, please refer to [Viewing App Information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-view-app-info-0000002282674569). |
| teamPlayerIds | Yes | List<String> | List of **teamPlayerId** before the transfer, which can contain 1 to 1,000 IDs. Make sure that these IDs are deduplicated in the list. |

#### Request Example

```
POST /api/jas/open/players/player-accounts/team-player/convert HTTP/1.1
Host: connect-api.cloud.huawei.com
Content-Type: application/json
client_id: 41******7168
appId: "*****"
Authorization: Bearer ******
{
    "srcCpId": 4130****71055,
    "dstCpId": 4008****74585,
    "teamPlayerIds":[
        "**********",
        "**********",
        "**********"
    ]
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | JosRet | JSON character string containing the result code and description in {"code":retcode, "msg": "description"} format, in which retcode indicates the result code and description indicates the result code description. |
| data | Yes | List<ConvertTeamPlayerIdItem> | Query result returned by the API for a single request. |

- JosRet
  | Parameter | Mandatory | Type | Description |
  | --- | --- | --- | --- |
  | code | Yes | int | Result code returned by a single API call. **0**: Request successful. **-1**: Request failed. **3002**: Authentication error. |
  | msg | No | String | Error message. |
- ConvertTeamPlayerIdItem
  | Parameter | Mandatory | Type | Description |
  | --- | --- | --- | --- |
  | srcCpId | Yes | Long | ID of the developer who transfers the game. |
  | srcTeamPlayerId | Yes | String | **teamPlayerId** before the transfer. |
  | dstCpId | Yes | Long | ID of the developer who receives the game. |
  | dstTeamPlayerId | Yes | String | **teamPlayerId** after the transfer. |
  | errCode | Yes | int | Result code returned by a request for querying a single **teamPlayerId**. **0**: Request successful. **-1**: Request failed. |

#### Response Example

```
Content-Type: application/json; charset=utf-8
{
    "ret": {
         "code": 0,
         "msg": "string"
    },
    "data": [
        {
            "srcCpId": 4330****71055,
            "srcTeamPlayerId": "******",
            "dstCpId": 4130****71055,
            "dstTeamPlayerId": "*****",
            "errCode": 0
        }
    ]
}
```

#### Example

```
Java
/**
 * Convert teamPlayerId in batches.
 *
 * @param domain Select the URL of the nearest site based on the server deployment location. The domain name in the URL must be the same as that used for obtaining a token.
 * @param client_id Client ID used for authentication.
 * @param token Token used for a POST authentication request.
 * @param teamPlayerIds teamPlayerId list to be queried.
 * @param appId App ID of the game.
 */
private static void batchGetOpenIds(String domain, String client_id, String token, List<String> teamPlayerIds, String appId) {
        try {
            // API URL. Select the URL of the nearest site based on the server deployment location and ensure that the URL is the same as the domain name used for obtaining the token.
            HttpPost post = new HttpPost(domain + "/api/jas/open/players/player-accounts/team-player/convert");
            // Construct a message header.
            post.setHeader("Authorization", "Bearer " + token);
            post.setHeader("client_id", client_id);
            post.setHeader("appId", appId);
            // Construct a message entity.
            JSONObject keyString = new JSONObject();
            keyString.put("srcCpId", srcCpId);
            keyString.put("dstCpId", dstCpId);
            keyString.put("teamPlayerIds", teamPlayerIds); // teamPlayerId under the original account.
            StringEntity entity = new StringEntity(keyString.toString(), Charset.forName("UTF-8"));
            entity.setContentEncoding("UTF-8");
            // Send a data request in JSON format.
            entity.setContentType("application/json");
            post.setEntity(entity);
            CloseableHttpClient httpClient = HttpClients.createDefault();
            HttpResponse response = httpClient.execute(post);
            int statusCode = response.getStatusLine().getStatusCode();
            if (statusCode == HttpStatus.SC_OK) {
                BufferedReader br =
                    new BufferedReader(new InputStreamReader(response.getEntity().getContent(), Consts.UTF_8));
                String result = br.readLine();
                System.out.println(result);
                JSONObject object = JSON.parseObject(result);
            }
            post.releaseConnection();
            httpClient.close();
        } catch (Exception e) {
            System.out.println(e.getMessage());
        }
}
```

```
C#
/**
 * Convert teamPlayerId in batches.
 *
 * @param domain Select the URL of the nearest site based on the server deployment location. The domain name in the URL must be the same as that used for obtaining a token.
 * @param clientId Client ID used for authentication.
 * @param token Token used for a POST authentication request.
 * @param teamPlayerIds List of teamPlayerId before the transfer.
 * @param appId App ID of the game.
 * @Param srcCpId ID of the developer who transfers the game.
 * @Param dstCpId ID of the developer who receives the game.
 */
static void convertTeamPlayerId(string domain, string clientId, string token, List<string> teamPlayerIds, string appId, long srcCpId, long dstCpId)
{
    try
    {
        // API URL. Select the URL of the nearest site based on the server deployment location and ensure that the URL is the same as the domain name used for obtaining the token.
        var requestUrl = domain + "/api/jas/open/players/player-accounts/team-player/convert";
        HttpWebRequest request = WebRequest.Create(requestUrl) as HttpWebRequest;
        request.Method = "post";
        request.ContentType = "application/json";
        request.Headers.Add("client_id", clientId);
        request.Headers.Add("Authorization", "Bearer " + token);
        request.Headers.Add("appId", appId);
        Dictionary<string, object> dic = new Dictionary<string, object>
        {
            {"srcCpId", srcCpId},
            {"dstCpId", dstCpId},
            {"teamPlayerIds", teamPlayerIds}
        };
        string sendData = JsonConvert.SerializeObject(dic, Formatting.Indented);
        Console.WriteLine(sendData);
        byte[] byteData = Encoding.GetEncoding("utf-8").GetBytes(sendData);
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
    catch (Exception e)
    {
        Console.WriteLine(e.ToString());
    }
}
```

```
PHP
/**
 * Convert teamPlayerId in batches.
 *
 * @param string $domain Select the URL of the nearest site based on the server deployment location. The domain name in the URL must be the same as that used for obtaining a token.
 * @param string $client_id Client ID used for authentication.
 * @param string $token Token used for a POST authentication request.
 * @param array $teamPlayerIds teamPlayerId list before the transfer.
 * @param string $appId App ID of the game.
 * @Param long $srcCpId ID of the developer who transfers the game.
 * @Param long $dstCpId ID of the developer who receives the game.
 * @throws Exception
 */
public function batch_convert_teamPlayerIds(string $domain, string $client_id, string $token, array $teamPlayerIds, string $appId, long $srcCpId, long $dstCpId)
{
    $curl = curl_init();
    $data = array("teamPlayerIds" => $teamPlayerIds, "srcCpId" => $srcCpId, "dstCpId" => $dstCpId);
    curl_setopt_array($curl, array(
        CURLOPT_URL => $domain . '/api/jas/open/players/player-accounts/team-player/convert',
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_ENCODING => '',
        CURLOPT_MAXREDIRS => 10,
        CURLOPT_TIMEOUT => 0,
        CURLOPT_FOLLOWLOCATION => true,
        CURLOPT_SSL_VERIFYHOST => false,
        CURLOPT_SSL_VERIFYPEER => false,
        CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
        CURLOPT_CUSTOMREQUEST => 'POST',
        CURLOPT_POSTFIELDS => json_encode($data),
        CURLOPT_HTTPHEADER => array(
            'client_id: ' . $client_id,
            'Authorization: Bearer ' . $token,
            'Content-Type: application/json',
            'appId: ' . $appId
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
```

```
Python
from getToken import *
class BatchGetOpenIdsSolution:
    @staticmethod
    def batch_convert_team_player_ids(domain, client_id, access_token, team_player_id, app_id, src_cp_id, dst_cp_id):
        url = domain + '/api/jas/open/players/player-accounts/team-player/convert'
        data = {"teamPlayerIds": team_player_id, "srcCpId": src_cp_id, "dstCpId": dst_cp_id}
        payload = json.dumps(data)
        headers = {
            'client_id': client_id,
            'Authorization': 'Bearer ' + access_token,
            'Content-Type': 'application/json',
            'appId': app_id
        }
        response = requests.request("POST", url, headers=headers, data=payload)
        print(response.text)
if __name__ == "__main__":
    # Select the URL of the nearest site based on your server deployment location. The domain name of the China site URL is used as an example here.
    input_domain = 'https://connect-api.cloud.huawei.com'
    # Client ID.
    input_client_id = 'xxxxxxx'
    # Client secret.
    input_client_secret = 'xxxxxxxx'
    # Obtain a token.
    token_function = GetToken()
    input_access_token = token_function.get_token(input_domain, input_client_id, input_client_secret)
    # App ID of the game.
    input_app_id = 'xxxxx'
    # List of teamPlayerIds to be converted. A maximum of 1,000 player IDs can be converted at a time. The following example lists two player IDs.
    input_player_Ids = ['xxxxxxx', 'xxxxxx']
    # ID of the developer who transfers the game.
    input_src_cp_id = 111111
    # ID of the developer who receives the game.
    input_dst_cp_id = 222222
    batch_function = BatchGetOpenIdsSolution()
    batch_function.batch_convert_team_player_ids(input_domain, input_client_id, input_access_token, input_player_Ids, input_app_id, input_src_cp_id, input_dst_cp_id)
```
