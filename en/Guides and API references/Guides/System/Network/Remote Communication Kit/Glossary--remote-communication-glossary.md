---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-glossary
fileName: remote-communication-glossary
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit"
updated: "2026-12-02 11:52:50"
---
# Glossary

#### C

#### Cache interceptor

A custom interceptor that is used to intervene in the cache processing flow, including preprocessing of cached data and loading logic customization, to precisely meet the differentiated requirements of complex service scenarios on the cache logic.

#### Certificate pinning

This is achieved by comparing the Base64-encoded SHA-256 hash of a certificate's public key, ensuring that only trusted certificates are accepted and enhancing app security.

#### D

#### DNS over HTTPS (DOH)

A technology that uses the encrypted HTTPS protocol to perform DNS resolution, preventing users' DNS resolution requests from being eavesdropped or modified in the original DNS protocol and protecting user privacy.

#### Dynamic DNS rules

A function that can directly return the IP address based on the host name and port. If this function is set, the address returned by the function is preferentially used for DNS resolution.

#### E

#### Expiration policy

A policy for configuring the expiration of HTTP cache. The expiration policy can be set to never expire, absolute time, relative time, or sliding time, to flexibly adjust the cache lifecycle.

#### I

#### Interceptor

A component used to intercept and modify HTTP requests and responses. You can create an interceptor chain and customize a group of interceptors to modify network requests and responses as required.

#### M

#### Multi-part form

An object used to send HTTP multi-part form data. You can specify the sending order of keys in the form. This object is applicable to scenarios such as file upload.

#### R

#### Response cache

An HTTP cache management object that complies with RFC 9111. It supports independently configuring cache policies and persistent storage paths, provides both memory and disk cache management, and supports custom cache interceptors.

#### S

#### Static DNS rules

Manually added DNS resolution rules, used when the default DNS cannot properly resolve certain domain names. If the host name matches, the specified address takes precedence.

#### Suspension policy

A policy object used to configure request suspension behavior. It supports sending and receiving suspension and can trigger a suspension based on a timeout or other conditions.

#### U

#### Unified remote procedure call (URPC)

A high-performance RPC communication library that enables remote function calls and provides features such as transmission over weak networks and multipath transmission (cellular networks and Wi-Fi).

#### W

#### Web proxy

A custom proxy configuration object, which allows you to set the proxy URL, tunnel creation policy, and exclusion rules to solve specific network problems, optimize the proxy path, and improve performance and user experience.
