---
title: "Notification Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events
fileName: account-notification-events
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit"
updated: "2026-12-02 11:48:22"
---
# Notification Events

#### Overview

Account Kit provides multiple notification events, which help your app detect changes in the HUAWEI ID status, device's youth mode status, and user information. The event types are listed in the table below.

| Event | Category | Description |
| --- | --- | --- |
| HUAWEI ID sign-in/sign-out event | App–side event | When running in the foreground, the app can subscribe to the system's common events to detect the sign-in/sign-out status of the HUAWEI ID in real time. |
| Device's youth mode enable/disable event | App–side event | When running in the foreground, the app can subscribe to the system's common events to detect the enable/disable event of the device's youth mode in real time. |
| User information change event | Server-side event | The Account Kit server sends notifications to the app server regarding major user and HUAWEI ID information updates, such as authorization revocation, HUAWEI ID deletion, or mobile number changes. |

#### HUAWEI ID Sign-in/Sign-out Event

#### Use Cases

When running in the foreground, the app can subscribe to HUAWEI ID sign-in and sign-out events provided by Account Kit to detect the HUAWEI ID sign-in status and handle user sign-in/sign-out logic. The app can also call [getHuaweiIDState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#gethuaweiidstate) to query the HUAWEI ID sign-in status in real time.

#### Event Description

The table below lists the events for HUAWEI ID sign-in and sign-out on the device.

| Event | Description |
| --- | --- |
| [COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGIN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions#common_event_distributed_account_login) | A distributed account has signed in successfully. This event is also sent when a HUAWEI ID signs in successfully. |
| [COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGOUT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions#common_event_distributed_account_logout) | A distributed account has signed out successfully. This event is also sent when a HUAWEI ID signs out successfully. |

#### Prerequisites

Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). No additional scope or permission needs to be requested for the scenario described in this topic.

#### Development Procedure

1. Import the [commonEventManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager) module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Create a subscriber and process the subscription result.
  ```
  // Subscriber information.
  const subscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
    events: [commonEventManager.Support.COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGIN,
      commonEventManager.Support.COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGOUT]
  };
  
  // Define the subscriber. If you use await to rewrite the createSubscriber method, you need to define this variable globally (outside the struct).
  let subscriber: commonEventManager.CommonEventSubscriber | null = null;
  // Create a subscriber.
  commonEventManager.createSubscriber(subscribeInfo)
    .then((commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
      subscriber = commonEventSubscriber;
      // Subscribe to common events.
      commonEventManager.subscribe(subscriber,
        (error: BusinessError, data: commonEventManager.CommonEventData) => {
          if (error) {
            hilog.error(0x0000, 'testTag',
              `Failed to subscribe, code is ${error.code}, message is ${error.message}`);
          } else {
            hilog.info(0x0000, 'testTag', 'Succeeded in subscribing.');
            if (data.event === commonEventManager.Support.COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGIN) {
              // Subscribe to the HUAWEI ID sign-in event.
            }
            if (data.event === commonEventManager.Support.COMMON_EVENT_DISTRIBUTED_ACCOUNT_LOGOUT) {
              // Subscribe to the HUAWEI ID sign-out event.
            }
          }
        });
    })
    .catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', `Failed to createSubscriber. Code: ${err.code}, message: ${err.message}`);
    });
  ```

#### Device's Youth Mode Enable/Disable Events

#### Use Cases

When running in the foreground, the app can subscribe to the device's youth mode common events provided by Account Kit to detect whether the device's youth mode is enabled or disabled and provide age-appropriate content accordingly.

#### Event Description

The table below lists events sent when the device's youth mode is enabled or disabled.

| Event Name | Value | Description |
| --- | --- | --- |
| [COMMON_EVENT_MINORSMODE_ON](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions#common_event_minorsmode_on12) | usual.event.MINORSMODE_ON | The device's youth mode is enabled. |
| [COMMON_EVENT_MINORSMODE_OFF](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions#common_event_minorsmode_off12) | usual.event.MINORSMODE_OFF | The device's youth mode is disabled. |

When the device's youth mode is manually enabled (enabling the device's youth mode from the control panel is not supported on PCs/2-in-1 devices), the device sends a youth mode enable event.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [commonEventManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager) module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Create a subscriber to subscribe to the event that the device's youth mode is enabled or disabled. It is recommended that this method be called in the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of an app ability.
  ```
  // Subscriber information.
  const subscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
    events: [commonEventManager.Support.COMMON_EVENT_MINORSMODE_ON,
      commonEventManager.Support.COMMON_EVENT_MINORSMODE_OFF]
  };
  
  // Define the subscriber. If you use await to rewrite the createSubscriber method, you need to define this variable globally (outside the struct).
  let subscriber: commonEventManager.CommonEventSubscriber | null = null;
  // Create a subscriber.
  commonEventManager.createSubscriber(subscribeInfo)
    .then((commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
      // The obtained commonEventSubscriber object needs to be temporarily stored for subsequent event callback. Do not use it directly. Otherwise, the event callback does not take effect.
      subscriber = commonEventSubscriber;
      // Subscribe to common events.
      commonEventManager.subscribe(subscriber,
        (error: BusinessError, data: commonEventManager.CommonEventData) => {
          if (error) {
            dealCommonEventAllError(error);
            return;
          }
          if (data.event === commonEventManager.Support.COMMON_EVENT_MINORSMODE_ON) {
            // After receiving the event indicating that the device's youth mode is enabled, your app obtains the age group and shows age-appropriate content accordingly. Meanwhile, if your app has cached the device's youth mode status and age group, update the cache.
            return;
          }
          if (data.event === commonEventManager.Support.COMMON_EVENT_MINORSMODE_OFF) {
            // When the device's youth mode disable event is received, disable the app's youth mode, refresh the displayed content to remove age restrictions, and update the cached device's youth mode status if your app caches it.
          }
        });
    })
    .catch((error: BusinessError) => {
      dealCommonEventAllError(error);
    });
  ```
  ```
  function dealCommonEventAllError(error: BusinessError): void {
    hilog.error(0x0000, 'testTag', `Failed to subscribe. Code: ${error.code}, message: ${error.message}`);
  }
  ```

#### User Information Change Event

#### Use Cases

By subscribing to user information changes, your app can receive important updates about users and their accounts. When there are changes to a user or their account information, the Account Kit server sends a notification to the app server, and the app server can respond accordingly.

#### Event Description

| Message Name | Event Type | Event Description |
| --- | --- | --- |
| tokens-revoked | https://schemas.openid.net/secevent/oauth/event-type/tokens-revoked | A user revokes authorization on an app. |
| account-purged | https://schemas.openid.net/secevent/risc/event-type/account-purged | A user deregisters a HUAWEI ID. |
| phone-modified | https://schemas.openid.net/secevent/oauth/event-type/phone-modified | A user changes their authorized mobile number. |

#### Subscribing to User Information Changes

The subscription procedure is as follows:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and select **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/FDOHQCDzQmuy8xfn5gMi7g/en-us_image_0000002828550171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=62A3D94E6A4967389348E3EDCC31A76660131AF1DFD11536296BF7BD270CAA8E)
2. Select a project from the project list.
3. Go to **Project settings** > **Manage open capabilities**, and click **Manage** next to **RISC**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/-xTJMzDhQmij8n-nDlx_eQ/en-us_image_0000002828670101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B6988252811E861A72A30347E3767244EFE550D6CAD3F47CF7B0221C34AB8A9)
4. Click **Enable**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/bEITaQkWSd6R9uedYv5Abg/en-us_image_0000002800270210.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DDFC3B631CF231C937F2313DDA6FE5FDC376B65644CD2D90E838079E9C1150C)
5. Click **Subscribe to notification**. In the dialog box that is displayed, configure the callback URL and subscription scope, and click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/z5sfwsupQjGUasGqVKnoUQ/en-us_image_0000002800110278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E768D493C302F8F80BDDAB40C30FED026053E2B9E534E1B6EBD6FF9BD4EF5DB0)
  Callback URL: address that receives notifications upon user information changes.
  Subscription scope: user information change events to be subscribed to. For details, please refer to [Event Description](#event-description-2).

#### Processing Notifications

The Account Kit server sends a message to your app server. After receiving the message, your app server performs signature verification on the token in the message header to ensure that the message is complete and valid. Then, your app server parses the message to obtain the user information change event details. To do so, perform the following steps:

1. **Perform signature verification on the token in the message header.**
  Use any JWT library (for example, [jwt.io](https://jwt.io/introduction/)) to decode and verify the signature.
  No matter which library is used, you must perform the following operations:
  1. Call the https://risc.cloud.huawei.com/v1beta/public/risc/.well-known/risc-configuration API to obtain the issuer ID (issuer) and signature key certificate URI (jwks_uri).
  2. Use the JWT library, which you have added as a dependency, to parse the access token in the message header and obtain the key ID of the signature.
  3. Use the key ID to obtain the public key of the JWT signature from the signature key certificate URI.
  4. Verify that the value of aud in the JWT signature is the same as the client ID provided in Subscribing to User Information Changes.
  5. Verify that the issuer in the JWT signature is the same as the value of issuer previously obtained.
  Check the following sample code to learn more about the signature verification logic:
  Maven Dependency Configurations
  ```
  <dependencies>
     <dependency>
        <groupId>com.github.ben-manes.caffeine</groupId>
        <artifactId>caffeine</artifactId>
        <version>2.9.3</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>   
        <groupId>com.auth0</groupId> 
        <artifactId>jwks-rsa</artifactId>
        <version>0.21.2</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>io.jsonwebtoken</groupId>
        <artifactId>jjwt-impl</artifactId>
        <version>0.11.5</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>io.jsonwebtoken</groupId>
        <artifactId>jjwt-jackson</artifactId>
        <version>0.11.5</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>com.alibaba.fastjson2</groupId>
        <artifactId>fastjson2</artifactId>
        <version>2.0.51</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>org.apache.httpcomponents</groupId>
        <artifactId>httpclient</artifactId>
        <version>4.5.6</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>org.projectlombok</groupId>
        <artifactId>lombok</artifactId>
        <version>1.18.26</version> <!--Use the version required by your project.-->
     </dependency>
     <dependency>
        <groupId>ch.qos.logback</groupId>
        <artifactId>logback-classic</artifactId>
        <version>1.2.11</version> <!--Use the version required by your project.-->
     </dependency>
  </dependencies>
  ```
  Java Sample Code for Signature Verification
  ```
  import com.alibaba.fastjson2.JSON;
  import com.alibaba.fastjson2.JSONObject;
  import com.auth0.jwk.JwkProvider;
  import com.auth0.jwk.UrlJwkProvider;
  import com.github.benmanes.caffeine.cache.CacheLoader;
  import com.github.benmanes.caffeine.cache.Caffeine;
  import com.github.benmanes.caffeine.cache.LoadingCache;
  import io.jsonwebtoken.Claims;
  import io.jsonwebtoken.IncorrectClaimException;
  import io.jsonwebtoken.JwsHeader;
  import io.jsonwebtoken.Jwt;
  import io.jsonwebtoken.JwtParser;
  import io.jsonwebtoken.Jwts;
  import io.jsonwebtoken.SigningKeyResolver;
  import io.jsonwebtoken.security.SignatureException;
  import lombok.Data;
  import lombok.extern.slf4j.Slf4j;
  import org.apache.http.HttpEntity;
  import org.apache.http.HttpStatus;
  import org.apache.http.client.config.RequestConfig;
  import org.apache.http.client.methods.CloseableHttpResponse;
  import org.apache.http.client.methods.HttpGet;
  import org.apache.http.config.Registry;
  import org.apache.http.config.RegistryBuilder;
  import org.apache.http.conn.socket.ConnectionSocketFactory;
  import org.apache.http.conn.socket.PlainConnectionSocketFactory;
  import org.apache.http.conn.ssl.SSLConnectionSocketFactory;
  import org.apache.http.impl.client.CloseableHttpClient;
  import org.apache.http.impl.client.HttpClients;
  import org.apache.http.impl.conn.PoolingHttpClientConnectionManager;
  import org.apache.http.util.EntityUtils;
  import org.checkerframework.checker.nullness.qual.NonNull;
  import org.checkerframework.checker.nullness.qual.Nullable;
  import javax.net.ssl.SSLContext;
  import javax.net.ssl.TrustManagerFactory;
  import java.io.IOException;
  import java.net.URL;
  import java.security.Key;
  import java.security.KeyManagementException;
  import java.security.KeyStore;
  import java.security.KeyStoreException;
  import java.security.NoSuchAlgorithmException;
  import java.security.PublicKey;
  import java.util.Objects;
  import java.util.concurrent.TimeUnit;
  
  /**
   * Subscribe to and process user information changes.
   */
  @Slf4j
  public class RiscDemo {
      /**
       * Public configuration URL.
       */
      private static final String PUBLIC_CONFIGURATION_URL = "https://risc.cloud.huawei.com/v1beta/public/risc/.well-known/risc-configuration";
  
      /**
       * Public configuration cache.
       */
      private final LoadingCache<String, PublicConfiguration> publicConfigurationCache = Caffeine.newBuilder()
              .expireAfterWrite(1, TimeUnit.DAYS)
              .build(key -> {
                  HttpGet request = new HttpGet(PUBLIC_CONFIGURATION_URL);
                  try (CloseableHttpResponse response = getClient().execute(request)) {
                      HttpEntity responseEntity = response.getEntity();
                      String ret = responseEntity != null ? EntityUtils.toString(responseEntity) : null;
                      EntityUtils.consume(responseEntity);
                      int statusCode = response.getStatusLine().getStatusCode();
                      // If the HTTP status code is not 200, an exception is thrown.
                      if (statusCode != HttpStatus.SC_OK) {
                          throw new IOException("call failed! http status code: " + statusCode + ", response data: " + ret);
                      }
                      JSONObject configJson = (JSONObject) JSON.parse(ret);
                      if (configJson == null) {
                          throw new IllegalArgumentException("response param error! http status code: " + statusCode + ", response data: " + ret);
                      }
                      String issuer = configJson.getString("issuer");
                      String jwksUri = configJson.getString("jwks_uri");
                      if (Objects.isNull(issuer) || Objects.isNull(jwksUri)) {
                          throw new IllegalArgumentException("response param error! http status code: " + statusCode + ", response data: " + ret);
                      }
                      PublicConfiguration publicConfiguration = new PublicConfiguration();
                      publicConfiguration.setIssuer(issuer);
                      publicConfiguration.setJwksUri(jwksUri);
                      return publicConfiguration;
                  }
              });
  
      /**
       * Public key cache.
       */
      private final LoadingCache<String, PublicKey> publicKeyCache = Caffeine.newBuilder()
              .expireAfterWrite(1, TimeUnit.DAYS)
              .build(new CacheLoader<String, PublicKey>() {
                  @Override
                  public @Nullable PublicKey load(@NonNull String key) throws Exception {
                      PublicConfiguration publicConfiguration = getPublicConfiguration();
                      JwkProvider huaweiCerts = new UrlJwkProvider(new URL(publicConfiguration.getJwksUri()), null, null);
                      return huaweiCerts.get(key).getPublicKey();
                  }
              });
  
      /**
       * Entry point of the debugging method.
       * @param args Input parameters of the main method.
       */
      public static void main(String[] args) {
          // <token> in Authorization: Bearer <token> of the request header.
          String token = "<token>";
          // Client ID
          String clientId = "<Client ID>";
          Jwt<?, ?> jwt = new RiscDemo().validateSecurityEventToken(token, clientId);
          if (Objects.isNull(jwt)) {
              // Signature verification failed.
              log.error("verify sign failed");
          } else {
              // Signature verification succeeded.
              log.info("verify sign success");
          }
      }
  
      /**
       * Perform signature verification on the token in the Authorization header field.
       *
       * @param token    <token> from Authorization: Bearer <token> in the message header.
       * @param clientId clientId
       * @return If null is returned, the verification fails. Otherwise, the verification is successful.
       */
      public Jwt<?, ?> validateSecurityEventToken(String token, String clientId) {
          try {
              // Value of issuer in the public configuration.
              String issuer = getPublicConfiguration().getIssuer();
              SigningKeyResolver signingKeyResolver = new SigningKeyResolver() {
                  private PublicKey getPublicKey(JwsHeader<?> jwsHeader) {
                      try {
                          return publicKeyCache.get(jwsHeader.getKeyId());
                      } catch (Exception e) {
                          throw new RuntimeException(e);
                      }
                  }
                  @Override
                  public Key resolveSigningKey(JwsHeader jwsHeader, Claims claims) {
                      return getPublicKey(jwsHeader);
                  }
                  @Override
                  public Key resolveSigningKey(JwsHeader jwsHeader, String s) {
                      return getPublicKey(jwsHeader);
                  }
              };
              // Verify and parse the message content.
              JwtParser parser = Jwts.parserBuilder()
                      .requireIssuer(issuer)
                      .requireAudience(clientId)
                      .setAllowedClockSkewSeconds(60)
                      .setSigningKeyResolver(signingKeyResolver)
                      .build();
              return parser.parse(token);
          } catch (IncorrectClaimException e) {
              // The claim of the message is invalid. Handle the exception (for example, recording logs).
              log.error("claim invalid", e);
          } catch (SignatureException e) {
              // Failed to verify the signature. Handle the exception (for example, recording logs).
              log.error("verify signature failed", e);
          } catch (Exception e) {
              // For other exceptions, handle them according to your own service needs.
              log.error("valid event token failed", e);
          }
          return null;
      }
  
      private PublicConfiguration getPublicConfiguration() {
          PublicConfiguration publicConfiguration = this.publicConfigurationCache.get("DEFAULT");
          if (publicConfiguration == null) {
              throw new IllegalArgumentException("public configuration get failed!");
          }
          return publicConfiguration;
      }
  
      private static CloseableHttpClient getClient() {
          PoolingHttpClientConnectionManager connectionManager = buildConnectionManager(
                  new String[] {"TLSv1.2"}, new String[] {
                          "TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384", "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256",
                          "TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384", "TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256"
                  });
          connectionManager.setMaxTotal(400);
          connectionManager.setDefaultMaxPerRoute(400);
          RequestConfig config = RequestConfig.custom()
                  .setConnectionRequestTimeout(100)
                  .setRedirectsEnabled(false)
                  .build();
          return HttpClients.custom()
                  .useSystemProperties()
                  .setConnectionManager(connectionManager)
                  .setDefaultRequestConfig(config)
                  .build();
      }
  
      private static PoolingHttpClientConnectionManager buildConnectionManager(String[] supportedProtocols,
                                                                               String[] supportedCipherSuites) {
          PoolingHttpClientConnectionManager connectionManager = null;
          try {
              SSLContext sc = SSLContext.getInstance("TLSv1.2");
              TrustManagerFactory tmf = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
              tmf.init((KeyStore) null);
              sc.init(null, tmf.getTrustManagers(), null);
              SSLConnectionSocketFactory sslsf = new SSLConnectionSocketFactory(sc, supportedProtocols,
                      supportedCipherSuites, SSLConnectionSocketFactory.getDefaultHostnameVerifier());
              Registry<ConnectionSocketFactory> registry = RegistryBuilder.<ConnectionSocketFactory>create()
                      .register("http", new PlainConnectionSocketFactory())
                      .register("https", sslsf)
                      .build();
              connectionManager = new PoolingHttpClientConnectionManager(registry);
          } catch (NoSuchAlgorithmException | KeyStoreException | KeyManagementException e) {
              log.error("build connect manager failed", e);
          }
          return connectionManager;
      }
  
      @Data
      static class PublicConfiguration {
          private String issuer;
          private String jwksUri;
      }
  }
  ```
2. **Process the message body.**
  - **Message body in JSON object format**
    Message example: A user deregisters a HUAWEI ID.
    ```
    {
      "iss": "id.cloud.huawei.com",
      "aud": "<Client ID>",
      "iat": 1727619834,
      "jti": "6672ed7d5c5e4c3c92f343ecac40f326",
      "events": {
        "https://schemas.openid.net/secevent/risc/event-type/account-purged": {
          "subject": {
            "extra": "<OpenID of the user who triggers an event>",
            "iss": "id.cloud.huawei.com",
            "sub": "<UnionID of the user who triggers an event>",
            "subject_type": "iss_sub"
          }
        }
      }
    }
    ```
    Message example: A user revokes authorization on an app.
    ```
    {
      "iss": "id.cloud.huawei.com",
      "aud": "<Client ID>",
      "iat": 1750403661,
      "jti": "97af1abdbbcd4f00a6d8b74c9b1bbb56",
      "events": {
        "https://schemas.openid.net/secevent/oauth/event-type/tokens-revoked": {
          "subject": {
            "extra": "<OpenID of the user who triggers an event>",
            "iss": "id.cloud.huawei.com",
            "sub": "<UnionID of the user who triggers an event>",
            "subject_type": "iss_sub"
          },
          "scopes": [
            "phone",
            "userConsent",
            "openid",
            "email"
          ]
        }
      }
    }
    ```
    Message example: A user changes their authorized mobile number.
    ```
    {
      "iss": "id.cloud.huawei.com",
      "aud": "<Client ID>",
      "iat": 1750385669,
      "jti": "c27c197ba5c94081aa32b8dbc52389f3",
      "events": {
        "https://schemas.openid.net/secevent/oauth/event-type/phone-modified": {
          "subject": {
            "extra": "<OpenID of the user who triggers an event>",
            "iss": "id.cloud.huawei.com",
            "sub": "<UnionID of the user who triggers an event>",
            "subject_type": "iss_sub"
          }
        }
      }
    }
    ```
  - **Message body in JSON array format**
    Message example: A user deregisters a HUAWEI ID.
    ```
    [
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750385669,
        "jti": "6672ed7d5c5e4c3c92f343ecac40f326",
        "events": {
          "https://schemas.openid.net/secevent/risc/event-type/account-purged": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            }
          }
        }
      },
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750385669,
        "jti": "6672ed7d5c5e4c3c92f343ecac40f325",
        "events": {
          "https://schemas.openid.net/secevent/risc/event-type/account-purged": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            }
          }
        }
      }
    ]
    ```
    Message example: A user revokes authorization on an app.
    ```
    [
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750403661,
        "jti": "97af1abdbbcd4f00a6d8b74c9b1bbb56",
        "events": {
          "https://schemas.openid.net/secevent/oauth/event-type/tokens-revoked": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            },
            "scopes": [
              "phone",
              "userConsent",
              "openid",
              "email"
            ]
          }
        }
      },
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750403661,
        "jti": "97af1abdbbcd4f00a6d8b74c9b1bbb57",
        "events": {
          "https://schemas.openid.net/secevent/oauth/event-type/tokens-revoked": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            },
            "scopes": [
              "phone",
              "userConsent",
              "openid",
              "email"
            ]
          }
        }
      }
    ]
    ```
    Message example: A user changes their authorized mobile number.
    ```
    [
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750385669,
        "jti": "c27c197ba5c94081aa32b8dbc52389f3",
        "events": {
          "https://schemas.openid.net/secevent/oauth/event-type/phone-modified": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            }
          }
        }
      },
      {
        "iss": "id.cloud.huawei.com",
        "aud": "<Client ID>",
        "iat": 1750385669,
        "jti": "c27c197ba5c94081aa32b8dbc52389f4",
        "events": {
          "https://schemas.openid.net/secevent/oauth/event-type/phone-modified": {
            "subject": {
              "extra": "<OpenID of the user who triggers an event>",
              "iss": "id.cloud.huawei.com",
              "sub": "<UnionID of the user who triggers an event>",
              "subject_type": "iss_sub"
            }
          }
        }
      }
    ]
    ```
  The parameters in the preceding code are described as follows.
  | Parameters | Description |
  | --- | --- |
  | aud | Client ID, which is the same as that provided in [Subscribing to User Information Changes](#subscribing-to-user-information-changes). |
  | iss | Message sender identifier. The value is always **id.cloud.huawei.com**. |
  | iat | UTC timestamp (in seconds) when an event is generated. |
  | jti | Unique random character string, which helps you to identify the redelivered message body. |
  | events | User information change event and its message body. The format is JSON. **key** indicates the user information change event type, and **value** indicates the message body of the event. |
  | subject | Message body of the user information change event. The format is JSON. Here are included fields: - **sub**: UnionID of the user who triggers an event. (The value is unique for each user across all apps of the same developer.) For details about the format, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). - **subject_type**: The value is always **iss_sub**. - **extra**: OpenID of the user who triggers an event. (The value is unique for each user within the same app.) For details about the format, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). - **iss**: Message sender identifier. The value is always **id.cloud.huawei.com**. |
  | scopes | Revoked scopes, in the format of a JSON array. This field is available only when the event type is **https://schemas.openid.net/secevent/oauth/event-type/tokens-revoked**. |
