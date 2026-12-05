---
title: "校验登录签名"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-server-login-signature-0000002399796769
fileName: games-api-quickgame-server-login-signature-0000002399796769
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > Server"
updated: "2026-10-26 08:59:34"
---
# 校验登录签名

#### 接口介绍

应用服务端在获取登录签名后调用此接口请求华为游戏服务器进行登录验签。

#### 使用场景

当应用客户端在调用login接口获取登录结果后，传递给应用服务端。为了确保登录结果的准确性，应用的服务端需要调用本接口向华为游戏服务器验证登录结果中的登录签名，验证成功后才能确定登录成功。

#### 接口约束

调用本接口前必须已经成功调用login接口。

#### 接口原型

|  |  |
| --- | --- |
| 承载协议 | HTTPS POST |
| 接口方向 | 开发者服务器 -> 华为游戏服务器 |
| 接口URL | https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi 注意： 此接口当前不支持SSL双向认证，在发送HTTPS请求时需要先关闭SSL认证，示例代码请参见[服务端示例代码](#section264818163918)。 |
| 数据格式 | 请求：Content-Type: application/x-www-form-urlencoded（表单方式） 响应：Content-Type: application/json |

#### 请求参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 是否参与签名 | 参数说明 |
| --- | --- | --- | --- | --- |
| method | M | string | 是 | 固定传入“external.hms.gs.checkPlayerSign”。 |
| appId | M | string | 是 | 快游戏的APP ID，获取方法请参见[获取APP ID](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-account-kit-0000002317894820#section1148753814717)。 |
| cpId | M | string | 是 | 商户ID，即华为开发者联盟给开发者分配的“支付ID”。 |
| ts | M | string | 是 | 时间戳，原始值取自login接口返回的ts参数。 |
| playerId | M | string | 是 | 玩家ID，原始值取自login接口返回的playerId参数。 |
| playerLevel | M | string | 是 | 玩家等级。原始值取自login接口返回的playerLevel参数。 |
| playerSSign | M | string | 是 | 登录签名。原始值取自login接口返回的gameAuthSign参数。 |
| cpSign | M | string | 否 | 用于华为游戏服务器对请求参数验签的签名字符串。为防止请求被篡改，应用需要根据[登录验签接口签名字符串的生成方法](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-loginsign-0000002365997076)中的方法生成签名字符串，华为服务器在收到请求后会对签名字符串进行验签，验签成功后才会进行后续处理，否则将返回失败错误码。 |

#### 请求示例

```
POST /gameservice/api/gbClientApi HTTP/1.1
Content-Type: application/x-www-form-urlencoded
User-Agent: PostmanRuntime/7.24.0
Accept: */*
Host: jos-open-api.cloud.huawei.com
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 717
playerLevel=2&playerSSign=*****&method=external.hms.gs.checkPlayerSign&openIdSign=******&cpId=89****0000013&openId=******&appId=******&cpSign=******&playerId=****&ts=*****
```

#### 响应参数

| 参数名称 | 必选(M)/可选(O) | 类型 | 是否参与验签 | 参数说明 |
| --- | --- | --- | --- | --- |
| rtnCode | M | int | 是 | 登录验签的返回码： 0：验签成功。 -1：验签失败，请检查签名字符串是否按要求生成、时间戳是否失效、签名是否进行urlencode等。 1：接口鉴权失败，请检查应用是否已创建且申请了游戏服务和支付服务。 3001：参数错误，请检查传参是否满足格式要求、是否遗漏。 |
| ts | O | string | 是 | 接口返回的当前时间的时间戳，即当前时间距1970年的毫秒数。此参数仅在rtnCode等于0时返回。 |
| rtnSign | O | string | 否 | 返回参数的签名字符串。 应用可以参考[对登录验签响应消息验签](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-server-verify-sign-0000002399676897)对签名字符串进行验签，确认响应消息是否被篡改。 |

#### 响应示例

```
HTTP/1.1 200 OK
Date: Tue, 19 May 2020 06:28:02 GMT
Content-Type: application/json; charset=utf-8
Transfer-Encoding: chunked
Connection: keep-alive
Content-Encoding: gzip
Server: elb
{
    "rtnSign":"AQTAMeaEw9T644EdR46uyv1ZMfMP*******4CE/FOCKm8rc/fDHuTKT1sJHsL3S0S3J1Y3YOLwg15Hgbh/Ib6Re2JDl3T9sNanMN/u+s0pTmR5l6YWpbiDaoLZFkHS+tKEMrOLnelBS+UtpdGuoA5YQM16FMsEOrgD9y6NzxwY=",
    "rtnCode":0,
    "ts":"1589*****02"
}
```

#### 服务端示例代码

游戏服务端登录验签示例代码包含JAVA、PHP、C#、Python语言的示例代码，供您参考实现游戏相关功能。

#### JAVA

- 登录验签示例代码（GameServiceCallDemo.java）
  ```
  package com.huawei.gameserver.demo;
  import org.apache.commons.codec.binary.Base64;
  import org.apache.http.HttpResponse;
  import org.apache.http.NameValuePair;
  import org.apache.http.client.entity.UrlEncodedFormEntity;
  import org.apache.http.client.methods.HttpPost;
  import org.apache.http.conn.ssl.NoopHostnameVerifier;
  import org.apache.http.conn.ssl.TrustStrategy;
  import org.apache.http.impl.client.CloseableHttpClient;
  import org.apache.http.impl.client.HttpClients;
  import org.apache.http.message.BasicNameValuePair;
  import org.apache.http.ssl.SSLContexts;
  import org.apache.http.util.Asserts;
  import org.apache.http.util.EntityUtils;
  import com.alibaba.fastjson.JSON;
  import java.io.IOException;
  import java.io.UnsupportedEncodingException;
  import java.net.URLEncoder;
  import java.nio.charset.Charset;
  import java.security.KeyFactory;
  import java.security.PrivateKey;
  import java.security.Signature;
  import java.security.cert.CertificateException;
  import java.security.cert.X509Certificate;
  import java.security.spec.PKCS8EncodedKeySpec;
  import java.util.ArrayList;
  import java.util.HashMap;
  import java.util.List;
  import java.util.Map;
  import java.util.TreeMap;
  import javax.net.ssl.SSLContext;
  public class GameServiceCallDemo
  {
      private static final String RETURN_CODE_SUCCEED = "0";
      private static final int HTTP_RESPONSE_STATUS_CODE_OK = 200;
      /**       
       *       
       * @param requestUri 请求URL      
       * @param requestParams 请求参数对 
       * @param cpAuthKey CP侧签名私钥
      */   
      public static void callGameService(String requestUri, Map<String,String> requestParams, final String cpAuthKey)
      {
          requestParams.put("cpSign",generateCPSign(requestParams,cpAuthKey));
          // 响应消息中返回参数     
          Map<String,Object> responseParamPairs = doPost(requestUri,requestParams);
          if(responseParamPairs.isEmpty())
          {
              System.out.println("None response parameter.");
          }
          else
          {
              if(RETURN_CODE_SUCCEED.equalsIgnoreCase(getString("rtnCode",responseParamPairs)))
              {
                  System.out.println("rtnCode: " + getString("rtnCode",responseParamPairs));
                  System.out.println("ts: " + getString("ts",responseParamPairs));
                  System.out.println("rtnSign: " + getString("rtnSign",responseParamPairs));
              }
              else
              {
                  System.out.println("rtnCode: " + getString("rtnCode",responseParamPairs));
                  System.out.println("errMsg: " + getString("errMsg",responseParamPairs));
              }
          }
      }
      private static String getString(String key,Map<String,Object> responseParamPairs)
      {
          Asserts.notNull(responseParamPairs, "responseParamPairs");
          Object value = responseParamPairs.get(key);
          if (value == null) {
              return null;
          }
          return value.toString();
      }
      /**       
                   *     创建跳过SSL验证的httpClient实例，https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi这个地址暂时没有添加SSL证书，所以需要跳过SSL验证
       */
      private static CloseableHttpClient getIgnoeSSLClient() throws Exception {
             SSLContext sslContext = SSLContexts.custom().loadTrustMaterial(null, new TrustStrategy() {
                @Override
                public boolean isTrusted(X509Certificate[] x509Certificates, String s) throws CertificateException {
                   return true;
                }
             }).build();
             //创建httpClient
             CloseableHttpClient client = HttpClients.custom().setSSLContext(sslContext).
                   setSSLHostnameVerifier(new NoopHostnameVerifier()).build();
             return client;
          }
      private static Map<String,Object> doPost(String url, Map<String, String> paramaters)
      {
          HttpPost httpReq = new HttpPost(url);
          // 创建无需SSL验证的httpClient实例. 
          CloseableHttpClient httpclient = null ;
         try {
             httpclient = getIgnoeSSLClient();
         } catch (Exception e1) {
             // TODO Auto-generated catch block
             e1.printStackTrace();
         }
          try
          {
              if (paramaters != null)
              {
                  List<NameValuePair> paramPairs = new ArrayList<NameValuePair>();
                  BasicNameValuePair bnv;
                  for (Map.Entry<String, String> entry : paramaters.entrySet())
                  {
                      bnv = new BasicNameValuePair(entry.getKey(), entry.getValue());
                      paramPairs.add(bnv);
                  }
                  httpReq.setEntity(new UrlEncodedFormEntity(paramPairs, "UTF-8"));
              }
              Map<String,Object> responseParamPairs = new HashMap<>();
              HttpResponse resp = httpclient.execute(httpReq);
              if(null != resp && HTTP_RESPONSE_STATUS_CODE_OK == resp.getStatusLine().getStatusCode())
              {
                  responseParamPairs = JSON.parseObject(EntityUtils.toString(resp.getEntity()));
              }
              return responseParamPairs;
          }
          catch (Exception e)
          {
              e.printStackTrace();
              return null;
          }
          finally
          {
              try
              {
                  httpclient.close();
              }
              catch (IOException e)
              {
                  e.printStackTrace();
              }
          }
      }
      private static String sign(byte[] data, String privateKey)
      {
          try
          {
              byte[] e = Base64.decodeBase64(privateKey);
              PKCS8EncodedKeySpec pkcs8KeySpec = new PKCS8EncodedKeySpec(e);
              KeyFactory keyFactory = KeyFactory.getInstance("RSA");
              PrivateKey privateK = keyFactory.generatePrivate(pkcs8KeySpec);
              Signature signature = Signature.getInstance("SHA256WithRSA");
              signature.initSign(privateK);
              signature.update(data);
              String signs = Base64.encodeBase64String(signature.sign());
              return signs;
          }
          catch (Exception var)
          {
              System.out.println("SignUtil.sign error." + var);
              return "";
          }
      }
      /**       
       * 根据参数Map构造排序好的参数串       
       *       
       * @param params       
       * @return       
       */   
      private static String format(Map<String, String> params)
      {
          StringBuffer base = new StringBuffer();
          Map<String, String> tempMap = new TreeMap<String, String>(params);
          // 获取计算nsp_key的基础串       
          try
          {
              for (Map.Entry<String, String> entry : tempMap.entrySet())
              {
                  String k = entry.getKey();
                  String v = entry.getValue();
                  base.append(k).append("=").append(URLEncoder.encode(v, "UTF-8")).append("&");
              }
          }
          catch (UnsupportedEncodingException e)
          {
              System.out.println("Encode parameters failed.");
              e.printStackTrace();
          }
          String body = base.toString().substring(0, base.toString().length() - 1);
          // 空格和星号转义     
          body = body.replaceAll("\\+", "%20").replaceAll("\\*", "%2A");
          return body;
      }
      private static String generateCPSign(Map<String,String> requestParams,final String cpAuthKey)
      {
          // 对消息体中查询字符串按字典序排序并且进行URLCode编码       
          String baseStr = format(requestParams);       
          // 用CP侧签名私钥对上述编码后的请求字符串进行签名     
          String cpSign = sign(baseStr.getBytes(Charset.forName("UTF-8")), cpAuthKey);
          return cpSign;
      }
  }
  ```
- 登录验签测试代码（loginmain.java）
  ```
  /**
   * 本程序可以用于应用服务端发送验证登录签名请求时，使用真实数据测试验签结果。
   */
  package com.huawei.gameserver.demo;
  import java.util.HashMap;
  import java.util.Map;
  public class loginmain {
      public static void main(String[] args)
      {
          // CP签名游戏私钥       
          final String CP_AUTH_SIGN_PRIVATE_KEY = "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC7Of+k72nxF2cfMZHA9hOf8fq8QYnvhvhf3sFwILGMwXDNsbXz6QlVN9wxgYK/R+2RPTkj5qR0ERg92Sv6TyzpQ*************zhlE9wcSAyKuMATzWlIT62yf6H/MR4YrWWkFKgi9v3YGeM28DyfTOA0pqp8hnGJc84SQs5ZxWFbtCQ3GKf5U4jMTedAnwdQRLHmK73Xz7csaxNUv5MMiH4GZ+56ELatLyyIaHntEzKLmsaOOqWbKdjjpKQuoKFZMH0hp2c84Boz/TUtQuDk6A2rE6zSPDDsCbd1K6nVFsXRv4XxtDljTh0eDigp3ah8hGOUVAgMBAAECggEAEpyyaEAQpRHxg21XEvqjeswAZAST5MbjHAy16CKn49k7EIexEd1Bu0IBVr6MM92/pSeT7Zi5Eny8jzFuqMSEL2/5LRDCvNSqH6CsLHl1ABJ0D6iFbZVMd8mi30yGfxBw/YwmCqrlsoPXaIRXtyl9QjEqi0pkPkJ2GVLcX6f7zv9mV1fxDtKt6/CIb4JzHSlx79qrdophqTK1DS5rvwN6KDBCx/j/LQRxIiZVRDIYk/thuzCh3qInA0HG+Aj6s2Y8NkTVpkRkrm8zwxa/6WiHw+L/VLqo5Avc9rqA0XfCtgtf0P7aTq+VVFAcccbHJaMSs+uHGXODTgChZQmSC49s4QKBgQD3H/Hky9d8El1CWYlfCCNjD8Vc9Qpognn/+Ok6CngKh5HCtPZYG09sZchdxPRqEJLm/zWUfzI6NQn0bmOv4eK13ZdSHmAhR51Q7X8BHaEcK3ff1gnn5fQnodfYusRuQSaQjjK9KHrQWE/iIBtNrLW0CqzzD30MtQwtPGzIVN4rnQKBgQDB81oUTsCbMVewZI3VctgbRyDL6+SDvGeUJW+wkFe7iBWi4/h3C2tD/LQD0MvQIvipbgHU5JDTP9uAmOCwNEck1y8VN+R3UYxFlR2afWrBOtr9vF0CMqnFKG7+ER8muVyYg9RK+91H+KNErmY3P+GfKkyIHAjJEdgRRMZxMrqR2QKBgGrvaNXvmxw2OiLG6dm0hNON9IJoCov0weQRCqMx+oXb6igN9HdlwfWPCagB3R20dEz+7GmIrOxhHSCnT/3AykCWVa+UM1bTTXDChG2wK5IsASBb10eAyykHMIa5Mtze1lhBIBWYWaSkQlUAPbBb5vi0kehPsHX6Nf2xIwWBK+5FAoGBAJ1Fjxr+jTKLPXcc4uJd4R2lfNO/Misc4MUB4mLDeVDpVdojkDxANzgHN5YMfukFIqyJNtUCjumuU3kg/roDellGYLiM/SdAKkXWWA4Je0K7Tg8I6ka4/G+SjQZare8ByjMmW0R+nf4ZgZNU9DADDhq5+xs32Gvrm1DNezkZkK5pAoGBAPNlwiQII4c4+KhxiZ9RoOURK5r0ye22szlAYjLy/epOf/yf50+376TvA+wDM/xeliYRjZZ6s2Cy3r0LsoL4j/JMu7EzHHeuoUpNSOvvO/6FiUBCF4/W9YPp2iou8QjVZNCPcWILwTTKAiFrA4RFjJAfqugvFML4geSWNaZVmKm2";
          // 游戏服务器提供给CP签名接口URL       
          final String requestUri = "https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi";
          // CP请求参数
          Map<String,String> mockRequestParams = new HashMap<>();
          mockRequestParams.put("method","external.hms.gs.checkPlayerSign");
          mockRequestParams.put("appId","100*****69");
          mockRequestParams.put("cpId","890****00000000017");
          mockRequestParams.put("ts","1559651165374");
          mockRequestParams.put("playerId","117*****0901148");
          mockRequestParams.put("playerLevel","1");
          mockRequestParams.put("playerSSign","LQXFaHpEHEk5qsvzzCr9g1k/M/LNTf/HTrH0NVl34d7cF3sSPzLtbUujNS0Z+ZGPOpa2KusCM5EOMOx48imli3vQ7aS/ZVsdfnloItRg7RYOT/aM6mXABGDbiu3**********UXsReaAeQMb6utRjTuaLKFMpNRDvX0PJUX9JKPsgr88OZJXAFrKNfyMOHr9dJg/aEpkh6s5hrbAU0GlHaSTeb8LiDL85GuIOIo7M5N6w3W2d+XIAytD43FDzkgczWX3obXCWad5sqLbM0Yjq7/lonAOlD5hsH7ZmmSEVCBBvhl60f5V5YGdoMxPxpv9UfTxySyMqDWfscO1oE8g==");
          GameServiceCallDemo.callGameService(requestUri,mockRequestParams,CP_AUTH_SIGN_PRIVATE_KEY);
      }
  }
  ```

#### PHP

- app.php
  ```
  <?php
      require_once "service.class.php";
      // Create a Game Center Service Instance
      $service = new GameCPService([
      // Game Center server basic URL
     "baseUri" => "https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi/",
      // appId of the game
      "appId" => "10000",
      // cpId of the game
      "cpId" => "1000",
      // Signature private key. Note that the private key statement must be added before and after the private key.
      "privateKey" => "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQCHJJ1kxhOXDh4M9QgXj2sXahxG7clGnWDp5YW9f/+Xyf2RzZma1JB76KqXh2ZNyJfpG/4tsUqm1KBQ3w1glvsvUsCcuiAhVmT3CkN7+M/S+ttcXIlNfT+x2UH4h50d1IPLr7qSjgiBkPcW2WFFXxRfaUqSg7xhLp+9ydXJJFQbvTBKCpr2HFRl4DEuF5SxganG8SQau/swCf2l3lHnrIm4ER5B+O4RNqYr/AMo6tge1LXaYp9ss8TM3VmTTGNHGcIaPvSIeBsT4XolhkZ0RyyT++m1ABSKn1kA8Rv5vjzj5WbHDi8LefreQ3gcBax26h/6tbvgTgMwIDzokRrUOM39AgMBAAECggEAcpm7GtTZkfP3ybcUKJ6HCvEBj6hfUZFtuIrZccwUW4x/id/WzTRKXbj8yMiaGYXsRFJnpim9C2ItnMa5mloOIaBEE+PGEV8o+VDrzzo8SkZONLGIAX0fwVpiFjYyJzSqmtSnG1Z0oiLjVa37TY+GQC6SfVJXMfYOoiuBLjOvW2FB8AJQX6G8dU6S4WZc1RdJ9ZyyQgcfKtt/kvja/JroMkOx2SQ13Yd7BU19xFVJCPiEPF9K+CtTIYO/hkHdUwh8+p74QaEHemJ1HfE2bFtZMEplBoSa06zwzUVx0WV1Y3j/qg7rxrDNl6ITmWTyQEn3bdJn0XPrvcRmv4sgce1K4QKBgQDWNyEUlg3yMKJyNmnK8oLUggXNkBC7ayRkN67MsUdS9gsFBhlOZeocrzb+T9GZUpVfDGmLO5708P8eZbRDDNRSVMyr0eV89sPXx579kyV9/nMzA65LasldlNC15gyr61/ldp6Uleb3bUEeYe7AkRnzSrJfLOTLUoTi7huVY59vKQKBgQChgP/FoWD9U/Ahz72IGS3CFFeHZMjFQfryrVBu5aL8iXeTj9ansKeUbIecYW3UqS+HbO6vbx+VvHeG5wlSEbernMNWrny5FQzeichKjbOkXmp50dQVvuebyvPYaIAkB7BFLEXqk0rBn5TPPQFS4bLcXe/xeCkF0Gd+uBrI4IpGtQKBgG1uFjkU+qTZUXL09xBU2J7EmUBMsy966UlE5MfuXBg2VqTHW9Af4furSnWZwuIHPQUkKxqUZ3yLTFhz7iU+fYxdg3zWqdwvlxY5BLBXJhT6ElFiNPyT3bAvoHr7vUdp40AuW45eEXIeXuCteLDorxAI/Zv/LBXt3rKqnm6vSLgZAoGASa7dAoGaCnndOM/anNk/8yfstyzYHIb5wvYnmDDUp3rgP0aEnIUQL7tEM6iPv1JhCNw+GXQNaPdPYRDPQ84pifY/eLCq3pYoBO+/naQAraEV2vZMWI98g6uYjMdAjy+i0CxeyaLhnGz+K36dt/6Y58lDy1sS/EAUt8+vCK7I53ECgYEAu/Sup6U7CPpNarNbfgNJGpNtijMWSwuM5cwB/7T1uhiA9pR9pxkjOA2RxopokqmjfhKSNi6MLSfkxayK/x/33VqJotqMylQns2G9ZlAJ+zUkB/Ihe1eSkP14e3jiFDaYuXwdW8JUUHVXv+dagCdu/aTZdrJg9UmrnYY6qx9F7gc=\n-----END PRIVATE KEY-----\n",
      // Signature public key. Note that the public key statement must be added before and after the public key.
       "publicKey" => "-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCLyuTXVJ3mK8/eh5r2OcGknMvBimaJJE7ocuyd6bVjB/NQaSL1EdBgmdPVt4TENSYky+wt3W8C5nIIp5rB4F/eOgs+V4j0AmgVzpvrmdAVXVhuVLfhAtFCWgPvZ4KsDKFOw1VbWUWM6TetW57KpQ+xb1lLDFSI8PZFxvP1KpDP9QIDAQAB\n-----END PUBLIC KEY-----\n"
      ]);
      // Initiate a request for verifying player signature
      $request = [
          // Player ID obtained from playerId in the GameUserData object returned by the client login interface
          "playerId" => "100",
          // Player level obtained from playerLevel in the GameUserData object returned by the client login interface
          "playerLevel" => "10",
          // Time stamp obtained from ts in the GameUserData object returned by the client login interface
          "ts" => "1350539672156",
          // Request parameter signature value obtained from gameAuthSign in the GameUserData object returned by the client login interface
          "playerSSign" => "VUOoWexHeQC98OFHyWapgKSACDwBgEHWb6IvPutKO0Z/wSVU3SDoK7/vnaLsYte6cYJu/RVWxoGh8lJfHuMoMucKutoNEXnAnPgTG5cfXf79DCtTnhMJ3lHBjaYFD03RWb2XBRKlnF7m455DeU2bvPZOsi7BhTDNPD0bTxY7PWlASLCSX7C7WqHN4/AWxDiU+ki2pPBstuSDecoUQQATBU35bQE2V7DtOsoGAhseuKXZe7yExMqszyZHLKaaqsbqq1rCua6FvJtwlwO82eY7N5kyW29r3MQ/uW1XGh4aPDods9UfD90BSLoPPmLjV9tREX/HFIdxkZ3FVWbkcWR4YQ=="
      ];
      $isValid = false;
      try {
          $isValid = $service->checkPlayerSign($request);
          } catch(Exception $e) {
          echo "Call checkPlayerSign failed. " . $e->getMessage();
          return;
      }
      echo "Check player sign result: " . $isValid;
  ?>
  ```
- service.class.php
  ```
  <?php
  /**
   * Game Center CP service class
   */
  class GameCPService {
      // Game server interface basic path
      private $baseUri;
      // appId of the game obtained from HUAWEI Developer
      private $appId;
      // cpId of the game obtained from HUAWEI Developer
      private $cpId;
      // Signature private key
      private $privateKey;
      // Signature public key
      private $publicKey;
      public function __construct($args) {
          $this->baseUri = $args["baseUri"];
          $this->appId = $args["appId"];
          $this->cpId = $args["cpId"];
          $this->privateKey = $args["privateKey"];
          $this->publicKey = $args["publicKey"];
      }
      /**
       * Sign request parameters
       *
       * @param array   $parameters Request parameter array
       * @return string Signature result
       */
      private function sign($parameters) {
          // Construct Signature Base String
          uksort($parameters, "strcmp");
          $pairs = [];
          foreach ($parameters as $key => $value) {
              $pairs[] = $key . "=" . rawurlencode($value);
          }
          $sbs = implode("&", $pairs);
          // Signature request
          $signature  = "";
          openssl_sign($sbs, $signature, $this->privateKey, "SHA256");
          return base64_encode($signature);
      }
      /**
       * Perform integrity check on response packets
       *
       * @param object Response packet
       * @return boolean true indicates verification is successful, while false indicates verification fails
       */
      private function verify($response) {
          if($response->rtnCode == 0) {
              $rtnSign = base64_decode($response->rtnSign);
              unset($response->rtnSign);
              $fields = [];
              foreach ($response as $key => $value) {
                  $fields[] = $key . "=" . rawurlencode($value);
              }
              usort($fields, "strcmp");
              $sbs = implode("&", $fields);
              return openssl_verify($sbs, $rtnSign, $this->publicKey, "SHA256") == 1;
          }
          return true;
      }
      /**
       * Initiate a request to call the Game Center
       *
       * @param  string $path       Request resource path
       * @param  string $method     Request interface name
       * @param  array  $parameters Request parameter
       * @return object Response result
       */
      public function call($path, $method, $parameters) {
          // Supplement common fields of interface specification
          $parameters["method"] = $method;
          $parameters["cpId"] = $this->cpId;
          $parameters["appId"] = $this->appId;
          // Sign the request
          $parameters["cpSign"] = $this->sign($parameters);
          // Construct the request Body
          $fields = [];
          foreach ($parameters as $key => $value) {
              $fields[] = $key . "=" . rawurlencode($value);
          }
          $body = implode("&", $fields);
          // Initiate a HTTP(s) request
          $ch = curl_init();
          curl_setopt($ch, CURLOPT_URL, $this->baseUri . $path);
          curl_setopt($ch, CURLOPT_POST, true);
          curl_setopt($ch, CURLOPT_POSTFIELDS, $body);
          curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
          curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
          curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, false);
          $output = curl_exec($ch);
          if (curl_errno($ch)) {
              throw new Exception(curl_error($ch));
          }
          curl_close($ch);
          // Return the response result
          $response = json_decode($output);
          if(!$this->verify($response)) {
              throw new Exception("Verify response failed.");
          }
          return $response;
      }
      /**
       * Verify the player signature
       *
       * @param  array  $parameters Request parameter array
       * @return boolean true indicates verification is successful, while false indicates verification fails
       */
      public function checkPlayerSign($parameters) {
          $response = $this->call("api/gbClientApi", "external.hms.gs.checkPlayerSign", $parameters);
          return $response->rtnCode == 0;
      }
  }
  ```

#### C#

- RequestHelper.cs
  ```
  using System;
  using System.Collections.Generic;
  using System.Net.Http;
  using System.Text;
  using System.Web;
  using Newtonsoft.Json;
  namespace GameServiceDemo
  {
      public sealed class RequestHelper
      {
          /*CP private key*/
          private const string CP_AUTH_SIGN_PRIVATE_KEY = " MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQCHJJ1kxhOXDh4M9QgXj2sXahxG7clGnWDp5YW9f/+Xyf2RzZma1JB76KqXh2ZNyJfpG/4tsUqm1KBQ3w1glvsvUsCcuiAhVmT3CkN7+M/S+ttcXIlNfT+x2UH4h50d1IPLr7qSjgiBkPcW2WFFXxRfaUqSg7xhLp+9ydXJJFQbvTBKCpr2HFRl4DEuF5SxganG8SQau/swCf2l3lHnrIm4ER5B+O4RNqYr/AMo6tge1LXaYp9ss8TM3VmTTGNHGcIaPvSIeBsT4XolhkZ0RyyT++m1ABSKn1kA8Rv5vjzj5WbHDi8LefreQ3gcBax26h/6tbvgTgMwIDzokRrUOM39AgMBAAECggEAcpm7GtTZkfP3ybcUKJ6HCvEBj6hfUZFtuIrZccwUW4x/id/WzTRKXbj8yMiaGYXsRFJnpim9C2ItnMa5mloOIaBEE+PGEV8o+VDrzzo8SkZONLGIAX0fwVpiFjYyJzSqmtSnG1Z0oiLjVa37TY+GQC6SfVJXMfYOoiuBLjOvW2FB8AJQX6G8dU6S4WZc1RdJ9ZyyQgcfKtt/kvja/JroMkOx2SQ13Yd7BU19xFVJCPiEPF9K+CtTIYO/hkHdUwh8+p74QaEHemJ1HfE2bFtZMEplBoSa06zwzUVx0WV1Y3j/qg7rxrDNl6ITmWTyQEn3bdJn0XPrvcRmv4sgce1K4QKBgQDWNyEUlg3yMKJyNmnK8oLUggXNkBC7ayRkN67MsUdS9gsFBhlOZeocrzb+T9GZUpVfDGmLO5708P8eZbRDDNRSVMyr0eV89sPXx579kyV9/nMzA65LasldlNC15gyr61/ldp6Uleb3bUEeYe7AkRnzSrJfLOTLUoTi7huVY59vKQKBgQChgP/FoWD9U/Ahz72IGS3CFFeHZMjFQfryrVBu5aL8iXeTj9ansKeUbIecYW3UqS+HbO6vbx+VvHeG5wlSEbernMNWrny5FQzeichKjbOkXmp50dQVvuebyvPYaIAkB7BFLEXqk0rBn5TPPQFS4bLcXe/xeCkF0Gd+uBrI4IpGtQKBgG1uFjkU+qTZUXL09xBU2J7EmUBMsy966UlE5MfuXBg2VqTHW9Af4furSnWZwuIHPQUkKxqUZ3yLTFhz7iU+fYxdg3zWqdwvlxY5BLBXJhT6ElFiNPyT3bAvoHr7vUdp40AuW45eEXIeXuCteLDorxAI/Zv/LBXt3rKqnm6vSLgZAoGASa7dAoGaCnndOM/anNk/8yfstyzYHIb5wvYnmDDUp3rgP0aEnIUQL7tEM6iPv1JhCNw+GXQNaPdPYRDPQ84pifY/eLCq3pYoBO+/naQAraEV2vZMWI98g6uYjMdAjy+i0CxeyaLhnGz+K36dt/6Y58lDy1sS/EAUt8+vCK7I53ECgYEAu/Sup6U7CPpNarNbfgNJGpNtijMWSwuM5cwB/7T1uhiA9pR9pxkjOA2RxopokqmjfhKSNi6MLSfkxayK/x/33VqJotqMylQns2G9ZlAJ+zUkB/Ihe1eSkP14e3jiFDaYuXwdW8JUUHVXv+dagCdu/aTZdrJg9UmrnYY6qx9F7gc=";
          /*CP public key*/
          private const string CP_AUTH_SIGN_PUBLIC_KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCLyuTXVJ3mK8/eh5r2OcGknMvBimaJJE7ocuyd6bVjB/NQaSL1EdBgmdPVt4TENSYky+wt3W8C5nIIp5rB4F/eOgs+V4j0AmgVzpvrmdAVXVhuVLfhAtFCWgPvZ4KsDKFOw1VbWUWM6TetW57KpQ+xb1lLDFSI8PZFxvP1KpDP9QIDAQAB";
          public static void Main()
          {
              Dictionary<string, string> dictionary = new Dictionary<string, string>();
              dictionary.Add("method", "external.hms.gs.checkPlayerSign");
              dictionary.Add("appId", "300011255");//appId of the game obtained from HUAWEI Developer
              dictionary.Add("cpId", "900086000000000375");//cpId of the game obtained from HUAWEI Developer
              dictionary.Add("ts", "1516175123000");//Time stamp obtained from ts in the GameUserData object returned by the client login interface
              dictionary.Add("playerId", "1646420000000006");//Player ID obtained from playerId in the GameUserData object returned by the client login interface
              dictionary.Add("playerLevel", "2");//Player level obtained from playerLevel in the GameUserData object returned by the client login interface
              dictionary.Add("playerSSign", "fD3Qj8a0MB4tWb4ptkR9bySZVPKR6y+dftaDWcK+uoP86guKDl5ymYHT7X2++euMufDRP5oB9wwzsAHHcqe2DyN5hoPymvxwMsVRBNHJZ7kC3Ao9KeY5TUVYBHnZNc0v5t2gWQFfutoE4qaSxfgA5IbrITQeOJIrFnTfXtwgc29xo2ZM0BJTdVKxxeOUT7GF4KY7cOKOZpSqMr+GmVNF0SdEMtK/kcC6NZElN201g4RembipULtSCusdo7JGgeLeCnTqRM/O7EXZDjEAI0CEf6SLP0K3Dyv/arkqE5y/56UpV0MfjjTu2yslcrnWCpNpyHs21i5EjTw/Gex9mBYbBQ==");//Authentication signature obtained from gameAuthSign in the GameUserData object returned by the client login interface
              StringBuilder stringBuilder = new StringBuilder();
              List<KeyValuePair<string, string>> paramList = new List<KeyValuePair<string, string>>(dictionary);
              paramList.Sort(delegate (KeyValuePair<string, string> s1, KeyValuePair<string, string> s2)
              {
                  return s1.Key.CompareTo(s2.Key);
              });
              dictionary.Clear();
              foreach (KeyValuePair<string, string> kvp in paramList)
              {
                  stringBuilder.Append(kvp.Key).Append("=").Append(UrlEncode(kvp.Value, Encoding.UTF8)).Append("&");
              }
             stringBuilder.Remove(stringBuilder.Length - 1, 1);
             string cpSign = SignUtil.sign(stringBuilder.ToString(), CP_AUTH_SIGN_PRIVATE_KEY);
             paramList.Add(new KeyValuePair<string, string>("cpSign", cpSign));
             String url = "https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi";
             HttpClient httpClient = new HttpClient();
             HttpResponseMessage response = httpClient.PostAsync(new Uri(url), new FormUrlEncodedContent(paramList)).Result;
             String result = response.Content.ReadAsStringAsync().Result;
             Dictionary<string, string> jsonData = JsonConvert.DeserializeObject<Dictionary<string, string>>(result);
             String rtnCode = jsonData["rtnCode"];
             if (rtnCode.Equals("0"))//0 indicates that the authentication is passed and the CP needs to verify.
             {
                 String ts = jsonData["ts"];
                 String rtnSign = jsonData["rtnSign"];
                 String data = "rtnCode=" + rtnCode + "&ts=" + ts;
                 bool ok = SignUtil.verify(data, rtnSign, CP_AUTH_SIGN_PUBLIC_KEY);
                 Console.WriteLine(ok);
             }
             else
             {
                 Console.WriteLine(jsonData["rtnCode"]);
                 Console.WriteLine(jsonData["errMsg"]);
             }
         }
         /// <summary>
         /// url encode, convert partial escape characters obtained from UrlEncode of the C# version to uppercase letters to ensure compatibility with JAVA.
         /// </summary>
         /// <param name="temp">characters to be encoded</param>
         /// <param name="encoding">Encoding</param>
         /// <returns></returns>
         private static string UrlEncode(string temp, Encoding encoding)
         {
             StringBuilder stringBuilder = new StringBuilder();
             for (int i = 0; i < temp.Length; i++)
             {
                 string t = temp[i].ToString();
                 string k = HttpUtility.UrlEncode(t, encoding);
                 if (t == k)
                 {
                     stringBuilder.Append(t);
                 }
                 else
                 {
                     stringBuilder.Append(k.ToUpper());
                 }
             }
             return stringBuilder.ToString();
         }
     }
  }
  ```
- SignUtil.cs
  ```
  using System;
  using System.Text;
  using System.IO;
  using System.Security.Cryptography;
  namespace GameServiceDemo
  {
      public sealed class SignUtil
      {
          /// <summary>
          /// Signature
          /// </summary>
          /// <param name="content">Content to be signed</param>
          /// <param name="privateKey">Private key</param>
          /// <returns></returns>
          public static string sign(string content, string privateKey)
          {
              byte[] Data = Encoding.UTF8.GetBytes(content);
              RSACryptoServiceProvider rsa = DecodePemPrivateKey(privateKey);
              SHA256 sh = new SHA256CryptoServiceProvider();
              byte[] signData = rsa.SignData(Data, sh);
              return Convert.ToBase64String(signData);
          }
          /// <summary>
          /// Verify signature
          /// </summary>
          /// <param name="content">Content to be verified</param>
          /// <param name="signedString">Signature result</param>
          /// <param name="publicKey">Public key</param>
          /// <returns></returns>
          public static bool verify(string content, string signedString, string publicKey)
          {
              bool result = false;
              byte[] Data = Encoding.UTF8.GetBytes(content);
              byte[] data = Convert.FromBase64String(signedString);
              RSAParameters paraPub = ConvertFromPublicKey(publicKey);
              RSACryptoServiceProvider rsaPub = new RSACryptoServiceProvider();
              rsaPub.ImportParameters(paraPub);
              SHA256 sh = new SHA256CryptoServiceProvider();
              result = rsaPub.VerifyData(Data, sh, data);
              return result;
          }
          private static string decrypt(byte[] data, string privateKey)
          {
              string result = "";
              RSACryptoServiceProvider rsa = DecodePemPrivateKey(privateKey);
              SHA256 sh = new SHA256CryptoServiceProvider();
              byte[] source = rsa.Decrypt(data, false);
              Encoding utf8 = Encoding.UTF8;
              char[] asciiChars = new char[utf8.GetCharCount(source, 0, source.Length)];
              utf8.GetChars(source, 0, source.Length, asciiChars, 0);
              result = new string(asciiChars);
              //result = ASCIIEncoding.ASCII.GetString(source);
              return result;
          }
          private static string decryptData(string resData, string privateKey)
          {
              byte[] DataToDecrypt = Convert.FromBase64String(resData);
              string result = "";
              for (int j = 0; j < DataToDecrypt.Length / 128; j++)
              {
                  byte[] buf = new byte[128];
                  for (int i = 0; i < 128; i++)
                  {
                      buf[i] = DataToDecrypt[i + 128 * j];
                  }
                  result += decrypt(buf, privateKey);
              }
              return result;
          }
          /// <summary>
          /// Parse the private key of the PEM file generated by JAVA
          /// </summary>
          /// <param name="pemstr"></param>
          /// <returns></returns>
          private static RSACryptoServiceProvider DecodePemPrivateKey(String pemstr)
          {
              byte[] pkcs8privatekey;
              pkcs8privatekey = Convert.FromBase64String(pemstr);
              if (pkcs8privatekey != null)
              {
                  RSACryptoServiceProvider rsa = DecodePrivateKeyInfo(pkcs8privatekey);
                  return rsa;
              }
              else
                  return null;
          }
          private static RSACryptoServiceProvider DecodePrivateKeyInfo(byte[] pkcs8)
          {
              byte[] SeqOID = { 0x30, 0x0D, 0x06, 0x09, 0x2A, 0x86, 0x48, 0x86, 0xF7, 0x0D, 0x01, 0x01, 0x01, 0x05, 0x00 };
              byte[] seq = new byte[15];
              MemoryStream mem = new MemoryStream(pkcs8);
              int lenstream = (int)mem.Length;
              BinaryReader binr = new BinaryReader(mem);    //wrap Memory Stream with BinaryReader for easy reading
              byte bt = 0;
              ushort twobytes = 0;
              try
              {
                  twobytes = binr.ReadUInt16();
                  if (twobytes == 0x8130) //data read as little endian order (actual data order for Sequence is 30 81)
                  binr.ReadByte();    //advance 1 byte
                  else if (twobytes == 0x8230)
                      binr.ReadInt16();   //advance 2 bytes
                  else
                      return null;
                  bt = binr.ReadByte();
                  if (bt != 0x02)
                      return null;
                  twobytes = binr.ReadUInt16();
                  if (twobytes != 0x0001)
                      return null;
                  seq = binr.ReadBytes(15);       //read the Sequence OID
                  if (!CompareBytearrays(seq, SeqOID))    //make sure Sequence for OID is correct
                      return null;
                  bt = binr.ReadByte();
                  if (bt != 0x04) //expect an Octet string
                      return null;
                  bt = binr.ReadByte();       //read next byte, or next 2 bytes is  0x81 or 0x82; otherwise bt is the byte count
                  if (bt == 0x81)
                      binr.ReadByte();
                  else
                  if (bt == 0x82)
                      binr.ReadUInt16();
                  //------ at this stage, the remaining sequence should be the RSA private key
                  byte[] rsaprivkey = binr.ReadBytes((int)(lenstream - mem.Position));
                  RSACryptoServiceProvider rsacsp = DecodeRSAPrivateKey(rsaprivkey);
                  return rsacsp;
              }
              catch (Exception)
              {
                  return null;
              }
              finally { binr.Close(); }
          }
          private static bool CompareBytearrays(byte[] a, byte[] b)
          {
              if (a.Length != b.Length)
                  return false;
              int i = 0;
              foreach (byte c in a)
              {
                  if (c != b[i])
                      return false;
                  i++;
              }
              return true;
          }
          private static RSACryptoServiceProvider DecodeRSAPrivateKey(byte[] privkey)
          {
              byte[] MODULUS, E, D, P, Q, DP, DQ, IQ;
              // ---------  Set up stream to decode the asn.1 encoded RSA private key  ------
              MemoryStream mem = new MemoryStream(privkey);
              BinaryReader binr = new BinaryReader(mem);    //wrap Memory Stream with BinaryReader for easy reading
              byte bt = 0;
              ushort twobytes = 0;
              int elems = 0;
              try
              {
                  twobytes = binr.ReadUInt16();
                  if (twobytes == 0x8130) //data read as little endian order (actual data order for Sequence is 30 81)
                      binr.ReadByte();    //advance 1 byte
                  else if (twobytes == 0x8230)
                      binr.ReadInt16();   //advance 2 bytes
                  else
                     return null;
                  twobytes = binr.ReadUInt16();
                  if (twobytes != 0x0102) //version number
                      return null;
                  bt = binr.ReadByte();
                  if (bt != 0x00)
                      return null;
                  //------  all private key components are Integer sequences ----
                  elems = GetIntegerSize(binr);
                  MODULUS = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  E = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  D = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  P = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  Q = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  DP = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                 DQ = binr.ReadBytes(elems);
                  elems = GetIntegerSize(binr);
                  IQ = binr.ReadBytes(elems);
                  // ------- create RSACryptoServiceProvider instance and initialize with public key -----
                  RSACryptoServiceProvider RSA = new RSACryptoServiceProvider();
                  RSAParameters RSAparams = new RSAParameters();
                  RSAparams.Modulus = MODULUS;
                  RSAparams.Exponent = E;
                  RSAparams.D = D;
                  RSAparams.P = P;
                  RSAparams.Q = Q;
                  RSAparams.DP = DP;
                  RSAparams.DQ = DQ;
                  RSAparams.InverseQ = IQ;
                 RSA.ImportParameters(RSAparams);
                  return RSA;
              }
              catch (Exception)
              {
                  return null;
              }
              finally { binr.Close(); }
          }
          private static int GetIntegerSize(BinaryReader binr)
          {
              byte bt = 0;
              byte lowbyte = 0x00;
              byte highbyte = 0x00;
              int count = 0;
              bt = binr.ReadByte();
              if (bt != 0x02)     //expect integer
                  return 0;
              bt = binr.ReadByte();
              if (bt == 0x81)
                  count = binr.ReadByte();    // data size in next byte
              else
              if (bt == 0x82)
              {
                  highbyte = binr.ReadByte(); // data size in next 2 bytes
                  lowbyte = binr.ReadByte();
                  byte[] modint = { lowbyte, highbyte, 0x00, 0x00 };
                  count = BitConverter.ToInt32(modint, 0);
              }
             else
             {
                 count = bt;     // we already have the data size
             }
             while (binr.ReadByte() == 0x00)
             {   //remove high order zeros in data
                 count -= 1;
             }
             binr.BaseStream.Seek(-1, SeekOrigin.Current);       //last ReadByte wasn't a removed zero, so back up a byte
             return count;
         }
          #region Parse the PEM file generated by .net
         private static RSAParameters ConvertFromPublicKey(string pemFileConent)
         {
             byte[] keyData = Convert.FromBase64String(pemFileConent);
             if (keyData.Length < 162)
             {
                 throw new ArgumentException("pem file content is incorrect.");
             }
             byte[] pemModulus = new byte[128];
             byte[] pemPublicExponent = new byte[3];
             Array.Copy(keyData, 29, pemModulus, 0, 128);
             Array.Copy(keyData, 159, pemPublicExponent, 0, 3);
             RSAParameters para = new RSAParameters();
             para.Modulus = pemModulus;
             para.Exponent = pemPublicExponent;
             return para;
         }
         private static RSAParameters ConvertFromPrivateKey(string pemFileConent)
         {
             byte[] keyData = Convert.FromBase64String(pemFileConent);
             if (keyData.Length < 609)
             {
                 throw new ArgumentException("pem file content is incorrect.");
             }
             int index = 11;
             byte[] pemModulus = new byte[128];
             Array.Copy(keyData, index, pemModulus, 0, 128);
             index += 128;
             index += 2;//141
             byte[] pemPublicExponent = new byte[3];
             Array.Copy(keyData, index, pemPublicExponent, 0, 3);
             index += 3;
             index += 4;//148
             byte[] pemPrivateExponent = new byte[128];
             Array.Copy(keyData, index, pemPrivateExponent, 0, 128);
             index += 128;
             index += ((int)keyData[index + 1] == 64 ? 2 : 3);//279
             byte[] pemPrime1 = new byte[64];
             Array.Copy(keyData, index, pemPrime1, 0, 64);
             index += 64;
             index += ((int)keyData[index + 1] == 64 ? 2 : 3);//346
             byte[] pemPrime2 = new byte[64];
             Array.Copy(keyData, index, pemPrime2, 0, 64);
             index += 64;
             index += ((int)keyData[index + 1] == 64 ? 2 : 3);//412/413
             byte[] pemExponent1 = new byte[64];
             Array.Copy(keyData, index, pemExponent1, 0, 64);
             index += 64;
             index += ((int)keyData[index + 1] == 64 ? 2 : 3);//479/480
             byte[] pemExponent2 = new byte[64];
             Array.Copy(keyData, index, pemExponent2, 0, 64);
             index += 64;
             index += ((int)keyData[index + 1] == 64 ? 2 : 3);//545/546
             byte[] pemCoefficient = new byte[64];
             Array.Copy(keyData, index, pemCoefficient, 0, 64);
             RSAParameters para = new RSAParameters();
             para.Modulus = pemModulus;
             para.Exponent = pemPublicExponent;
             para.D = pemPrivateExponent;
             para.P = pemPrime1;
             para.Q = pemPrime2;
             para.DP = pemExponent1;
             para.DQ = pemExponent2;
             para.InverseQ = pemCoefficient;
             return para;
         }
     #endregion
     }
  }
  ```

#### Python

- GameLoginVerify.py
  ```
  from base64 import b64decode, b64encode
  from Crypto.Hash import SHA, SHA256
  from Crypto.Signature import PKCS1_v1_5
  from Crypto.PublicKey import RSA
  import urllib
  import requests as req
  # 游戏私钥
  PRIVATE_KEY = "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC7Of+k72nxF2cfMZHA9hOf8fq8QYnvhvhf3sFwILGMwXDNsbXz6QlVN9wxgYK/R+2RPTkj5qR0ERg92Sv6TyzpQUqU18toncNrlCts8pSDOGRccTWPzhlE9wcSAyKuMATzWlIT62yf6H/MR4YrWWkFKgi9v3YGeM28DyfTOA0pqp8hnGJc84SQs5ZxWFbtCQ3GKf5U4jMTedAnwdQRLHmK73Xz7csaxNUv5MMiH4GZ+56ELatLyyIaHntEzKLmsaOOqWbKdjjpKQuoKFZMH0hp2c84Boz/TUtQuDk6A2rE6zSPDDsCbd1K6nVFsXRv4XxtDljTh0eDigp3ah8hGOUVAgMBAAECggEAEpyyaEAQpRHxg21XEvqjeswAZAST5MbjHAy16CKn49k7EIexEd1Bu0IBVr6MM92/pSeT7Zi5Eny8jzFuqMSEL2/5LRDCvNSqH6CsLHl1ABJ0D6iFbZVMd8mi30yGfxBw/YwmCqrlsoPXaIRXtyl9QjEqi0pkPkJ2GVLcX6f7zv9mV1fxDtKt6/CIb4JzHSlx79qrdophqTK1DS5rvwN6KDBCx/j/LQRxIiZVRDIYk/thuzCh3qInA0HG+Aj6s2Y8NkTVpkRkrm8zwxa/6WiHw+L/VLqo5Avc9rqA0XfCtgtf0P7aTq+VVFAcccbHJaMSs+uHGXODTgChZQmSC49s4QKBgQD3H/Hky9d8El1CWYlfCCNjD8Vc9Qpognn/+Ok6CngKh5HCtPZYG09sZchdxPRqEJLm/zWUfzI6NQn0bmOv4eK13ZdSHmAhR51Q7X8BHaEcK3ff1gnn5fQnodfYusRuQSaQjjK9KHrQWE/iIBtNrLW0CqzzD30MtQwtPGzIVN4rnQKBgQDB81oUTsCbMVewZI3VctgbRyDL6+SDvGeUJW+wkFe7iBWi4/h3C2tD/LQD0MvQIvipbgHU5JDTP9uAmOCwNEck1y8VN+R3UYxFlR2afWrBOtr9vF0CMqnFKG7+ER8muVyYg9RK+91H+KNErmY3P+GfKkyIHAjJEdgRRMZxMrqR2QKBgGrvaNXvmxw2OiLG6dm0hNON9IJoCov0weQRCqMx+oXb6igN9HdlwfWPCagB3R20dEz+7GmIrOxhHSCnT/3AykCWVa+UM1bTTXDChG2wK5IsASBb10eAyykHMIa5Mtze1lhBIBWYWaSkQlUAPbBb5vi0kehPsHX6Nf2xIwWBK+5FAoGBAJ1Fjxr+jTKLPXcc4uJd4R2lfNO/Misc4MUB4mLDeVDpVdojkDxANzgHN5YMfukFIqyJNtUCjumuU3kg/roDellGYLiM/SdAKkXWWA4Je0K7Tg8I6ka4/G+SjQZare8ByjMmW0R+nf4ZgZNU9DADDhq5+xs32Gvrm1DNezkZkK5pAoGBAPNlwiQII4c4+KhxiZ9RoOURK5r0ye22szlAYjLy/epOf/yf50+376TvA+wDM/xeliYRjZZ6s2Cy3r0LsoL4j/JMu7EzHHeuoUpNSOvvO/6FiUBCF4/W9YPp2iou8QjVZNCPcWILwTTKAiFrA4RFjJAfqugvFML4geSWNaZVmKm2"
  # 客户端游戏Login接口返回的gameAuthSign
  playerSSign ="LQXFaHpEHEk5qsvzzCr9g1k/M/LNTf/HTrH0NVl34d7cF3sSPzLtbUujNS0Z+ZGPOpa2KusCM5EOMOx48imli3vQ7aS/ZVsdfnloItRg7RYOT/aM6mXABGDbiu3ulAiY5erTx2SUXsReaAeQMb6utRjTuaLKFMpNRDvX0PJUX9JKPsgr88OZJXAFrKNfyMOHr9dJg/aEpkh6s5hrbAU0GlHaSTeb8LiDL85GuIOIo7M5N6w3W2d+XIAytD43FDzkgczWX3obXCWad5sqLbM0Yjq7/lonAOlD5hsH7ZmmSEVCBBvhl60f5V5YGdoMxPxpv9UfTxySyMqDWfscO1oE8g=="
  # CPsign 签名方法
  def signature(message, PRIVATE_KEY):
  message = message.encode('utf-8')
  key = RSA.importKey(b64decode(PRIVATE_KEY))
  h = SHA256.new(message)
  signer = PKCS1_v1_5.new(key)
  signature = signer.sign(h)
  return urllib.parse.quote(b64encode(signature),safe='')
  # 签名拼接方法
  def params_to_str(params):
  return '&'.join([str(key) + '=' + urllib.parse.quote(str(value), safe='') for key, value in sorted(params.items())])
   # 数据字典，根据实际应用获取的替换
  params = {
          'appId': '100841169',
          'cpId': '890065200000000017',
          'method': 'external.hms.gs.checkPlayerSign',
          'playerId': '1511320000006307',
          'playerLevel': '1',
          'playerSSign':playerSSign,
          'ts': "1559651165374"
          }
  if __name__ == '__main__':
  # 把需要签名的参数进行拼接
  all_info = params_to_str(params)
  #签名生成cpsign，且放入到字典中
  params['cpSign'] = urllib.parse.unquote(signature(all_info, PRIVATE_KEY))
  final_info = all_info + '&cpSign=' + str(params['cpSign'])
  # params['cpSign'] = signature(params_to_str(params), PRIVATE_KEY)
  # 提交请求
  res = req.post('https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi', verify=False, data=params)
  # ------------响应数据打印----------------------
  print ('\nurl= https://jos-open-api.cloud.huawei.com/gameservice/api/gbClientApi')
  print ('\nbefore_sign:\n' + all_info)
  print ('\nafter_sign:\n' + final_info)
  print ('\nplayerSSign:\n' +params["playerSSign"])
  print ('\ncpSign:\n' +params["cpSign"])
  print ('\nres:\n' + res.text)
  ```
