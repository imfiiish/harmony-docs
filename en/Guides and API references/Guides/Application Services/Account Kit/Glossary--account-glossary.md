---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-glossary
fileName: account-glossary
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit"
updated: "2026-12-02 11:48:23"
---
# Glossary

#### A

#### access token

A credential used to access permission-controlled resources. The access token can be used to call the API for obtaining user information.

#### authorization code

After the user successfully signs in with their HUAWEI ID, the authorization code can be parsed from the returned credentials. The authorization code can be used to obtain an access token, refresh token, ID token, and other tokens.

#### I

#### ID token

A user identity credential extended by OIDC ([OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html)) from the OAuth 2.0 protocol. It contains user information. After the user successfully signs in with their HUAWEI ID, the ID token and other data can be parsed from the returned credentials.

#### O

#### OpenID (app-level user identifier)

A unique identifier of a HUAWEI ID user within an app or atomic service. Different apps or atomic services, regardless of whether they belong to the same developer account, obtain different OpenIDs for the same user. OpenID is case-sensitive.

#### P

#### permissions (data or API permissions)

Used to determine whether an app has permission to call Account Kit APIs or access user data.

#### R

#### refresh token

A credential used to refresh the user-level access token. An app can periodically refresh the credential information to prevent interruptions to API calls.

#### S

#### scopes (user information scope required by an app)

A list of scopes used to obtain user data. Developers request different types of user data from the HUAWEI ID service by specifying scopes, such as the profile (**profile**) and anonymous phone number (**quickLoginAnonymousPhone**) scopes.

#### U

#### UnionID (developer-level user identifier)

A unique identifier of a HUAWEI ID user within the same developer account. If a developer has multiple apps or atomic services, the UnionID obtained by these apps or atomic services under the same developer account is the same. UnionID is case-sensitive.

Apps or atomic services that uniquely identify a user must be managed under the same developer account. If you transfer one of your apps or atomic services from one developer account to another, the UnionID will change.
