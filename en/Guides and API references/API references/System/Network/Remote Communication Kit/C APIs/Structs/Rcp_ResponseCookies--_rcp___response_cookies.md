---
title: "Rcp_ResponseCookies"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies
fileName: _rcp___response_cookies
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_ResponseCookies

#### Overview

Response cookies.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [name](#name) | Response cookie name. |
| char * [value](#value) | Response cookie value. |
| char * [domain](#domain) | Response cookie domain attribute. |
| char * [path](#path) | Response cookie path attribute. |
| char * [expires](#expires) | Response cookie expiration attribute. |
| uint64_t [maxAge](#maxage) | Response cookie **maxAge** attribute. |
| bool [secure](#secure) | Response cookie security attribute. The value **true** indicates that the cookie is returned through a secure connection, and the value **false** indicates that the cookie is not returned through a secure connection. |
| bool [httpOnly](#httponly) | Response cookie **httpOnly** attribute. The value **true** indicates that the cookie cannot be accessed through activities such as page scripts, and the value **false** indicates that the cookie can be accessed through activities such as page scripts. |
| char * [sameSite](#samesite) | Response cookie **sameSite** attribute. |
| uint64_t [rawSize](#rawsize) | Original size of the response cookies. |
| char * [originString](#originstring) | Original character string. |
| [Rcp_CookieAttributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_cookieattributes) * [cookieAttributes](#cookieattributes) | All attributes in the response cookies. |
| struct [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) * [next](#next) | Pointer to the next [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) in the data chain. |

#### Struct Member Variable Description

#### cookieAttributes

```
Rcp_CookieAttributes* Rcp_ResponseCookies::cookieAttributes
```

**Description**

All attributes in the response cookies.

#### domain

```
char* Rcp_ResponseCookies::domain
```

**Description**

Response cookie domain attribute.

#### expires

```
char* Rcp_ResponseCookies::expires
```

**Description**

Response cookie expiration attribute.

#### httpOnly

```
bool Rcp_ResponseCookies::httpOnly
```

**Description**

Response cookie **httpOnly** attribute. The value **true** indicates that the cookie cannot be accessed through activities such as page scripts, and the value **false** indicates that the cookie can be accessed through activities such as page scripts.

#### maxAge

```
uint64_t Rcp_ResponseCookies::maxAge
```

**Description**

Response cookie **maxAge** attribute.

#### name

```
char* Rcp_ResponseCookies::name
```

**Description**

Response cookie name.

#### next

```
struct Rcp_ResponseCookies* Rcp_ResponseCookies::next
```

**Description**

Pointer to the next [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) in the data chain.

#### originString

```
char* Rcp_ResponseCookies::originString
```

**Description**

Original character string.

#### path

```
char* Rcp_ResponseCookies::path
```

**Description**

Response cookie path attribute.

#### rawSize

```
uint64_t Rcp_ResponseCookies::rawSize
```

**Description**

Original size of the response cookies.

#### sameSite

```
char* Rcp_ResponseCookies::sameSite
```

**Description**

Response cookie **sameSite** attribute.

#### secure

```
bool Rcp_ResponseCookies::secure
```

**Description**

Response cookie security attribute. The value **true** indicates that the cookie is returned through a secure connection, and the value **false** indicates that the cookie is not returned through a secure connection.

#### value

```
char* Rcp_ResponseCookies::value
```

**Description**

Response cookie value.
