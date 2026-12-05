---
title: "RemoteCommunication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview
fileName: remote-communication-overview
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Modules"
updated: "2026-12-02 12:02:07"
---
# RemoteCommunication

#### Overview

This module provides APIs related to remote communication.

It supports HTTP sessions.

**Since:** 5.0.0(12)

Supports the QUIC function.

**Since:** 26.0.0

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h) | Declares the APIs used to access Remote Communication, and defines basic functions, structs, and constants. |
| [rcp_quic.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_quic_h) | Declares the APIs related to the QUIC protocol, and defines basic functions, structs, and constants. |

#### Structs

| Name | Description |
| --- | --- |
| struct [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) | Text storage struct. |
| struct [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback) | Simple form data field value used in [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value). |
| struct [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value) | Form field file value. |
| struct [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) | Simple form data field value. For details, please refer to [Rcp_Form](#rcp_form) and [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value). |
| struct [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) | Multi-part form field value, which will be used in [Rcp_MultipartForm](#rcp_multipartform). |
| struct [Rcp_FormOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_order) | Sequence in which key-value pairs in the form are sent. |
| struct [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content) | Request content. |
| struct [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) | Value type of a mapped value in a request or response header. |
| struct [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) | All key-value pairs in the request or response header. |
| struct [Rcp_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___credential) | Credential used for server identity verification, including the user name and password. |
| struct [Rcp_ServerAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___server_authentication) | Server identity verification information. |
| struct [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) | URL, which is used to determine whether a host is using a proxy. |
| struct [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions) | URLs excluded from proxy processing. |
| struct [Rcp_CertificateAuthority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___certificate_authority) | CA used to verify the identity of a remote server. |
| struct [Rcp_ClientCertificate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___client_certificate) | Client certificate sent to a remote server, which will be used by the server to verify the identity of the client. |
| struct [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) | Request security configuration. |
| struct [Rcp_WebProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy) | Custom proxy configuration. |
| struct [Rcp_IpAndPort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_and_port) | IP address and port number of a DNS server, which will be used in [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers). |
| struct [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) | DNS server, which is one of the types defined in [Rcp_DnsConfiguration.dnsRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration#dnsrules). |
| struct [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) | IP address group used by the static DNS rule [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item). |
| struct [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item) | Description about a single static DNS rule. |
| struct [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) | Static DNS rule. |
| struct [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule) | DNS rule configuration. |
| struct [Rcp_OnDataReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_data_receive_callback) | Callback triggered upon data receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| struct [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_progress_callback) | Callback triggered upon data transmission events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| struct [Rcp_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_header_receive_callback) | Callback triggered upon header receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| struct [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_void_callback) | Callback triggered upon transmigration ending or cancellation events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| struct [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler) | Callback function for listening for various HTTP events. |
| struct [Rcp_Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___timeout) | Request timeout configuration. |
| struct [Rcp_DnsOverHttps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_over_https) | DNS over HTTPS. If this information is configured, addresses resolved by the DOH DNS server will be preferred. |
| struct [Rcp_TransferConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_configuration) | Transmission configuration. |
| struct [Rcp_InfoToCollect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___info_to_collect) | Request processing events to be collected. You can check the response object for collected events. |
| struct [Rcp_TracingConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration) | Request tracing configuration. |
| struct [Rcp_ProxyConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___proxy_configuration) | Proxy configuration. |
| struct [Rcp_DnsConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration) | DNS resolution configuration. |
| struct [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration) | Request configuration. |
| struct [Rcp_TransferRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range) | HTTP transmission range. This configuration will be converted into the HTTP Range header. An HTTP request with such a header requires the server to return only a part of the HTTP response. |
| struct [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) | Network request. |
| struct [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) | All cookie key-value pairs in the request. |
| struct [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) | Structure of the debugging information stored in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response). |
| struct [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) | Response cookie attribute entry. |
| struct [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) | Response cookies. |
| struct [Rcp_TimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___time_info) | Response timer information. |
| struct [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) | Response callback struct. |
| struct [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) | Response to a network request. |
| struct [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor) | Asynchronous interceptor. |
| struct [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor) | Synchronous interceptor. |
| struct [Rcp_InterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor_array) | Asynchronous interceptor array. |
| struct [Rcp_SyncInterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor_array) | Synchronous interceptor array. |
| struct [Rcp_SessionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_listener) | Callback function for listening on session closing or cancellation events. |
| struct [Rcp_ConnectionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___connection_configuration) | Connection configuration. |
| struct [Rcp_SessionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration) | Session configuration. |
| struct [Rcp_OnBinaryReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_binary_receive_callback) | Callback triggered when the binary data in the response is received. |
| struct [Rcp_OnStatusCodeReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_status_code_callback) | Callback triggered when a response status code is received. |
| struct [Rcp_OnGetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_get_data_callback) | Callback used to obtain data. |
| struct [Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) | Data structure of linked list data. |
| struct [Rcp_QuicIpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_ipaddress) | Data structure used to store IP addresses. |
| struct [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) | Data structure used to store binary content. |
| struct [Rcp_QuicStreamData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_stream_data) | Storage structure used to receive streaming data in a QUIC connection. |

#### Macros

| Name | Description |
| --- | --- |
| [RCP_MAX_REQUEST_ID_LEN](#rcp_max_request_id_len) 32 | Maximum length of a request ID. |
| [RCP_MAX_CONTENT_TYPE_LEN](#rcp_max_content_type_len) 64 | Maximum length of the content type. |
| [RCP_MAX_FILENAME_LEN](#rcp_max_filename_len) 128 | Maximum length of a file name. |
| [RCP_MAX_PATH_LEN](#rcp_max_path_len) 128 | Maximum path length. |
| [RCP_METHOD_GET](#rcp_method_get) "GET" | HTTP GET method. |
| [RCP_METHOD_HEAD](#rcp_method_head) "HEAD" | HTTP HEAD method. |
| [RCP_METHOD_OPTIONS](#rcp_method_options) "OPTIONS" | HTTP OPTIONS method. |
| [RCP_METHOD_TRACE](#rcp_method_trace) "TRACE" | HTTP TRACE method. |
| [RCP_METHOD_DELETE](#rcp_method_delete) "DELETE" | HTTP DELETE method. |
| [RCP_METHOD_POST](#rcp_method_post) "POST" | HTTP POST method. |
| [RCP_METHOD_PUT](#rcp_method_put) "PUT" | HTTP PUT method. |
| [RCP_METHOD_PATCH](#rcp_method_patch) "PATCH" | HTTP PATCH method. |
| [RCP_IP_MAX_LEN](#rcp_ip_max_len) 40 | Maximum length of an IP address. |
| [RCP_HOST_MAX_LEN](#rcp_host_max_len) 256 | Maximum length of a host name. |
| [RCP_QUIC_IP_MAX_LEN](#rcp_quic_ip_max_len) 40 | Maximum length of an IP address in a QUIC connection. |

#### Types

| Name | Description |
| --- | --- |
| typedef enum [Rcp_FormValueType](#rcp_formvaluetype) [Rcp_FormValueType](#rcp_formvaluetype) | Form value type. |
| typedef int(* [Rcp_GetDataCallback](#rcp_getdatacallback)) (char *out, uint32_t size) | Data obtained through a callback function. This callback is used when the API needs to send the next part of the data to the server. |
| typedef enum [Rcp_ContentOrPathOrCallbackType](#rcp_contentorpathorcallbacktype) [Rcp_ContentOrPathOrCallbackType](#rcp_contentorpathorcallbacktype) | Content, path, or callback type, which is used to distinguish the data used in [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback). |
| typedef struct [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [Rcp_Buffer](#rcp_buffer) | Text storage struct. |
| typedef struct [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback) [Rcp_ContentOrPathOrCallback](#rcp_contentorpathorcallback) | Simple form data field value used in [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value). |
| typedef enum [Rcp_MultipartValueType](#rcp_multipartvaluetype) [Rcp_MultipartValueType](#rcp_multipartvaluetype) | Multi-part form value type, which is used to distinguish the data used in [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value). |
| typedef struct [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value) [Rcp_FormFieldFileValue](#rcp_formfieldfilevalue) | Form field file value. |
| typedef struct [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) [Rcp_FormFieldValue](#rcp_formfieldvalue) | Simple form data field value. For details, please refer to [Rcp_Form](#rcp_form) and [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value). |
| typedef struct [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) [Rcp_MultipartFormFieldValue](#rcp_multipartformfieldvalue) | Multi-part form field value, which will be used in [Rcp_MultipartForm](#rcp_multipartform). |
| typedef enum [Rcp_ContentType](#rcp_contenttype) [Rcp_ContentType](#rcp_contenttype) | Content type in [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content). |
| typedef struct [Rcp_Form](#rcp_form) [Rcp_Form](#rcp_form) | Simple form data. |
| typedef struct [Rcp_MultipartForm](#rcp_multipartform) [Rcp_MultipartForm](#rcp_multipartform) | Multi-part form data. |
| typedef struct [Rcp_FormOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_order) [Rcp_FormOrder](#rcp_formorder) | Sequence in which key-value pairs in the form are sent. |
| typedef struct [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content) [Rcp_RequestContent](#rcp_requestcontent) | Request content. |
| typedef struct [Rcp_Headers](#rcp_headers) [Rcp_Headers](#rcp_headers) | Header of a request or response. |
| typedef struct [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) [Rcp_HeaderValue](#rcp_headervalue) | Value type of a mapped value in a request or response header. |
| typedef struct [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) [Rcp_HeaderEntry](#rcp_headerentry) | All key-value pairs in the request or response header. |
| typedef enum [Rcp_AuthenticationType](#rcp_authenticationtype) [Rcp_AuthenticationType](#rcp_authenticationtype) | Enumeration type, which indicates the server identity verification type. If the type is not set, negotiation with the server is required. |
| typedef struct [Rcp_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___credential) [Rcp_Credential](#rcp_credential) | Credential used for server identity verification, including the user name and password. |
| typedef struct [Rcp_ServerAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___server_authentication) [Rcp_ServerAuthentication](#rcp_serverauthentication) | Server identity verification information. |
| typedef bool(* [Rcp_ExclusionFunction](#rcp_exclusionfunction)) (const char *url) | Pointer to the function for determining whether a host uses a proxy. The value **true** indicates that a proxy is used, and the value **false** indicates that no proxy is used. |
| typedef struct [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) [Rcp_Urls](#rcp_urls) | URL, which is used to determine whether a host is using a proxy. |
| typedef enum [Rcp_ExclusionsValueType](#rcp_exclusionsvaluetype) [Rcp_ExclusionsValueType](#rcp_exclusionsvaluetype) | Data type in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions). |
| typedef struct [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions) [Rcp_Exclusions](#rcp_exclusions) | URLs excluded from proxy processing. |
| typedef enum [Rcp_CertType](#rcp_certtype) [Rcp_CertType](#rcp_certtype) | Client certificate type. |
| typedef struct [Rcp_CertificateAuthority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___certificate_authority) [Rcp_CertificateAuthority](#rcp_certificateauthority) | CA used to verify the identity of a remote server. |
| typedef struct [Rcp_ClientCertificate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___client_certificate) [Rcp_ClientCertificate](#rcp_clientcertificate) | Client certificate sent to a remote server, which will be used by the server to verify the identity of the client. |
| typedef enum [Rcp_RemoteValidationType](#rcp_remotevalidationtype) [Rcp_RemoteValidationType](#rcp_remotevalidationtype) | Remote server validation type. |
| typedef struct [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration) [Rcp_SecurityConfiguration](#rcp_securityconfiguration) | Request security configuration. |
| typedef enum [Rcp_ProxyTunnelMode](#rcp_proxytunnelmode) [Rcp_ProxyTunnelMode](#rcp_proxytunnelmode) | Indicates when a proxy tunnel needs to be established. Tunneling, or tunnel transmission, is a process where an HTTP CONNECT request is sent to a proxy server, instructing it to establish a connection to the remote host of a specified port number. Once this connection is set up, all subsequent traffic is routed through the proxy. The value **auto** indicates that a tunnel will be created for HTTPS traffic but not for HTTP traffic. The value **always** indicates that tunneling is enabled for all traffic. |
| typedef struct [Rcp_WebProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___web_proxy) [Rcp_WebProxy](#rcp_webproxy) | Custom proxy configuration. |
| typedef struct [Rcp_IpAndPort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_and_port) [Rcp_IpAndPort](#rcp_ipandport) | IP address and port number of a DNS server, which will be used in [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers). |
| typedef struct [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) [Rcp_DnsServers](#rcp_dnsservers) | DNS server, which is one of the types defined in [Rcp_DnsConfiguration.dnsRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration#dnsrules). |
| typedef struct [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) [Rcp_IpAddress](#rcp_ipaddress) | IP address group used by the static DNS rule [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item). |
| typedef struct [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item) [Rcp_StaticDnsRuleItem](#rcp_staticdnsruleitem) | Description about a single static DNS rule. |
| typedef struct [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) [Rcp_StaticDnsRule](#rcp_staticdnsrule) | Static DNS rule. |
| typedef [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) *(* [Rcp_DynamicDnsRuleFunction](#rcp_dynamicdnsrulefunction)) (const char *host, uint16_t port) | Function that can directly return an IP address based on the host name and port number. It is used for dynamic DNS resolution. |
| typedef enum [Rcp_DnsRuleType](#rcp_dnsruletype) [Rcp_DnsRuleType](#rcp_dnsruletype) | DNS rule type in [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule). |
| typedef struct [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule) [Rcp_DnsRule](#rcp_dnsrule) | DNS rule configuration. |
| typedef size_t(* [Rcp_OnDataReceiveCallbackFunc](#rcp_ondatareceivecallbackfunc)) (void *usrObject, const char *data) | Callback function triggered when a response body (character data type) is returned. |
| typedef size_t(* [Rcp_OnBinaryReceiveCallbackFunc](#rcp_onbinaryreceivecallbackfunc)) (void *usrObject, [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) *buffer) | Callback function triggered when a response body (binary data type) is returned. |
| typedef void (* [Rcp_OnStatusCodeReceiveCallbackFunc](#rcp_onstatuscodereceivecallbackfunc))(void *usrObject, uint32_t statusCode) | Callback function triggered when a response status code is returned. |
| typedef void(* [Rcp_OnProgressCallbackFunc](#rcp_onprogresscallbackfunc)) (void *usrObject, uint64_t totalSize, uint64_t transferredSize) | Callback function triggered during request/response data transmission. |
| typedef void(* [Rcp_OnHeaderReceiveCallbackFunc](#rcp_onheaderreceivecallbackfunc)) (void *usrObject, [Rcp_Headers](#rcp_headers) *headers) | Callback function triggered when all requests are received. |
| typedef void(* [Rcp_OnVoidCallbackFunc](#rcp_onvoidcallbackfunc)) (void *usrObject) | Callback function for listening on DataEnd and Canceled events of requests. |
| typedef struct [Rcp_OnDataReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_data_receive_callback) [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) | Callback triggered upon data receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| typedef struct [Rcp_OnProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_progress_callback) [Rcp_OnProgressCallback](#rcp_onprogresscallback) | Callback triggered upon data transmission events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| typedef struct [Rcp_OnHeaderReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_header_receive_callback) [Rcp_OnHeaderReceiveCallback](#rcp_onheaderreceivecallback) | Callback triggered upon header receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| typedef struct [Rcp_OnVoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_void_callback) [Rcp_OnVoidCallback](#rcp_onvoidcallback) | Callback triggered upon transmigration ending or cancellation events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler). |
| typedef struct [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler) [Rcp_EventsHandler](#rcp_eventshandler) | Callback function for listening for various HTTP events. |
| typedef struct [Rcp_Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___timeout) [Rcp_Timeout](#rcp_timeout) | Request timeout configuration. |
| typedef struct [Rcp_DnsOverHttps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_over_https) [Rcp_DnsOverHttps](#rcp_dnsoverhttps) | DNS over HTTPS. If this information is configured, addresses resolved by the DOH DNS server will be preferred. |
| typedef enum [Rcp_PathPreference](#rcp_pathpreference) [Rcp_PathPreference](#rcp_pathpreference) | Request path preferences. |
| typedef struct [Rcp_TransferConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_configuration) [Rcp_TransferConfiguration](#rcp_transferconfiguration) | Transmission configuration. |
| typedef struct [Rcp_InfoToCollect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___info_to_collect) [Rcp_InfoToCollect](#rcp_infotocollect) | Request processing events to be collected. You can check the response object for collected events. |
| typedef struct [Rcp_TracingConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration) [Rcp_TracingConfiguration](#rcp_tracingconfiguration) | Request tracing configuration. |
| typedef enum [Rcp_ProxyType](#rcp_proxytype) [Rcp_ProxyType](#rcp_proxytype) | Proxy type, which will be used to determine which proxy configuration will be used. |
| typedef struct [Rcp_ProxyConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___proxy_configuration) [Rcp_ProxyConfiguration](#rcp_proxyconfiguration) | Proxy configuration. |
| typedef struct [Rcp_DnsConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration) [Rcp_DnsConfiguration](#rcp_dnsconfiguration) | DNS resolution configuration. |
| typedef struct [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration) [Rcp_Configuration](#rcp_configuration) | Request configuration. |
| typedef struct [Rcp_TransferRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range) [Rcp_TransferRange](#rcp_transferrange) | HTTP transmission range. This configuration will be converted into the HTTP Range header. An HTTP request with such a header requires the server to return only a part of the HTTP response. |
| typedef struct [Rcp_RequestCookies](#rcp_requestcookies) [Rcp_RequestCookies](#rcp_requestcookies) | Request cookies. |
| typedef struct [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) [Rcp_Request](#rcp_request) | Network request. |
| typedef struct [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) [Rcp_RequestCookieEntry](#rcp_requestcookieentry) | All cookie key-value pairs in the request. |
| typedef enum [Rcp_StatusCode](#rcp_statuscode) [Rcp_StatusCode](#rcp_statuscode) | Status code of the request response. |
| typedef enum [Rcp_DebugEvent](#rcp_debugevent) [Rcp_DebugEvent](#rcp_debugevent) | Debugging event type. |
| typedef struct [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) [Rcp_DebugInfo](#rcp_debuginfo) | Structure of the debugging information stored in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response). |
| typedef struct [Rcp_CookieAttributes](#rcp_cookieattributes) [Rcp_CookieAttributes](#rcp_cookieattributes) | Cookie attribute type in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response). |
| typedef struct [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) [Rcp_CookieAttributeEntry](#rcp_cookieattributeentry) | Response cookie attribute entry. |
| typedef struct [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) [Rcp_ResponseCookies](#rcp_responsecookies) | Response cookies. |
| typedef struct [Rcp_TimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___time_info) [Rcp_TimeInfo](#rcp_timeinfo) | Response timer information. |
| typedef struct [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) [Rcp_Response](#rcp_response) | Response to a network request. |
| typedef void(* [Rcp_ResponseCallback](#rcp_responsecallback)) (void *usrCtx, [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) *response, uint32_t errCode) | Pointer to the response callback function. |
| typedef struct [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) [Rcp_ResponseCallbackObject](#rcp_responsecallbackobject) | Response callback struct. |
| typedef struct [Rcp_RequestHandler](#rcp_requesthandler) [Rcp_RequestHandler](#rcp_requesthandler) | Asynchronous handler associated with [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor). |
| typedef struct [Rcp_SyncRequestHandler](#rcp_syncrequesthandler) [Rcp_SyncRequestHandler](#rcp_syncrequesthandler) | Synchronous handler associated with [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor). |
| typedef struct [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor) [Rcp_Interceptor](#rcp_interceptor) | Asynchronous interceptor. |
| typedef struct [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor) [Rcp_SyncInterceptor](#rcp_syncinterceptor) | Synchronous interceptor. |
| typedef struct [Rcp_InterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor_array) [Rcp_InterceptorArray](#rcp_interceptorarray) | Asynchronous interceptor array. |
| typedef struct [Rcp_SyncInterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor_array) [Rcp_SyncInterceptorArray](#rcp_syncinterceptorarray) | Synchronous interceptor array. |
| typedef enum [Rcp_SessionType](#rcp_sessiontype) [Rcp_SessionType](#rcp_sessiontype) | Session type. |
| typedef struct [Rcp_Session](#rcp_session) [Rcp_Session](#rcp_session) | Session. |
| typedef struct [Rcp_SessionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_listener) [Rcp_SessionListener](#rcp_sessionlistener) | Callback function for listening on session closing or cancellation events. |
| typedef struct [Rcp_ConnectionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___connection_configuration) [Rcp_ConnectionConfiguration](#rcp_connectionconfiguration) | Connection configuration. |
| typedef struct [Rcp_SessionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration) [Rcp_SessionConfiguration](#rcp_sessionconfiguration) | Session configuration. |
| typedef struct [Rcp_OnBinaryReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_binary_receive_callback) [Rcp_OnBinaryReceiveCallback](#rcp_onbinaryreceivecallback) | Callback triggered when the binary data in the response is received. |
| typedef struct [Rcp_OnStatusCodeReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_status_code_callback) [Rcp_OnStatusCodeReceiveCallback](#rcp_onstatuscodereceivecallback) | Callback triggered when a response status code is received. |
| typedef struct [Rcp_OnGetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_get_data_callback) [Rcp_OnGetDataCallback](#rcp_ongetdatacallback) | Callback used to obtain data. |
| typedef size_t(* [Rcp_GetDataCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_getdatacallbackfunc)) (void *userObject, uint8_t *outData, size_t size) | Callback function used to obtain data. |
| typedef void [Rcp_QuicConn](#rcp_quicconn) | Type of a QUIC connection instance. |
| typedef void [Rcp_QuicSession](#rcp_quicsession) | Type of a QUIC session, which can manage multiple connection instances. |
| typedef struct [Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) [Rcp_QuicSlist](#rcp_quicslist) | Data structure of linked list data. |
| typedef enum [RCP_QuicIpResolve](#rcp_quicipresolve) [RCP_QuicIpResolve](#rcp_quicipresolve) | IP address resolution type used for DNS requests. |
| typedef struct [Rcp_QuicIpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_ipaddress) [Rcp_QuicIpAddress](#rcp_quicipaddress) | Data structure used to store IP addresses. |
| typedef [Rcp_QuicIpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_ipaddress) (*[Rcp_QuicDynamicDnsRuleFunction](#rcp_quicdynamicdnsrulefunction)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, const char *host, uint16_t port) | Custom DNS resolution callback function, which returns the IP address based on the host name and port number. |
| typedef enum [Rcp_QuicConnOpt](#rcp_quicconnopt) | QUIC connection option type, which is used to configure connection parameters and callbacks. |
| typedef enum [Rcp_QuicStreamOpt](#rcp_quicstreamopt) | QUIC stream option type, which is used to configure connection parameters and callbacks. |
| typedef enum [Rcp_QuicConnInfo](#rcp_quicconninfo) | Type of QUIC connection information, which is used to query connection information. |
| typedef enum [Rcp_QuicStreamInfo](#rcp_quicstreaminfo) | Type of QUIC stream information, which is used to query stream information. |
| typedef enum [Rcp_QuicErrorCode](#rcp_quicerrorcode) | Error code that may be reported for a QUIC request. |
| typedef enum [Rcp_QuicStreamDirection](#rcp_quicstreamdirection) | QUIC stream direction type. |
| typedef enum [Rcp_QuicStreamShutdown](#rcp_quicstreamshutdown) | Close operation type of a QUIC stream, which specifies whether to close the read or write direction. |
| typedef struct [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) [Rcp_QuicIoVec](#rcp_quiciovec) | Data structure used to store binary content. |
| typedef struct [Rcp_QuicStreamData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_stream_data) [Rcp_QuicStreamData](#rcp_quicstreamdata) | Storage structure used to receive streaming data in a QUIC connection. |
| typedef [Rcp_QuicErrorCode](#rcp_quicerrorcode) (*[Rcp_QuicConnectionOnCertAuthority](#rcp_quicconnectiononcertauthority)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, const unsigned char *const *certs, const size_t *certLens, size_t certsCount) | Certificate verification callback function, which is used for custom verification of the peer end's certificate during QUIC connection establishment. |
| typedef void (*[Rcp_QuicConnectionOnSessionTicketUpdate](#rcp_quicconnectiononsessionticketupdate)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, const char *sessionTicket, size_t length) | QUIC session ticket update callback function, which is triggered when the ticket is updated in a QUIC session, returning the new ticket. |
| typedef void (*[Rcp_QuicConnectionOnConnected](#rcp_quicconnectiononconnected)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject) | QUIC connection success callback function, which is triggered when a QUIC connection is successfully established. |
| typedef void (*[Rcp_QuicConnectionOnError](#rcp_quicconnectiononerror)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, [Rcp_QuicErrorCode](#rcp_quicerrorcode) errCode, const char *errDetail) | QUIC connection failure callback function, which is triggered when a QUIC connection fails to be established, returning the failure cause. |
| typedef void (*[Rcp_QuicConnectionOnClosed](#rcp_quicconnectiononclosed)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject) | QUIC connection close callback function, which is triggered when a QUIC connection is closed, returning a notification. |
| typedef void (*[Rcp_QuicConnectionOnStreamInbound](#rcp_quicconnectiononstreaminbound)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, uint64_t streamId) | QUIC inbound stream callback function, which is triggered when the peer end creates a stream in a QUIC connection. It handles the stream and sets the stream options and callback. |
| typedef void (*[Rcp_QuicStreamOnEvent](#rcp_quicstreamonevent)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, uint64_t streamId, [Rcp_QuicErrorCode](#rcp_quicerrorcode) errCode, const char *errDetail) | QUIC stream event callback function, which is triggered when an event occurs in a stream in a QUIC connection. It handles the stream status change and errors. |
| typedef uint64_t (*[Rcp_QuicStreamOnReceiveData](#rcp_quicstreamonreceivedata)) ([Rcp_QuicConn](#rcp_quicconn) *conn, void *userObject, uint64_t streamId, const [Rcp_QuicStreamData](#rcp_quicstreamdata) *streamData) | QUIC stream data receiving callback function, which is triggered when stream data is received in a QUIC connection. It processes the received data. |

#### Enums

| Name | Description |
| --- | --- |
| [Rcp_FormValueType](#rcp_formvaluetype) { RCP_FORM_VALUE_TYPE_INT32, RCP_FORM_VALUE_TYPE_INT64, RCP_FORM_VALUE_TYPE_BOOL, RCP_FORM_VALUE_TYPE_STRING, RCP_FORM_VALUE_TYPE_DOUBLE } | Form value type. |
| [Rcp_ContentOrPathOrCallbackType](#rcp_contentorpathorcallbacktype) { RCP_FILE_VALUE_TYPE_CONTENT, RCP_FILE_VALUE_TYPE_PATH, RCP_FILE_VALUE_TYPE_CALLBACK } | Content, path, or callback type, which is used to distinguish the data used in [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback). |
| [Rcp_MultipartValueType](#rcp_multipartvaluetype) { RCP_TYPE_FORM_FIELD_VALUE, RCP_TYPE_FORM_FIELD_FILE_VALUE } | Multi-part form value type, which is used to distinguish the data used in [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value). |
| [Rcp_ContentType](#rcp_contenttype) { RCP_CONTENT_TYPE_STRING, RCP_CONTENT_TYPE_FORM, RCP_CONTENT_TYPE_MULTIPARTFORM, RCP_CONTENT_TYPE_GETCALLBACK } | Content type in [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content). |
| [Rcp_AuthenticationType](#rcp_authenticationtype) { RCP_AUTHENTICATION_AUTO, RCP_AUTHENTICATION_BASIC, RCP_AUTHENTICATION_NTLM, RCP_AUTHENTICATION_DIGEST } | Enumeration type, which indicates the server identity verification type. If the type is not set, negotiation with the server is required. |
| [Rcp_ExclusionsValueType](#rcp_exclusionsvaluetype) { RCP_EXCLUSION_USE_URL_ARRAY, RCP_EXCLUSION_USE_CALLBACK } | Data type in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions). |
| [Rcp_CertType](#rcp_certtype) { RCP_CERT_PEM, RCP_CERT_DER, RCP_CERT_P12 } | Client certificate type. |
| [Rcp_RemoteValidationType](#rcp_remotevalidationtype) { RCP_REMOTE_VALIDATION_SYSTEM, RCP_REMOTE_VALIDATION_SKIP, RCP_REMOTE_VALIDATION_CERTIFICATE_AUTHORITY } | Remote server validation type. |
| [Rcp_ProxyTunnelMode](#rcp_proxytunnelmode) { RCP_PROXY_TUNNEL_AUTO, RCP_PROXY_TUNNEL_ALWAYS } | Indicates when a proxy tunnel needs to be established. Tunneling, or tunnel transmission, is a process where an HTTP CONNECT request is sent to a proxy server, instructing it to establish a connection to the remote host of a specified port number. Once this connection is set up, all subsequent traffic is routed through the proxy. The value **auto** indicates that a tunnel will be created for HTTPS traffic but not for HTTP traffic. The value **always** indicates that tunneling is enabled for all traffic. |
| [Rcp_DnsRuleType](#rcp_dnsruletype) { RCP_DNS_RULE_DNS_SERVERS, RCP_DNS_RULE_STATIC, RCP_DNS_RULE_DYNAMIC } | DNS rule type in [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule). |
| [Rcp_PathPreference](#rcp_pathpreference) { RCP_PATH_PREFERENCE_AUTO, RCP_PATH_PREFERENCE_WIFI, RCP_PATH_PREFERENCE_CELLULAR } | Request path preferences. |
| [Rcp_ProxyType](#rcp_proxytype) { RCP_PROXY_SYSTEM, RCP_PROXY_CUSTOM, RCP_PROXY_NO_PROXY } | Proxy type, which will be used to determine which proxy configuration will be used. |
| [Rcp_StatusCode](#rcp_statuscode) { RCP_NONE = 0, RCP_OK = 200, RCP_CREATED, RCP_ACCEPTED, RCP_NOT_AUTHORITATIVE, RCP_NO_CONTENT, RCP_RESET, RCP_PARTIAL, RCP_MULTI_CHOICE = 300, RCP_MOVED_PERMANENTLY, RCP_MOVED_TEMPORARILY, RCP_SEE_OTHER, RCP_NOT_MODIFIED, RCP_USE_PROXY, RCP_BAD_REQUEST = 400, RCP_UNAUTHORIZED, RCP_PAYMENT_REQUIRED, RCP_FORBIDDEN, RCP_NOT_FOUND, RCP_BAD_METHOD, RCP_NOT_ACCEPTABLE, RCP_PROXY_AUTH, RCP_CLIENT_TIMEOUT, RCP_CONFLICT, RCP_GONE, RCP_LENGTH_REQUIRED, RCP_PRECON_FAILED, RCP_ENTITY_TOO_LARGE, RCP_REQ_TOO_LONG, RCP_UNSUPPORTED_TYPE, RCP_INTERNAL_ERROR = 500, RCP_NOT_IMPLEMENTED, RCP_BAD_GATEWAY, RCP_UNAVAILABLE, RCP_GATEWAY_TIMEOUT, RCP_VERSION } | Status code of the request response. |
| [Rcp_DebugEvent](#rcp_debugevent) { RCP_DEBUG_EVENT_TEXT, RCP_DEBUG_EVENT_HEADER_IN, RCP_DEBUG_EVENT_HEADER_OUT, RCP_DEBUG_EVENT_DATA_IN, RCP_DEBUG_EVENT_DATA_OUT, RCP_DEBUG_EVENT_SSL_DATA_IN, RCP_DEBUG_EVENT_SSL_DATA_OUT } | Debugging event type. |
| [Rcp_SessionType](#rcp_sessiontype) { RCP_SESSION_TYPE_HTTP = 0, RCP_SESSION_TYPE_MAX = 100 } | Session type. |
| [RCP_QuicIpResolve](#rcp_quicipresolve) {RCP_QUIC_IP_RESOLVE_WHATEVER = 0, RCP_QUIC_IP_RESOLVE_V4, RCP_QUIC_IP_RESOLVE_V6} | IP address resolution type used for DNS requests. |
| [Rcp_QuicConnOpt](#rcp_quicconnopt) { RCP_QUIC_CONN_IP_ADDRESS = 0, RCP_QUIC_CONN_IP_RESOLVE, RCP_QUIC_CONN_DNS_FUNCTION, RCP_QUIC_CONN_ON_CONNECTED_FUNCTION, RCP_QUIC_CONN_ON_ERROR_FUNCTION, RCP_QUIC_CONN_ON_CLOSED_FUNCTION, RCP_QUIC_CONN_STREAM_INBOUND_FUNCTION, RCP_QUIC_CONN_CONNECT_TIMEOUT_MS, RCP_QUIC_CONN_IDLE_TIMEOUT_MS, RCP_QUIC_TLS_CERT_AUTHORITY_FUNCTION = 1000, RCP_QUIC_TLS_CERT_AUTHORITY_CONTENT, RCP_QUIC_TLS_SESSION_TICKET_UPDATE_FUNCTION, RCP_QUIC_TLS_SESSION_TICKET_CONTENT, RCP_QUIC_TP_INITIAL_MAX_BIDIRECTIONAL_STREAMS = 2000, RCP_QUIC_TP_INITIAL_MAX_DATA, RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_BIDIRECTIONAL_LOCAL, RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_BIDIRECTIONAL_REMOTE, RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_UNIDIRECTIONAL, RCP_QUIC_TP_INITIAL_MAX_UNIDIRECTIONAL_STREAMS} | Type of QUIC connection options. |
| [Rcp_QuicStreamOpt](#rcp_quicstreamopt) { RCP_QUIC_STREAM_EVENT_FUNCTION = 0, RCP_QUIC_STREAM_DATA_FUNCTION, RCP_QUIC_INBOUND_STREAM_USER_OBJECT, RCP_QUIC_STREAM_SND_BUFFER_SIZE_KB} | Stream options in a QUIC connection. |
| [Rcp_QuicConnInfo](#rcp_quicconninfo) { RCP_INFO_CONN_GET_LOCALADDR = 0, RCP_INFO_CONN_GET_PEERADDR, RCP_INFO_CONN_DNS_TIME_MS, RCP_INFO_CONN_CONNECT_TIME_MS, RCP_INFO_CONN_SCID, RCP_INFO_CONN_DCID } | Type of information in a QUIC connection. |
| [Rcp_QuicStreamInfo](#rcp_quicstreamopt) { RCP_INFO_STREAM_SND_BUFFER_SIZE_KB = 0 } | Type of information in a QUIC stream. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) { RCP_QUIC_ERROR_CODE_SUCCESS, RCP_QUIC_PERMISSION_DENIED, RCP_QUIC_ERROR_CODE_FAILED, RCP_QUIC_ERROR_CODE_INVALID_PARAM, RCP_QUIC_ERROR_CODE_INVALID_STATE, RCP_QUIC_ERROR_CODE_OUT_OF_MEM, RCP_QUIC_ERROR_CODE_CLOSE_FROM_PEER, RCP_QUIC_ERROR_CODE_HANDSHAKE_TIMEOUT, RCP_QUIC_ERROR_CODE_NETWORK_IDLE_TIMEOUT, RCP_QUIC_ERROR_INVALID_FRAME, RCP_QUIC_ERROR_CODE_SEND_PENDING, RCP_QUIC_ERROR_CODE_FINALIZE_PENDING, RCP_QUIC_ERROR_CODE_NETWORK_UNREACHABLE, RCP_QUIC_ERROR_CODE_ENCRYPT_ERROR, RCP_QUIC_ERROR_CODE_BUFFER_TOO_SMALL, RCP_QUIC_ERROR_CODE_EAGAIN, RCP_QUIC_ERROR_CODE_STREAM_CLOSED, RCP_QUIC_ERROR_CODE_STREAM_RESET_RECEIVED, RCP_QUIC_ERROR_CODE_STREAM_STOP_SENDING_RECEIVED } | Error code that may be reported for a QUIC request. |
| [Rcp_QuicStreamDirection](#rcp_quicstreamdirection) { RCP_QUIC_STREAM_BIDI = 0, RCP_QUIC_STREAM_UNI } | QUIC stream direction type. |
| [Rcp_QuicStreamShutdown](#rcp_quicstreamshutdown) { RCP_QUIC_STREAM_SHUTDOWN_READ = 1, RCP_QUIC_STREAM_SHUTDOWN_WRITE = 2 } | Close operation type of a QUIC stream, which specifies whether to close the read or write direction. |

#### Functions

| Name | Description |
| --- | --- |
| [Rcp_Form](#rcp_form) * [HMS_Rcp_CreateForm](#hms_rcp_createform) (void) | Creates a simple form. |
| void [HMS_Rcp_DestroyForm](#hms_rcp_destroyform) ([Rcp_Form](#rcp_form) *form) | Destroys a simple form. |
| uint32_t [HMS_Rcp_SetFormValue](#hms_rcp_setformvalue) ([Rcp_Form](#rcp_form) *form, const char *key, const [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) *value) | Sets key-value pairs in a simple form. |
| [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) * [HMS_Rcp_GetFormValue](#hms_rcp_getformvalue) ([Rcp_Form](#rcp_form) *form, const char *key) | Obtains a value based on a key from a simple form. |
| [Rcp_MultipartForm](#rcp_multipartform) * [HMS_Rcp_CreateMultipartForm](#hms_rcp_createmultipartform) (void) | Creates a multi-part form. |
| void [HMS_Rcp_DestroyMultipartForm](#hms_rcp_destroymultipartform) ([Rcp_MultipartForm](#rcp_multipartform) *multipartForm) | Destroys a multi-part form. |
| uint32_t [HMS_Rcp_SetMultipartFormValue](#hms_rcp_setmultipartformvalue) ([Rcp_MultipartForm](#rcp_multipartform) *multipartForm, const char *key, const [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) *value) | Sets key-value pairs in a multi-part form. |
| [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) * [HMS_Rcp_GetMultipartFormValue](#hms_rcp_getmultipartformvalue) ([Rcp_MultipartForm](#rcp_multipartform) *multipartForm, const char *key) | Obtains a value based on a key from a multi-part form. |
| uint32_t [HMS_Rcp_SetFormOrder](#hms_rcp_setformorder) ([Rcp_Form](#rcp_form) *form, [Rcp_FormOrder](#rcp_formorder) order) | Sets the sequence in which key-value pairs in a form are sent. |
| uint32_t [HMS_Rcp_SetMultipartFormOrder](#hms_rcp_setmultipartformorder) ([Rcp_MultipartForm](#rcp_multipartform) *multipartForm, [Rcp_FormOrder](#rcp_formorder) order) | Sets the sequence in which key-value pairs in a multi-part form are sent. |
| [Rcp_Headers](#rcp_headers) * [HMS_Rcp_CreateHeaders](#hms_rcp_createheaders) (void) | Creates a header for a request or response. |
| void [HMS_Rcp_DestroyHeaders](#hms_rcp_destroyheaders) ([Rcp_Headers](#rcp_headers) *headers) | Destroys the header of a request or response. |
| uint32_t [HMS_Rcp_SetHeaderValue](#hms_rcp_setheadervalue) ([Rcp_Headers](#rcp_headers) *headers, const char *name, const char *value) | Sets key-value pairs in a request or response header. |
| [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) * [HMS_Rcp_GetHeaderValue](#hms_rcp_getheadervalue) ([Rcp_Headers](#rcp_headers) *headers, const char *name) | Obtains a value based on a key from a request or response header. |
| [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) * [HMS_Rcp_GetHeaderEntries](#hms_rcp_getheaderentries) ([Rcp_Headers](#rcp_headers) *headers) | Obtains all key-value pairs from an HTTP request or response header. |
| void [HMS_Rcp_DestroyHeaderEntries](#hms_rcp_destroyheaderentries) ([Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) *headerEntry) | Destroys all key-value pairs obtained in [HMS_Rcp_GetHeaderEntries](#hms_rcp_getheaderentries). |
| [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) * [HMS_Rcp_CreateRequest](#hms_rcp_createrequest) (const char *url) | Creates a request. |
| void [HMS_Rcp_DestroyRequest](#hms_rcp_destroyrequest) ([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request) | Destroys a request. |
| [Rcp_RequestCookies](#rcp_requestcookies) * [HMS_Rcp_CreateRequestCookies](#hms_rcp_createrequestcookies) (void) | Creates empty request cookies. |
| void [HMS_Rcp_DestroyRequestCookies](#hms_rcp_destroyrequestcookies) ([Rcp_RequestCookies](#rcp_requestcookies) *cookies) | Destroys request cookies. |
| uint32_t [HMS_Rcp_SetRequestCookieValue](#hms_rcp_setrequestcookievalue) ([Rcp_RequestCookies](#rcp_requestcookies) *cookies, const char *name, const char *value) | Sets request cookies. |
| char * [HMS_Rcp_GetRequestCookieValue](#hms_rcp_getrequestcookievalue) ([Rcp_RequestCookies](#rcp_requestcookies) *cookies, const char *name) | Obtains the request cookie value by name. |
| [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) * [HMS_Rcp_GetRequestCookieEntries](#hms_rcp_getrequestcookieentries) ([Rcp_RequestCookies](#rcp_requestcookies) *cookies) | Obtains all key-value pairs from the request cookies. |
| void [HMS_Rcp_DestroyRequestCookieEntries](#hms_rcp_destroyrequestcookieentries) ([Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) *cookieEntry) | Destroys all key-value pairs related to request cookies obtained from [HMS_Rcp_GetRequestCookieValue](#hms_rcp_getrequestcookievalue). |
| const char * [HMS_Rcp_GetResponseCookieAttrValue](#hms_rcp_getresponsecookieattrvalue) ([Rcp_CookieAttributes](#rcp_cookieattributes) *cookieAttributes, const char *name) | Obtains the cookie attribute value by name. |
| [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) * [HMS_Rcp_GetResponseCookieAttrEntries](#hms_rcp_getresponsecookieattrentries) ([Rcp_CookieAttributes](#rcp_cookieattributes) *cookieAttributes) | Obtains all response cookie attributes from [Rcp_CookieAttributes](#rcp_cookieattributes). |
| void [HMS_Rcp_DestroyResponseCookieAttrEntries](#hms_rcp_destroyresponsecookieattrentries) ([Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) *entries) | Destroys response cookie attributes. |
| uint32_t [HMS_Rcp_CallNextRequestHandler](#hms_rcp_callnextrequesthandler) ([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_RequestHandler](#rcp_requesthandler) *next, const [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) *responseCallback) | Calls the next interceptor or the **defaultHandler** in [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor). |
| [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) * [HMS_Rcp_CallNextSyncRequestHandler](#hms_rcp_callnextsyncrequesthandler) ([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_SyncRequestHandler](#rcp_syncrequesthandler) *next, uint32_t *errCode) | Calls the next interceptor or the default handler in [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor). |
| [Rcp_Session](#rcp_session) * [HMS_Rcp_CreateSession](#hms_rcp_createsession) (const [Rcp_SessionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration) *configuration, uint32_t *errCode) | Creates a session. |
| const char * [HMS_Rcp_GetSessionId](#hms_rcp_getsessionid) ([Rcp_Session](#rcp_session) *session) | Obtains the session ID. |
| const [Rcp_SessionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration) * [HMS_Rcp_GetSessionConfiguration](#hms_rcp_getsessionconfiguration) ([Rcp_Session](#rcp_session) *session) | Obtains the session configuration. |
| [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) * [HMS_Rcp_FetchSync](#hms_rcp_fetchsync) ([Rcp_Session](#rcp_session) *session, [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, uint32_t *errCode) | Sends a synchronous request and obtains a response. |
| uint32_t [HMS_Rcp_Fetch](#hms_rcp_fetch) ([Rcp_Session](#rcp_session) *session, [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) *responseCallback) | Sends an asynchronous request and obtains a response. |
| uint32_t [HMS_Rcp_CancelRequest](#hms_rcp_cancelrequest) ([Rcp_Session](#rcp_session) *session, const [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request) | Cancels a request. |
| uint32_t [HMS_Rcp_CancelSession](#hms_rcp_cancelsession) ([Rcp_Session](#rcp_session) *session) | Cancels a session. |
| uint32_t [HMS_Rcp_CloseSession](#hms_rcp_closesession) ([Rcp_Session](#rcp_session) **session) | Closes a session. |
| uint32_t [HMS_Rcp_SetRequestOnBinaryDataRecvCallback](#hms_rcp_setrequestonbinarydatarecvcallback) ([Rcp_Request](#rcp_request) *request, [Rcp_OnBinaryReceiveCallback](#rcp_onbinaryreceivecallback) onBinaryReceiveCallback) | Sets a callback function for receiving binary data upon a request. The callback function works the same as [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration). Once set, the callback function will replace [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) configured in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration). |
| uint32_t [HMS_Rcp_SetRequestOnStatusCodeReceiveCallback](#hms_rcp_setrequestonstatuscodereceivecallback) ([Rcp_Request](#rcp_request) *request, [Rcp_OnStatusCodeReceiveCallback](#rcp_onstatuscodereceivecallback) onStatusCodeReceiveCallback) | Sets the callback function for receiving a response status code. |
| uint32_t [HMS_Rcp_GetDefaultSession](#hms_rcp_getdefaultsession) ([Rcp_Session](#rcp_session) **session) | Obtains the default session. |
| uint32_t [HMS_Rcp_SetRequestConnectOnly](#hms_rcp_setrequestconnectonly) ([Rcp_Request](#rcp_request) *request, bool connectOnly) | Configures the request to establish a connection only, without performing data transmission. |
| uint32_t [HMS_Rcp_SetRequestGetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_setrequestgetdatacallback) ([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, [Rcp_OnGetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_get_data_callback) getDataCallback) | Sets the callback function for obtaining data. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnSetOpt](#hms_rcp_quicconnsetopt) ([Rcp_QuicConn](#rcp_quicconn) *conn, [Rcp_QuicConnOpt](#rcp_quicconnopt) opt, const void *optVal, uint32_t optLen) | Sets QUIC connection options, including various parameters and callbacks. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnGetInfo](#hms_rcp_quicconngetinfo) ([Rcp_QuicConn](#rcp_quicconn) *conn, [Rcp_QuicConnInfo](#rcp_quicconninfo) info, void *infoVal, uint32_t *infoLen) | Obtains QUIC connection information after a QUIC connection is successfully established. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicStreamSetOpt](#hms_rcp_quicstreamsetopt) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId, [Rcp_QuicStreamOpt](#rcp_quicstreamopt) opt, const void *optVal, uint32_t optLen) | Sets stream parameters for a QUIC connection. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicStreamGetInfo](#hms_rcp_quicstreamgetinfo) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId, [Rcp_QuicStreamInfo](#rcp_quicstreaminfo) info, void *infoVal, uint32_t *infoLen) | Obtains information about the stream corresponding to **streamId** in a QUIC connection. |
| [Rcp_QuicSession](#rcp_quicsession) * [HMS_Rcp_QuicCreateSession](#hms_rcp_quiccreatesession) () | Creates a QUIC session object. A QUIC session can manage multiple QUIC connections. |
| void [HMS_Rcp_QuicDestroySession](#hms_rcp_quicdestroysession) ([Rcp_QuicSession](#rcp_quicsession) *session) | Destroys a QUIC session object and releases relevant session resources. |
| [Rcp_QuicConn](#rcp_quicconn) * [HMS_Rcp_QuicConnCreate](#hms_rcp_quicconncreate) (char *alpn, void *userObject) | Creates a QUIC connection object. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnConnect](#hms_rcp_quicconnconnect) ([Rcp_QuicSession](#rcp_quicsession) *session, [Rcp_QuicConn](#rcp_quicconn) *conn, const char *serverName, uint16_t port) | Initiates a QUIC connection handshake. The handshake result is returned through the connection callback. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnDestroy](#hms_rcp_quicconndestroy) ([Rcp_QuicConn](#rcp_quicconn) *conn) | Destroys a QUIC connection object, and releases relevant connection resources. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnStreamOpen](#hms_rcp_quicconnstreamopen) ([Rcp_QuicConn](#rcp_quicconn) *conn, [Rcp_QuicStreamDirection](#rcp_quicstreamdirection) direction, uint64_t *streamId, void *userObject) | Opens a QUIC stream in a QUIC connection only after the connection is successfully established. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnStreamSend](#hms_rcp_quicconnstreamsend) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId, const [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) *ioVec, uint32_t ioVecCount, bool fin) | Sends data through a QUIC stream. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnStreamWantRead](#hms_rcp_quicconnstreamwantread) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId) | Triggers the QUIC stream data reading callback. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnStreamReset](#hms_rcp_quicconnstreamreset) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId, uint64_t appErr) | Resets a QUIC stream immediately and discards all data that has not been sent or received. |
| [Rcp_QuicErrorCode](#rcp_quicerrorcode) [HMS_Rcp_QuicConnStreamShutdown](#hms_rcp_quicconnstreamshutdown) ([Rcp_QuicConn](#rcp_quicconn) *conn, uint64_t streamId, [Rcp_QuicStreamShutdown](#rcp_quicstreamshutdown) flag, uint64_t appErr) | Disables the read or write operation on the stream specified by **streamId** in a connection. |
| [Rcp_QuicStreamDirection](#rcp_quicstreamdirection) [HMS_Rcp_QuicStreamGetDirection](#hms_rcp_quicstreamgetdirection) (uint64_t streamId) | Obtains the QUIC stream direction type. |
| void [HMS_Rcp_QuicFreeSlist](#hms_rcp_quicfreeslist) ([Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) *list) | Releases all nodes and data in the [Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) linked list. |

#### Macro Description

#### RCP_HOST_MAX_LEN

```
#define RCP_HOST_MAX_LEN   256
```

**Description**

Maximum length of a host name.

**Since:** 5.0.0(12)

#### RCP_IP_MAX_LEN

```
#define RCP_IP_MAX_LEN   40
```

**Description**

Maximum length of an IP address.

**Since:** 5.0.0(12)

#### RCP_MAX_CONTENT_TYPE_LEN

```
#define RCP_MAX_CONTENT_TYPE_LEN   64
```

**Description**

Maximum length of the content type.

**Since:** 5.0.0(12)

#### RCP_MAX_FILENAME_LEN

```
#define RCP_MAX_FILENAME_LEN   128
```

**Description**

Maximum length of a file name.

**Since:** 5.0.0(12)

#### RCP_MAX_PATH_LEN

```
#define RCP_MAX_PATH_LEN   128
```

**Description**

Maximum path length.

**Since:** 5.0.0(12)

#### RCP_MAX_REQUEST_ID_LEN

```
#define RCP_MAX_REQUEST_ID_LEN   32
```

**Description**

Maximum length of a request ID.

**Since:** 5.0.0(12)

#### RCP_METHOD_DELETE

```
#define RCP_METHOD_DELETE   "DELETE"
```

**Description**

HTTP DELETE method.

**Since:** 5.0.0(12)

#### RCP_METHOD_GET

```
#define RCP_METHOD_GET   "GET"
```

**Description**

HTTP GET method.

**Since:** 5.0.0(12)

#### RCP_METHOD_HEAD

```
#define RCP_METHOD_HEAD   "HEAD"
```

**Description**

HTTP HEAD method.

**Since:** 5.0.0(12)

#### RCP_METHOD_OPTIONS

```
#define RCP_METHOD_OPTIONS   "OPTIONS"
```

**Description**

HTTP OPTIONS method.

**Since:** 5.0.0(12)

#### RCP_METHOD_PATCH

```
#define RCP_METHOD_PATCH   "PATCH"
```

**Description**

HTTP PATCH method.

**Since:** 5.0.0(12)

#### RCP_METHOD_POST

```
#define RCP_METHOD_POST   "POST"
```

**Description**

HTTP POST method.

**Since:** 5.0.0(12)

#### RCP_METHOD_PUT

```
#define RCP_METHOD_PUT   "PUT"
```

**Description**

HTTP PUT method.

**Since:** 5.0.0(12)

#### RCP_METHOD_TRACE

```
#define RCP_METHOD_TRACE   "TRACE"
```

**Description**

HTTP TRACE method.

**Since:** 5.0.0(12)

#### RCP_QUIC_IP_MAX_LEN

```
#define RCP_QUIC_IP_MAX_LEN   40
```

**Description**

Maximum length of an IP address in a QUIC connection.

**Since:** 26.0.0

#### Type Description

#### Rcp_AuthenticationType

```
typedef enum Rcp_AuthenticationType Rcp_AuthenticationType
```

**Description**

Enumeration type, which indicates the server identity verification type. If the type is not set, negotiation with the server is required.

**Since:** 5.0.0(12)

#### Rcp_Buffer

```
typedef struct Rcp_Buffer Rcp_Buffer
```

**Description**

Text storage struct.

**Since:** 5.0.0(12)

#### Rcp_CertificateAuthority

```
typedef struct Rcp_CertificateAuthority Rcp_CertificateAuthority
```

**Description**

CA used to verify the identity of a remote server.

**Since:** 5.0.0(12)

#### Rcp_CertType

```
typedef enum Rcp_CertType Rcp_CertType
```

**Description**

Client certificate type.

**Since:** 5.0.0(12)

#### Rcp_ClientCertificate

```
typedef struct Rcp_ClientCertificate Rcp_ClientCertificate
```

**Description**

Client certificate sent to a remote server, which will be used by the server to verify the identity of the client.

**Since:** 5.0.0(12)

#### Rcp_Configuration

```
typedef struct Rcp_Configuration Rcp_Configuration
```

**Description**

Request configuration.

**Since:** 5.0.0(12)

#### Rcp_ConnectionConfiguration

```
typedef struct Rcp_ConnectionConfiguration Rcp_ConnectionConfiguration
```

**Description**

Connection configuration.

**Since:** 5.0.0(12)

#### Rcp_ContentOrPathOrCallback

```
typedef struct Rcp_ContentOrPathOrCallback Rcp_ContentOrPathOrCallback
```

**Description**

Simple form data field value used in [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value).

**Since:** 5.0.0(12)

#### Rcp_ContentOrPathOrCallbackType

```
typedef enum Rcp_ContentOrPathOrCallbackType Rcp_ContentOrPathOrCallbackType
```

**Description**

Content, path, or callback type, which is used to distinguish the data used in [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback).

**Since:** 5.0.0(12)

#### Rcp_ContentType

```
typedef enum Rcp_ContentType Rcp_ContentType
```

**Description**

Content type in [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content).

**Since:** 5.0.0(12)

#### Rcp_CookieAttributeEntry

```
typedef struct Rcp_CookieAttributeEntry Rcp_CookieAttributeEntry
```

**Description**

Response cookie attribute entry.

**Since:** 5.0.0(12)

#### Rcp_CookieAttributes

```
typedef struct Rcp_CookieAttributes Rcp_CookieAttributes
```

**Description**

Cookie attribute type in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response).

**Since:** 5.0.0(12)

#### Rcp_Credential

```
typedef struct Rcp_Credential Rcp_Credential
```

**Description**

Credential used for server identity verification, including the user name and password.

**Since:** 5.0.0(12)

#### Rcp_DebugEvent

```
typedef enum Rcp_DebugEvent Rcp_DebugEvent
```

**Description**

Debugging event type.

**Since:** 5.0.0(12)

#### Rcp_DebugInfo

```
typedef struct Rcp_DebugInfo Rcp_DebugInfo
```

**Description**

Structure of the debugging information stored in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response).

**Since:** 5.0.0(12)

#### Rcp_DnsConfiguration

```
typedef struct Rcp_DnsConfiguration Rcp_DnsConfiguration
```

**Description**

DNS resolution configuration.

**Since:** 5.0.0(12)

#### Rcp_DnsOverHttps

```
typedef struct Rcp_DnsOverHttps Rcp_DnsOverHttps
```

**Description**

DNS over HTTPS. If this information is configured, addresses resolved by the DOH DNS server will be preferred.

**Since:** 5.0.0(12)

#### Rcp_DnsRule

```
typedef struct Rcp_DnsRule Rcp_DnsRule
```

**Description**

DNS rule configuration.

**Since:** 5.0.0(12)

#### Rcp_DnsRuleType

```
typedef enum Rcp_DnsRuleType Rcp_DnsRuleType
```

**Description**

DNS rule type in [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule).

**Since:** 5.0.0(12)

#### Rcp_DnsServers

```
typedef struct Rcp_DnsServers Rcp_DnsServers
```

**Description**

DNS server, which is one of the types defined in [Rcp_DnsConfiguration.dnsRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration#dnsrules).

**Since:** 5.0.0(12)

#### Rcp_DynamicDnsRuleFunction

```
typedef Rcp_IpAddress*(* Rcp_DynamicDnsRuleFunction) (const char *host, uint16_t port)
```

**Description**

Function that can directly return an IP address based on the host name and port number. It is used for dynamic DNS resolution.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| host | Host name. |
| port | Port number. |

**Returns:**

**Rcp_IpAddress**: pointer to [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address). The IP address is matched based on the host name and port number.

#### Rcp_EventsHandler

```
typedef struct Rcp_EventsHandler Rcp_EventsHandler
```

**Description**

Callback function for listening for various HTTP events.

**Since:** 5.0.0(12)

#### Rcp_ExclusionFunction

```
typedef bool(* Rcp_ExclusionFunction) (const char *url)
```

**Description**

Pointer to the function for determining whether a host uses a proxy. The value **true** indicates that a proxy is used, and the value **false** indicates that no proxy is used.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| url | URL of a request. |

**Returns:**

A Boolean value indicating that whether to use a proxy server. The options are **true** (yes) and **false** (no).

#### Rcp_Exclusions

```
typedef struct Rcp_Exclusions Rcp_Exclusions
```

**Description**

URLs excluded from proxy processing.

If [Rcp_Request.url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#url) matches a pattern defined in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions), [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) will not go through proxy processing.

**Since:** 5.0.0(12)

#### Rcp_ExclusionsValueType

```
typedef enum Rcp_ExclusionsValueType Rcp_ExclusionsValueType
```

**Description**

Data type in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions).

**Since:** 5.0.0(12)

#### Rcp_Form

```
typedef struct Rcp_Form Rcp_Form
```

**Description**

Simple form data.

**Since:** 5.0.0(12)

#### Rcp_FormFieldFileValue

```
typedef struct Rcp_FormFieldFileValue Rcp_FormFieldFileValue
```

**Description**

Form field file value.

**Since:** 5.0.0(12)

#### Rcp_FormFieldValue

```
typedef struct Rcp_FormFieldValue Rcp_FormFieldValue
```

**Description**

Simple form data field value. For details, please refer to [Rcp_Form](#rcp_form) and [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value).

**Since:** 5.0.0(12)

#### Rcp_FormValueType

```
typedef enum Rcp_FormValueType Rcp_FormValueType
```

**Description**

Form value type.

**Since:** 5.0.0(12)

#### Rcp_GetDataCallback

```
typedef int(* Rcp_GetDataCallback) (char *out, uint32_t size)
```

**Description**

Data obtained through a callback function. This callback is used when the API needs to send the next part of the data to the server.

This callback function can be used in [Rcp_FormFieldFileValue.contentOrPathOrCb](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value#contentorpathorcb) and [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| out | Output data. |
| size | Data size. |

**Returns:**

**-1** if an error occurs and **0** if the transmission stops. The return value is an integer.

#### Rcp_HeaderEntry

```
typedef struct Rcp_HeaderEntry Rcp_HeaderEntry
```

**Description**

All key-value pairs in the request or response header.

**Since:** 5.0.0(12)

#### Rcp_Headers

```
typedef struct Rcp_Headers Rcp_Headers
```

**Description**

Header of a request or response.

**Since:** 5.0.0(12)

#### Rcp_HeaderValue

```
typedef struct Rcp_HeaderValue Rcp_HeaderValue
```

**Description**

Value type of a mapped value in a request or response header.

**Since:** 5.0.0(12)

#### Rcp_InfoToCollect

```
typedef struct Rcp_InfoToCollect Rcp_InfoToCollect
```

**Description**

Request processing events to be collected. You can check the response object for collected events.

**Since:** 5.0.0(12)

#### Rcp_Interceptor

```
typedef struct Rcp_Interceptor Rcp_Interceptor
```

**Description**

Asynchronous interceptor.

**Since:** 5.0.0(12)

#### Rcp_InterceptorArray

```
typedef struct Rcp_InterceptorArray Rcp_InterceptorArray
```

**Description**

Asynchronous interceptor array.

**Since:** 5.0.0(12)

#### Rcp_IpAddress

```
typedef struct Rcp_IpAddress Rcp_IpAddress
```

**Description**

IP address group used by the static DNS rule [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item).

**Since:** 5.0.0(12)

#### Rcp_IpAndPort

```
typedef struct Rcp_IpAndPort Rcp_IpAndPort
```

**Description**

IP address and port number of a DNS server, which will be used in [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers).

**Since:** 5.0.0(12)

#### Rcp_MultipartForm

```
typedef struct Rcp_MultipartForm Rcp_MultipartForm
```

**Description**

Multi-part form data.

**Since:** 5.0.0(12)

#### Rcp_MultipartFormFieldValue

```
typedef struct Rcp_MultipartFormFieldValue Rcp_MultipartFormFieldValue
```

**Description**

Multi-part form field value, which will be used in [Rcp_MultipartForm](#rcp_multipartform).

**Since:** 5.0.0(12)

#### Rcp_MultipartValueType

```
typedef enum Rcp_MultipartValueType Rcp_MultipartValueType
```

**Description**

Multi-part form value type, which is used to distinguish the data used in [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value).

**Since:** 5.0.0(12)

#### Rcp_OnDataReceiveCallback

```
typedef struct Rcp_OnDataReceiveCallback Rcp_OnDataReceiveCallback
```

**Description**

Callback triggered upon data receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

#### Rcp_OnDataReceiveCallbackFunc

```
typedef size_t(* Rcp_OnDataReceiveCallbackFunc) (void *usrObject, const char *data)
```

**Description**

Callback function triggered when a response body is returned.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |
| data | Response body. |

**Returns:**

size_t, which indicates the length of the response body.

#### Rcp_OnBinaryReceiveCallback

```
typedef struct Rcp_OnBinaryReceiveCallback Rcp_OnBinaryReceiveCallback
```

**Description**

Callback function for receiving binary data in a response.

**Since:** 5.0.1(13)

#### Rcp_OnBinaryReceiveCallbackFunc

```
typedef size_t(* Rcp_OnBinaryReceiveCallbackFunc) (void *usrObject, Rcp_Buffer *buffer)
```

**Description**

Defines the binary data callback function triggered when a response body is returned. The callback point is the same as [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration). If the callback function is configured, it will substitute [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) configured in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration) for receiving data of the character type.

**Since:** 5.0.1(13)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |
| buffer | Binary data in the response body. |

**Returns:**

size_t, which indicates length of the binary data in the response body.

#### Rcp_OnStatusCodeReceiveCallback

```
typedef struct Rcp_OnStatusCodeReceiveCallback Rcp_OnStatusCodeReceiveCallback
```

**Description**

Callback function used to receive a response status code.

**Since:** 6.0.1(21)

#### Rcp_OnStatusCodeReceiveCallbackFunc

```
typedef void (*Rcp_OnStatusCodeReceiveCallbackFunc) (void *usrObject, uint32_t statusCode)
```

**Description**

Callback function triggered when a response status code is returned.

**Since:** 6.0.1(21)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |
| statusCode | Response status code. |

#### Rcp_OnHeaderReceiveCallback

```
typedef struct Rcp_OnHeaderReceiveCallback Rcp_OnHeaderReceiveCallback
```

**Description**

Callback triggered upon header receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

#### Rcp_OnHeaderReceiveCallbackFunc

```
typedef void(* Rcp_OnHeaderReceiveCallbackFunc) (void *usrObject, Rcp_Headers *headers)
```

**Description**

Callback function triggered when all requests are received.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |
| headers | Received request header, which points to [Rcp_Headers](#rcp_headers). |

#### Rcp_OnProgressCallback

```
typedef struct Rcp_OnProgressCallback Rcp_OnProgressCallback
```

**Description**

Callback triggered upon data transmission events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

#### Rcp_OnProgressCallbackFunc

```
typedef void(* Rcp_OnProgressCallbackFunc) (void *usrObject, uint64_t totalSize, uint64_t transferredSize)
```

**Description**

Callback function triggered during request/response data transmission.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |
| totalSize | Total data size. |
| transferredSize | Size of transferred data. |

#### Rcp_OnVoidCallback

```
typedef struct Rcp_OnVoidCallback Rcp_OnVoidCallback
```

**Description**

Callback triggered upon transmigration ending or cancellation events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

#### Rcp_OnVoidCallbackFunc

```
typedef void(* Rcp_OnVoidCallbackFunc) (void *usrObject)
```

**Description**

Callback function for listening on DataEnd and Canceled events of requests.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| usrObject | Custom object. |

#### Rcp_PathPreference

```
typedef enum Rcp_PathPreference Rcp_PathPreference
```

**Description**

Request path preferences.

The configuration is only for system reference and the final path is determined by the system.

**Since:** 5.0.0(12)

#### Rcp_ProxyConfiguration

```
typedef struct Rcp_ProxyConfiguration Rcp_ProxyConfiguration
```

**Description**

Proxy configuration.

**Since:** 5.0.0(12)

#### Rcp_ProxyTunnelMode

```
typedef enum Rcp_ProxyTunnelMode Rcp_ProxyTunnelMode
```

**Description**

Indicates when a proxy tunnel needs to be established. Tunneling, or tunnel transmission, is a process where an HTTP CONNECT request is sent to a proxy server, instructing it to establish a connection to the remote host of a specified port number. Once this connection is set up, all subsequent traffic is routed through the proxy. The value **auto** indicates that a tunnel will be created for HTTPS traffic but not for HTTP traffic. The value **always** indicates that tunneling is enabled for all traffic.

**Since:** 5.0.0(12)

#### Rcp_ProxyType

```
typedef enum Rcp_ProxyType Rcp_ProxyType
```

**Description**

Proxy type, which will be used to determine which proxy configuration will be used.

**Since:** 5.0.0(12)

#### Rcp_RemoteValidationType

```
typedef enum Rcp_RemoteValidationType Rcp_RemoteValidationType
```

**Description**

Remote server validation type.

It is used to specify the CA used to verify the identity of the remote server and is described in [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration).

**Since:** 5.0.0(12)

#### Rcp_Request

```
typedef struct Rcp_Request Rcp_Request
```

**Description**

Network request.

**Since:** 5.0.0(12)

#### Rcp_FormOrder

```
typedef struct Rcp_FormOrder Rcp_FormOrder
```

**Description**

Sequence in which key-value pairs in the form are sent.

**Since:** 26.0.0

#### Rcp_RequestContent

```
typedef struct Rcp_RequestContent Rcp_RequestContent
```

**Description**

Request content.

**Since:** 5.0.0(12)

#### Rcp_RequestCookieEntry

```
typedef struct Rcp_RequestCookieEntry Rcp_RequestCookieEntry
```

**Description**

All cookie key-value pairs in the request.

**Since:** 5.0.0(12)

#### Rcp_RequestCookies

```
typedef struct Rcp_RequestCookies Rcp_RequestCookies
```

**Description**

Request cookies.

You can specify all cookies you need in an object, for example, {'name1':'value1','name2':'value2'}.

**Since:** 5.0.0(12)

#### Rcp_RequestHandler

```
typedef struct Rcp_RequestHandler Rcp_RequestHandler
```

**Description**

Asynchronous handler associated with [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor).

**Since:** 5.0.0(12)

#### Rcp_Response

```
typedef struct Rcp_Response Rcp_Response
```

**Description**

Response to a network request.

**Since:** 5.0.0(12)

#### Rcp_ResponseCallback

```
typedef void(* Rcp_ResponseCallback) (void *usrCtx, Rcp_Response *response, uint32_t errCode)
```

**Description**

Pointer to the response callback function.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| usrCtx | User context. |
| response | Response to the request, which points to [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response). |
| errCode | [out]: common error codes. **0**: Successful. [1007900001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900001-unsupported-protocol): Unsupported protocol. [1007900003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900003-invalid-url-format): Invalid URL format or missing URL. [1007900005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900005-failed-to-resolve-the-domain-name-of-the-proxy-server): Unable to resolve the proxy name. [1007900006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900006-domain-name-resolution-failed): Unable to resolve the host name. [1007900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900007-unable-to-connect-to-the-server): Unable to connect to the server. [1007900008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900008-invalid-data-returned-by-the-server): Abnormal server response. [1007900009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900009-access-to-remote-resources-denied): Access to a remote resource was rejected. [1007900016](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900016-http2-framing-layer-error): An HTTP/2-frame error occurred. [1007900018](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900018-incomplete-data-returned-by-the-server): A part of the file has been transmitted. [1007900025](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900025-upload-failure): Upload failed. [1007900026](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900026-failed-to-open-or-read-local-data-from-a-file-or-app): Failed to open or read local data from a file or app. [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory): Insufficient memory. [1007900028](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900028-operation-timeout): The timeout interval has expired. [1007900047](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900047-redirections-reached-the-maximum): The number of redirections has reached the maximum. [1007900052](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900052-nothing-returned-from-server): No data returned from the server. [1007900055](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900055-failed-to-send-network-data): Failed to send data to the peer. [1007900056](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900056-failed-to-receive-network-data): Failed to receive data from the peer. [1007900058](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900058-local-ssl-certificate-error): Invalid local SSL certificate. [1007900059](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900059-unable-to-use-the-specified-ssl-password): Unable to use the specified SSL key. [1007900060](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900060-incorrect-ssl-certificate-or-ssh-key-of-the-remote-server): The SSL peer certificate or SSH remote key is invalid. [1007900061](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900061-unrecognized-or-incorrect-http-encoding-format): The HTTP content or transport encoding cannot be identified or is incorrect. [1007900063](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900063-maximum-file-size-exceeded): The file size exceeded the maximum. [1007900070](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900070-insufficient-disk-space-of-the-server): The disk is full or the allocated quota is used up. [1007900073](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900073-uploaded-file-already-exists): The remote file already exists. [1007900077](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900077-no-ssl-ca-certificate-or-access-permission): Invalid SSL CA certificate . [1007900078](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900078-url-requested-file-not-found): Cannot find the remote file. [1007900992](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900992-request-canceled): The request has been canceled. [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed): The session is closed or invalid. [1007900094](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900094-identity-verification-failed): The identity verification function returned an error. [1007900201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900201-plaintext-based-transmission-not-allowed): Plaintext transmission is not allowed. This error code is supported since version 6.1.0(23). [1007900995](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900995-failed-to-obtain-the-system-proxy): Failed to obtain the system proxy. [1007900996](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900996-unsupported-proxy-type): The proxy type is not supported. [1007900997](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900997-invalid-content-type): Invalid content type. [1007900998](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900998-unsupported-request-method): The method is not supported. [1007900999](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900999-internal-error): Internal error. Other error codes are in the format of 1007900000 + Curl error code. For more error codes, please refer to [Curl error codes](https://curl.se/libcurl/c/libcurl-errors.html). |

#### Rcp_ResponseCallbackObject

```
typedef struct Rcp_ResponseCallbackObject Rcp_ResponseCallbackObject
```

**Description**

Response callback struct.

**Since:** 5.0.0(12)

#### Rcp_ResponseCookies

```
typedef struct Rcp_ResponseCookies Rcp_ResponseCookies
```

**Description**

Response cookies.

**Since:** 5.0.0(12)

#### Rcp_SecurityConfiguration

```
typedef struct Rcp_SecurityConfiguration Rcp_SecurityConfiguration
```

**Description**

Request security configuration.

**Since:** 5.0.0(12)

#### Rcp_ServerAuthentication

```
typedef struct Rcp_ServerAuthentication Rcp_ServerAuthentication
```

**Description**

Server identity verification information.

**Since:** 5.0.0(12)

#### Rcp_Session

```
typedef struct Rcp_Session Rcp_Session
```

**Description**

Session.

**Since:** 5.0.0(12)

#### Rcp_SessionConfiguration

```
typedef struct Rcp_SessionConfiguration Rcp_SessionConfiguration
```

**Description**

Session configuration.

**Since:** 5.0.0(12)

#### Rcp_SessionListener

```
typedef struct Rcp_SessionListener Rcp_SessionListener
```

**Description**

Callback function for listening on session closing or cancellation events.

**Since:** 5.0.0(12)

#### Rcp_SessionType

```
typedef enum Rcp_SessionType Rcp_SessionType
```

**Description**

Session type.

**Since:** 5.0.0(12)

#### Rcp_StaticDnsRule

```
typedef struct Rcp_StaticDnsRule Rcp_StaticDnsRule
```

**Description**

Static DNS rule.

**Since:** 5.0.0(12)

#### Rcp_StaticDnsRuleItem

```
typedef struct Rcp_StaticDnsRuleItem Rcp_StaticDnsRuleItem
```

**Description**

Description about a single static DNS rule.

**Since:** 5.0.0(12)

#### Rcp_StatusCode

```
typedef enum Rcp_StatusCode Rcp_StatusCode
```

**Description**

Status code of the request response.

**Since:** 5.0.0(12)

#### Rcp_SyncInterceptor

```
typedef struct Rcp_SyncInterceptor Rcp_SyncInterceptor
```

**Description**

Synchronous interceptor.

**Since:** 5.0.0(12)

#### Rcp_SyncInterceptorArray

```
typedef struct Rcp_SyncInterceptorArray Rcp_SyncInterceptorArray
```

**Description**

Synchronous interceptor array.

**Since:** 5.0.0(12)

#### Rcp_SyncRequestHandler

```
typedef struct Rcp_SyncRequestHandler Rcp_SyncRequestHandler
```

**Description**

Synchronous handler associated with [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor).

**Since:** 5.0.0(12)

#### Rcp_TimeInfo

```
typedef struct Rcp_TimeInfo Rcp_TimeInfo
```

**Description**

Response timer information.

It will be collected in [Rcp_Response.timeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response#timeinfo). [Rcp_TracingConfiguration.collectTimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration#collecttimeinfo) specifies whether to collect the information.

**Since:** 5.0.0(12)

#### Rcp_Timeout

```
typedef struct Rcp_Timeout Rcp_Timeout
```

**Description**

Request timeout configuration.

**Since:** 5.0.0(12)

#### Rcp_TracingConfiguration

```
typedef struct Rcp_TracingConfiguration Rcp_TracingConfiguration
```

**Description**

Request tracing configuration.

**Since:** 5.0.0(12)

#### Rcp_TransferConfiguration

```
typedef struct Rcp_TransferConfiguration Rcp_TransferConfiguration
```

**Description**

Transmission configuration.

**Since:** 5.0.0(12)

#### Rcp_TransferRange

```
typedef struct Rcp_TransferRange Rcp_TransferRange
```

**Description**

HTTP transmission range. This configuration will be converted into the HTTP Range header. An HTTP request with such a header requires the server to return only a part of the HTTP response.

**Since:** 5.0.0(12)

#### Rcp_Urls

```
typedef struct Rcp_Urls Rcp_Urls
```

**Description**

URLs, which are used to determine whether a host is using a proxy.

**Since:** 5.0.0(12)

#### Rcp_WebProxy

```
typedef struct Rcp_WebProxy Rcp_WebProxy
```

**Description**

Custom proxy configuration.

**Since:** 5.0.0(12)

#### Rcp_OnGetDataCallback

```
typedef struct Rcp_OnGetDataCallback  Rcp_OnGetDataCallback
```

**Description**

Callback used to obtain data.

**Since:** 26.0.0

#### Rcp_GetDataCallbackFunc

```
typedef size_t(* Rcp_GetDataCallbackFunc) (void *userObject, uint8_t *outData, size_t size)
```

**Description**

Callback function used to obtain data.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| userObject | Custom object. |
| outData | Buffer for outputting data. |
| size | Buffer length. |

**Returns:**

Length of the data to be sent (size_t).

#### Rcp_QuicConn

```
typedef void Rcp_QuicConn
```

**Description**

Type of a QUIC connection instance.

**Since:** 26.0.0

#### Rcp_QuicSession

```
typedef void Rcp_QuicSession
```

**Description**

Type of a QUIC session, which can manage multiple connection instances.

**Since:** 26.0.0

#### Rcp_QuicSlist

```
typedef struct Rcp_QuicSlist Rcp_QuicSlist
```

**Description**

Data structure of linked list data.

**Since:** 26.0.0

#### Rcp_QuicIpAddress

```
typedef struct Rcp_QuicIpAddress Rcp_QuicIpAddress
```

**Description**

Data structure used to store IP addresses.

**Since:** 26.0.0

#### Rcp_QuicDynamicDnsRuleFunction

```
typedef Rcp_QuicIpAddress (*Rcp_QuicDynamicDnsRuleFunction)(Rcp_QuicConn *conn, void *userObject, const char *host, uint16_t port)
```

**Description**

Custom DNS resolution callback function, which returns the IP address based on the host name and port number.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| host | Host name in the request. |
| port | Port number in the request. |

**Returns:**

[Rcp_QuicIpAddress](#rcp_quicipaddress), which indicates the IP address resolved based on the host name and port number.

#### Rcp_QuicIoVec

```
typedef struct Rcp_QuicIoVec Rcp_QuicIoVec
```

**Description**

Data structure used to store binary content.

**Since:** 26.0.0

#### Rcp_QuicStreamData

```
typedef struct Rcp_QuicStreamData Rcp_QuicStreamData
```

**Description**

Storage structure used to receive streaming data in a QUIC connection.

**Since:** 26.0.0

#### Rcp_QuicConnectionOnCertAuthority

```
typedef Rcp_QuicErrorCode (*Rcp_QuicConnectionOnCertAuthority)(Rcp_QuicConn *conn, void *userObject, const unsigned char *const *certs, const size_t *certLens, size_t certsCount)
```

**Description**

Certificate verification callback function, which is used for custom verification of the peer end's certificate during QUIC connection establishment.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| certs | X.509 certificates, in DER format. |
| certLens | Array of certificate lengths. |
| certsCount | Number of certificates. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): custom certificate verification result. If the value is **RCP_QUIC_ERROR_CODE_SUCCESS**, the verification is successful. Other values indicate that the verification fails.

#### Rcp_QuicConnectionOnSessionTicketUpdate

```
typedef void (*Rcp_QuicConnectionOnSessionTicketUpdate)(Rcp_QuicConn *conn, void *userObject, const char *sessionTicket, size_t length)
```

**Description**

QUIC session ticket update callback function, which is triggered when the ticket is updated in a QUIC session, returning the new ticket.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| sessionTicket | Content of a QUIC session ticket. |
| length | Length of the session ticket. |

#### Rcp_QuicConnectionOnConnected

```
typedef void (*Rcp_QuicConnectionOnConnected)(Rcp_QuicConn *conn, void *userObject)
```

**Description**

QUIC connection success callback function, which is triggered when a QUIC connection is successfully established.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |

#### Rcp_QuicConnectionOnError

```
typedef void (*Rcp_QuicConnectionOnError)(Rcp_QuicConn *conn, void *userObject, Rcp_QuicErrorCode errCode, const char *errDetail)
```

**Description**

QUIC connection failure callback function, which is triggered when a QUIC connection fails to be established, returning the failure cause.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| errCode | Error code indicating that a QUIC connection fails to be established. |
| errDetail | Error details. |

#### Rcp_QuicConnectionOnClosed

```
typedef void (*Rcp_QuicConnectionOnClosed)(Rcp_QuicConn *conn, void *userObject)
```

**Description**

QUIC connection close callback function, which is triggered when a QUIC connection is closed, returning a notification.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |

#### Rcp_QuicConnectionOnStreamInbound

```
typedef void (*Rcp_QuicConnectionOnStreamInbound)(Rcp_QuicConn *conn, void *userObject, uint64_t streamId)
```

**Description**

QUIC inbound stream callback function, which is triggered when the peer end creates a stream in a QUIC connection. It handles the stream and sets the stream options and callback.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| streamId | ID of an inbound stream. |

#### Rcp_QuicStreamOnEvent

```
typedef void (*Rcp_QuicStreamOnEvent)(Rcp_QuicConn *conn, void *userObject, uint64_t streamId, Rcp_QuicErrorCode errCode, const char *errDetail)
```

**Description**

QUIC stream event callback function, which is triggered when an event occurs in a stream in a QUIC connection. It handles the stream status change and errors.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| streamId | ID of an inbound stream. |
| errCode | Error code indicating that a QUIC connection fails to be established. |
| errDetail | Error details. |

#### Rcp_QuicStreamOnReceiveData

```
typedef uint64_t (*Rcp_QuicStreamOnReceiveData)(Rcp_QuicConn *conn, void *userObject, uint64_t streamId, const Rcp_QuicStreamData *streamData)
```

**Description**

QUIC stream data receiving callback function, which is triggered when stream data is received in a QUIC connection. It processes the received data.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| userObject | Custom object. |
| streamId | ID of a QUIC stream. |
| streamData | QUIC stream data. |

**Returns:**

uint64_t: number of bytes received in a QUIC stream.

#### Enum Description

#### Rcp_AuthenticationType

```
enum Rcp_AuthenticationType
```

**Description**

Enumeration type, which indicates the server identity verification type. If the type is not set, negotiation with the server is required.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_AUTHENTICATION_AUTO | Automatic. |
| RCP_AUTHENTICATION_BASIC | Basic. |
| RCP_AUTHENTICATION_NTLM | NTLM. |
| RCP_AUTHENTICATION_DIGEST | DIGEST. |

#### Rcp_CertType

```
enum Rcp_CertType
```

**Description**

Client certificate type.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_CERT_PEM | PEM certificate. |
| RCP_CERT_DER | DER certificate. |
| RCP_CERT_P12 | P12 certificate. |

#### Rcp_ContentOrPathOrCallbackType

```
enum Rcp_ContentOrPathOrCallbackType
```

**Description**

Content, path, or callback type, which is used to distinguish the data used in [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_FILE_VALUE_TYPE_CONTENT | Content. |
| RCP_FILE_VALUE_TYPE_PATH | Path. |
| RCP_FILE_VALUE_TYPE_CALLBACK | Callback. |

#### Rcp_ContentType

```
enum Rcp_ContentType
```

**Description**

Content type in [Rcp_RequestContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_CONTENT_TYPE_STRING | Text. |
| RCP_CONTENT_TYPE_FORM | Simple form. |
| RCP_CONTENT_TYPE_MULTIPARTFORM | Multi-part form. |
| RCP_CONTENT_TYPE_GETCALLBACK | Callback function. |

#### Rcp_DebugEvent

```
enum Rcp_DebugEvent
```

**Description**

Debugging event type.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_DEBUG_EVENT_TEXT | Text event. |
| RCP_DEBUG_EVENT_HEADER_IN | Header transfer-in event. |
| RCP_DEBUG_EVENT_HEADER_OUT | Header transfer-out event. |
| RCP_DEBUG_EVENT_DATA_IN | Data transfer-in event. |
| RCP_DEBUG_EVENT_DATA_OUT | Data transfer-out event. |
| RCP_DEBUG_EVENT_SSL_DATA_IN | SSL/TLS transfer-in event. |
| RCP_DEBUG_EVENT_SSL_DATA_OUT | SSL/TLS transfer-out event. |

#### Rcp_DnsRuleType

```
enum Rcp_DnsRuleType
```

**Description**

DNS rule type in [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_DNS_RULE_DNS_SERVERS | DNS server. |
| RCP_DNS_RULE_STATIC | Static DNS rule. |
| RCP_DNS_RULE_DYNAMIC | Dynamic DNS rule. |

#### Rcp_ExclusionsValueType

```
enum Rcp_ExclusionsValueType
```

**Description**

Data type in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_EXCLUSION_USE_URL_ARRAY | URLs are used in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions). |
| RCP_EXCLUSION_USE_CALLBACK | The callback function [Rcp_ExclusionFunction](#rcp_exclusionfunction) is used in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions). |

#### Rcp_FormValueType

```
enum Rcp_FormValueType
```

**Description**

Form value type.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_FORM_VALUE_TYPE_INT32 | Int32 data. |
| RCP_FORM_VALUE_TYPE_INT64 | Int64 data. |
| RCP_FORM_VALUE_TYPE_BOOL | Boolean value. |
| RCP_FORM_VALUE_TYPE_STRING | String. |
| RCP_FORM_VALUE_TYPE_DOUBLE | Double value. |

#### Rcp_MultipartValueType

```
enum Rcp_MultipartValueType
```

**Description**

Multi-part form value type, which is used to distinguish the data used in [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_TYPE_FORM_FIELD_VALUE | [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value). |
| RCP_TYPE_FORM_FIELD_FILE_VALUE | [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value). |

#### Rcp_PathPreference

```
enum Rcp_PathPreference
```

**Description**

Request path preferences.

The configuration is only for system reference and the final path is determined by the system.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_PATH_PREFERENCE_AUTO | Automatic. |
| RCP_PATH_PREFERENCE_WIFI | Wi-Fi network preferred. |
| RCP_PATH_PREFERENCE_CELLULAR | Cellular network preferred. |

#### Rcp_ProxyTunnelMode

```
enum Rcp_ProxyTunnelMode
```

**Description**

Indicates when a proxy tunnel needs to be established. Tunneling, or tunnel transmission, is a process where an HTTP CONNECT request is sent to a proxy server, instructing it to establish a connection to the remote host of a specified port number. Once this connection is set up, all subsequent traffic is routed through the proxy. The value **auto** indicates that a tunnel will be created for HTTPS traffic but not for HTTP traffic. The value **always** indicates that tunneling is enabled for all traffic.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_PROXY_TUNNEL_AUTO | Automatic. |
| RCP_PROXY_TUNNEL_ALWAYS | Tunneling is enabled for all traffic. |

#### Rcp_ProxyType

```
enum Rcp_ProxyType
```

**Description**

Proxy type, which will be used to determine which proxy configuration will be used.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_PROXY_SYSTEM | System proxy. |
| RCP_PROXY_CUSTOM | Custom proxy. If this option is selected, [Rcp_ProxyConfiguration.customProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___proxy_configuration#customproxy) will be resolved. |
| RCP_PROXY_NO_PROXY | No proxy. |

#### Rcp_RemoteValidationType

```
enum Rcp_RemoteValidationType
```

**Description**

Remote server validation type.

It is used to specify the CA used to verify the identity of the remote server and is described in [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___security_configuration).

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_REMOTE_VALIDATION_SYSTEM | System verification. |
| RCP_REMOTE_VALIDATION_SKIP | Verification skipped. |
| RCP_REMOTE_VALIDATION_CERTIFICATE_AUTHORITY | CA verification. |

#### Rcp_SessionType

```
enum Rcp_SessionType
```

**Description**

Session type.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_SESSION_TYPE_HTTP = 0 | HTTP session. |
| RCP_SESSION_TYPE_MAX = 100 | Session represented by the maximum value of **Rcp_SessionType**. |

#### Rcp_StatusCode

```
enum Rcp_StatusCode
```

**Description**

Status code of the request response.

**Since:** 5.0.0(12)

| Enumerated Value | Description |
| --- | --- |
| RCP_NONE = 0 | This value is used by default. |
| RCP_OK = 200 | The request is successful. |
| RCP_CREATED = 201 | The request has been successfully sent and a new resource is created. |
| RCP_ACCEPTED = 202 | The request has been received but has not been processed. |
| RCP_NOT_AUTHORITATIVE = 203 | The returned information is not authoritative. |
| RCP_NO_CONTENT = 204 | The request is successful, but no content is returned. |
| RCP_RESET= 205 | The request has been successfully processed, but the content needs to be reset. |
| RCP_PARTIAL = 206 | Partial content is requested successfully. |
| RCP_MULTI_CHOICE = 300 | The server supports multiple handling types for the request. |
| RCP_MOVED_PERMANENTLY = 301 | The resource is moved permanently. |
| RCP_MOVED_TEMPORARILY = 302 | The resource is moved temporarily. |
| RCP_SEE_OTHER = 303 | Retrieve the content from another location. |
| RCP_NOT_MODIFIED = 304 | The resource is not modified. |
| RCP_USE_PROXY = 305 | The requested resource can only be accessed through the proxy. |
| RCP_BAD_REQUEST = 400 | Request syntax error. |
| RCP_UNAUTHORIZED = 401 | Permission not granted. |
| RCP_PAYMENT_REQUIRED = 402 | A payment is required. |
| RCP_FORBIDDEN = 403 | Access denied. |
| RCP_NOT_FOUND = 404 | The resource is not found. |
| RCP_BAD_METHOD = 405 | The method is not allowed. |
| RCP_NOT_ACCEPTABLE = 406 | Not acceptable. |
| RCP_PROXY_AUTH = 407 | Proxy authorization is required. |
| RCP_CLIENT_TIMEOUT = 408 | Request timeout. |
| RCP_CONFLICT = 409 | A conflict occurred. |
| RCP_GONE = 410 | The resource has been permanently deleted. |
| RCP_LENGTH_REQUIRED = 411 | A valid length is required. |
| RCP_PRECON_FAILED = 412 | Prerequisites are not met. |
| RCP_ENTITY_TOO_LARGE = 413 | The request entity is too large. |
| RCP_REQ_TOO_LONG = 414 | The request URI is too long. |
| RCP_UNSUPPORTED_TYPE = 415 | Unsupported media type. |
| RCP_INTERNAL_ERROR = 500 | Internal server error. |
| RCP_NOT_IMPLEMENTED = 501 | Not implemented yet. |
| RCP_BAD_GATEWAY = 502 | Gateway error. |
| RCP_UNAVAILABLE = 503 | Service unavailable. |
| RCP_GATEWAY_TIMEOUT = 504 | The gateway timed out. |
| RCP_VERSION = 505 | Unsupported HTTP version. |

#### RCP_QuicIpResolve

```
enum RCP_QuicIpResolve
```

**Description**

IP address resolution type used for DNS requests.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_IP_RESOLVE_WHATEVER = 0 | IPv4 or IPv6 address. This value is used by default. |
| RCP_QUIC_IP_RESOLVE_V4 | IPv4 address only. |
| RCP_QUIC_IP_RESOLVE_V6 | IPv6 address only. |

#### Rcp_QuicConnOpt

```
enum Rcp_QuicConnOpt
```

**Description**

QUIC connection option type, which is used to configure connection parameters and callbacks.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_CONN_IP_ADDRESS = 0 | IP address used to establish a QUIC connection. |
| RCP_QUIC_CONN_IP_RESOLVE = 1 | IP address type used to establish a TCP connection. |
| RCP_QUIC_CONN_DNS_FUNCTION = 2 | Custom DNS resolution function. |
| RCP_QUIC_CONN_ON_CONNECTED_FUNCTION = 3 | Callback function used when a QUIC connection is successfully established. |
| RCP_QUIC_CONN_ON_ERROR_FUNCTION = 4 | Callback function used when an error occurs during a QUIC connection. |
| RCP_QUIC_CONN_ON_CLOSED_FUNCTION = 5 | Callback function used when a QUIC connection is closed. |
| RCP_QUIC_CONN_STREAM_INBOUND_FUNCTION = 6 | Callback function used when a QUIC connection receives an inbound stream. |
| RCP_QUIC_CONN_CONNECT_TIMEOUT_MS = 7 | Timeout interval (in milliseconds) of a QUIC connection. |
| RCP_QUIC_CONN_IDLE_TIMEOUT_MS = 8 | Idle timeout interval (in milliseconds) of a QUIC connection. |
| RCP_QUIC_TLS_CERT_AUTHORITY_FUNCTION = 1000 | Callback function used for certificate verification of a QUIC connection. |
| RCP_QUIC_TLS_CERT_AUTHORITY_CONTENT = 1001 | CA certificate used for verifying the peer end in a QUIC connection. |
| RCP_QUIC_TLS_SESSION_TICKET_UPDATE_FUNCTION = 1002 | Callback function used for QUIC session ticket update. |
| RCP_QUIC_TLS_SESSION_TICKET_CONTENT = 1003 | Content of a QUIC session ticket. |
| RCP_QUIC_TP_INITIAL_MAX_BIDIRECTIONAL_STREAMS = 2000 | Initial maximum number of bidirectional streams of a QUIC connection. |
| RCP_QUIC_TP_INITIAL_MAX_DATA = 2001 | Initial maximum transmission data volume of a QUIC connection. |
| RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_BIDIRECTIONAL_LOCAL = 2002 | Initial maximum local data volume of bidirectional streams of a QUIC connection. |
| RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_BIDIRECTIONAL_REMOTE = 2003 | Initial maximum remote data volume of bidirectional streams of a QUIC connection. |
| RCP_QUIC_TP_INITIAL_MAX_STREAMDATA_UNIDIRECTIONAL = 2004 | Initial maximum data volume of unidirectional streams of a QUIC connection. |
| RCP_QUIC_TP_INITIAL_MAX_UNIDIRECTIONAL_STREAMS = 2005 | Initial maximum number of unidirectional streams of a QUIC connection. |

#### Rcp_QuicStreamOpt

```
enum Rcp_QuicStreamOpt
```

**Description**

QUIC stream option type, which is used to configure connection parameters and callbacks.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_STREAM_EVENT_FUNCTION = 0 | Callback function triggered when a QUIC stream event occurs. |
| RCP_QUIC_STREAM_DATA_FUNCTION = 1 | Callback function triggered when QUIC stream data is received. |
| RCP_QUIC_INBOUND_STREAM_USER_OBJECT = 2 | User object of inbound QUIC streams. |
| RCP_QUIC_STREAM_SND_BUFFER_SIZE_KB = 3 | Size of the QUIC stream sending buffer, in KB. |

#### Rcp_QuicConnInfo

```
enum Rcp_QuicConnInfo
```

**Description**

Type of QUIC connection information, which is used to query connection information.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_INFO_CONN_GET_LOCALADDR = 0 | Obtains the local IP address in a QUIC connection. |
| RCP_INFO_CONN_GET_PEERADDR = 1 | Obtains the peer IP address in a QUIC connection. |
| RCP_INFO_CONN_DNS_TIME_MS = 2 | Obtains the DNS resolution time (in milliseconds) in a QUIC connection. |
| RCP_INFO_CONN_CONNECT_TIME_MS = 3 | Obtains the connection time (in milliseconds) in a QUIC connection. |
| RCP_INFO_CONN_SCID = 4 | Obtains the source connection ID (CID) in a QUIC connection. |
| RCP_INFO_CONN_DCID = 5 | Obtains the destination connection ID (CID) in a QUIC connection. |

#### Rcp_QuicStreamInfo

```
enum Rcp_QuicStreamInfo
```

**Description**

Type of QUIC stream information, which is used to query stream information.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_INFO_STREAM_SND_BUFFER_SIZE_KB = 0 | Obtains the size of the QUIC stream sending buffer, in KB. |

#### Rcp_QuicErrorCode

```
enum Rcp_QuicErrorCode
```

**Description**

Error code that may be reported for a QUIC request.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_ERROR_CODE_SUCCESS = 0 | Operation successful. |
| RCP_QUIC_PERMISSION_DENIED = 201 | Permission denied. The ohos.permission.INTERNET permission is required. |
| RCP_QUIC_ERROR_CODE_FAILED = 1007920001 | A QUIC-related operation failed. |
| RCP_QUIC_ERROR_CODE_INVALID_PARAM = 1007920002 | Invalid parameter. |
| RCP_QUIC_ERROR_CODE_INVALID_STATE = 1007920003 | Invalid connection status. This operation is not allowed in the current status. |
| RCP_QUIC_ERROR_CODE_OUT_OF_MEM = 1007920004 | Failed to allocate the required memory due to insufficient memory. |
| RCP_QUIC_ERROR_CODE_CLOSE_FROM_PEER = 1007920005 | The QUIC connection is closed by the peer end. |
| RCP_QUIC_ERROR_CODE_HANDSHAKE_TIMEOUT = 1007920006 | The handshake of the QUIC connection timed out. |
| RCP_QUIC_ERROR_CODE_NETWORK_IDLE_TIMEOUT = 1007920007 | The network of the QUIC connection is idle for a long time. |
| RCP_QUIC_ERROR_INVALID_FRAME = 1007920008 | An invalid frame is received in the QUIC connection. |
| RCP_QUIC_ERROR_CODE_SEND_PENDING = 1007920009 | The sending of the QUIC connection is suspended because the buffer is full. |
| RCP_QUIC_ERROR_CODE_FINALIZE_PENDING = 1007920010 | QUIC connection closing is pending. |
| RCP_QUIC_ERROR_CODE_NETWORK_UNREACHABLE = 1007920011 | The network is unreachable. |
| RCP_QUIC_ERROR_CODE_ENCRYPT_ERROR = 1007920012 | Encryption error. The TLS handshake or data encryption failed. |
| RCP_QUIC_ERROR_CODE_BUFFER_TOO_SMALL = 1007920013 | The internal buffer is too small. |
| RCP_QUIC_ERROR_CODE_EAGAIN = 1007920015 | The resource for the non-blocking I/O operation is temporarily unavailable. Please try again later. |
| RCP_QUIC_ERROR_CODE_STREAM_CLOSED = 1007920018 | The QUIC stream has been closed. |
| RCP_QUIC_ERROR_CODE_STREAM_RESET_RECEIVED = 1007920019 | The QUIC stream has been reset by the peer end. |
| RCP_QUIC_ERROR_CODE_STREAM_STOP_SENDING_RECEIVED = 1007920020 | A request to stop sending data has been received for the QUIC stream. |

#### Rcp_QuicStreamDirection

```
enum Rcp_QuicStreamDirection
```

**Description**

QUIC stream direction type.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_STREAM_BIDI = 0 | Bidirectional stream: Both ends of the stream can send and receive data. |
| RCP_QUIC_STREAM_UNI = 1 | Unidirectional stream: Data can only be sent by the sending end, and the receiving end can only receive it. |

#### Rcp_QuicStreamShutdown

```
enum Rcp_QuicStreamShutdown
```

**Description**

Close operation type of a QUIC stream, which specifies whether to close the read or write direction.

**Since:** 26.0.0

| Enumerated Value | Description |
| --- | --- |
| RCP_QUIC_STREAM_SHUTDOWN_READ = 1 | Closes the read direction of the stream and stops receiving data. |
| RCP_QUIC_STREAM_SHUTDOWN_WRITE = 2 | Closes the write direction of the stream and stops sending data. |

#### Function Description

#### HMS_Rcp_CallNextRequestHandler()

```
uint32_t HMS_Rcp_CallNextRequestHandler (Rcp_Request * request, const Rcp_RequestHandler * next, const Rcp_ResponseCallbackObject * responseCallback )
```

**Description**

Calls the next interceptor or the **defaultHandler** in [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Pointer to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| next | Pointer to the next asynchronous handler [Rcp_RequestHandler](#rcp_requesthandler). |
| responseCallback | Response callback, which points to [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object). |

**Returns:**

uint32_t, which is [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) (parameter error) or a return value representing the next asynchronous handler.

#### HMS_Rcp_CallNextSyncRequestHandler()

```
Rcp_Response* HMS_Rcp_CallNextSyncRequestHandler (Rcp_Request * request, const Rcp_SyncRequestHandler * next, uint32_t * errCode )
```

**Description**

Calls the next interceptor or the default handler in [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Pointer to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| next | Pointer to the next synchronous handler [Rcp_SyncRequestHandler](#rcp_syncrequesthandler). |
| errCode | Output value, which is [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) (parameter error) or a return value representing the next synchronous handler. |

**Returns:**

**Rcp_Response**: pointer to the response.

#### HMS_Rcp_CancelRequest()

```
uint32_t HMS_Rcp_CancelRequest (Rcp_Session * session, const Rcp_Request * request )
```

**Description**

Cancels a request.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session for which the request needs to be canceled, which points to [Rcp_Session](#rcp_session). |
| request | Request to be canceled, which points to the [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) to be closed. |

**Returns:**

Value **0** if the cancellation is successful; [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) if the permission is insufficient; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer; [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed) if the session has been closed or is invalid.

#### HMS_Rcp_CancelSession()

```
uint32_t HMS_Rcp_CancelSession (Rcp_Session * session)
```

**Description**

Cancels a session.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session to be canceled, which points to the [Rcp_Session](#rcp_session) to be closed. |

**Returns:**

Value **0** if the cancellation is successful; [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) if the permission is insufficient; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer; [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed) if the session has been closed or is invalid.

#### HMS_Rcp_CloseSession()

```
uint32_t HMS_Rcp_CloseSession (Rcp_Session ** session)
```

**Description**

Closes a session.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session to be closed, which points to [Rcp_Session](#rcp_session). |

**Returns:**

Value **0** if the destruction is successful; [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) if the permission is insufficient; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer; [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed) if the session has been closed or is invalid.

#### HMS_Rcp_CreateForm()

```
Rcp_Form* HMS_Rcp_CreateForm (void)
```

**Description**

Creates a simple form.

**Since:** 5.0.0(12)

**Returns:**

**Rcp_Form**: pointer to [Rcp_Form](#rcp_form).

#### HMS_Rcp_CreateHeaders()

```
Rcp_Headers* HMS_Rcp_CreateHeaders (void)
```

**Description**

Creates a header for a request or response.

**Since:** 5.0.0(12)

**Returns:**

**Rcp_Headers**: pointer to [Rcp_Headers](#rcp_headers).

#### HMS_Rcp_CreateMultipartForm()

```
Rcp_MultipartForm* HMS_Rcp_CreateMultipartForm (void)
```

**Description**

Creates a multi-part form.

**Since:** 5.0.0(12)

**Returns:**

**Rcp_MultipartForm**: pointer to [Rcp_MultipartForm](#rcp_multipartform).

#### HMS_Rcp_CreateRequest()

```
Rcp_Request* HMS_Rcp_CreateRequest (const char * url)
```

**Description**

Creates a request.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| url | Request URL. |

**Returns:**

**Rcp_Request**: pointer to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request).

#### HMS_Rcp_CreateRequestCookies()

```
Rcp_RequestCookies* HMS_Rcp_CreateRequestCookies (void)
```

**Description**

Creates empty request cookies.

**Since:** 5.0.0(12)

**Returns:**

**Rcp_RequestCookies**: pointer to [Rcp_RequestCookies](#rcp_requestcookies).

#### HMS_Rcp_CreateSession()

```
Rcp_Session* HMS_Rcp_CreateSession (const Rcp_SessionConfiguration * configuration, uint32_t * errCode )
```

**Description**

Creates a session.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| configuration | Session configuration. |
| errCode | **0**: Successful. [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed): Parameter error. [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied): Insufficient permission. [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory): Insufficient memory. |

**Returns:**

**Rcp_Session**: pointer to [Rcp_Session](#rcp_session).

#### HMS_Rcp_GetDefaultSession()

```
uint32_t HMS_Rcp_GetDefaultSession (Rcp_Session ** session)
```

**Description**

Obtains the default session.

**Required permissions:** ohos.permission.INTERNET (If the **RCP_PATH_PREFERENCE_CELLULAR** option of [PathPreference](#rcp_pathpreference-1) is used, the **ohos.permission.GET_NETWORK_INFO** permission is also required.)

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 6.1.1(24)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Default session output parameter. The default session pointer will be copied to the location pointed to by the [Rcp_Session](#rcp_session) pointer. |

**Returns:**

Value **0** if the configuration is successful; [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) if the permission is insufficient; [1007900401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900401-api-parameter-error) if the input parameter is a null pointer; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if a memory error occurs.

#### HMS_Rcp_DestroyForm()

```
void HMS_Rcp_DestroyForm (Rcp_Form * form)
```

**Description**

Destroys a simple form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| form | Form to be destroyed, which points to [Rcp_Form](#rcp_form). |

#### HMS_Rcp_DestroyHeaderEntries()

```
void HMS_Rcp_DestroyHeaderEntries (Rcp_HeaderEntry * headerEntry)
```

**Description**

Destroys all key-value pairs obtained in [HMS_Rcp_GetHeaderEntries](#hms_rcp_getheaderentries).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| headerEntry | Pointer to the [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) to be destroyed. |

#### HMS_Rcp_DestroyHeaders()

```
void HMS_Rcp_DestroyHeaders (Rcp_Headers * headers)
```

**Description**

Destroys the header of a request or response.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| headers | Pointer to the [Rcp_Headers](#rcp_headers) to be destroyed. |

#### HMS_Rcp_DestroyMultipartForm()

```
void HMS_Rcp_DestroyMultipartForm (Rcp_MultipartForm * multipartForm)
```

**Description**

Destroys a multi-part form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| multipartForm | Multi-part form to be destroyed, which points to [Rcp_MultipartForm](#rcp_multipartform). |

#### HMS_Rcp_DestroyRequest()

```
void HMS_Rcp_DestroyRequest (Rcp_Request * request)
```

**Description**

Destroys a request.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Pointer to the [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) to be destroyed. |

#### HMS_Rcp_DestroyRequestCookieEntries()

```
void HMS_Rcp_DestroyRequestCookieEntries (Rcp_RequestCookieEntry * cookieEntry)
```

**Description**

Destroys all key-value pairs related to request cookies obtained from [HMS_Rcp_GetRequestCookieValue](#hms_rcp_getrequestcookievalue).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookieEntry | Pointer to the [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) to be destroyed. |

#### HMS_Rcp_DestroyRequestCookies()

```
void HMS_Rcp_DestroyRequestCookies (Rcp_RequestCookies * cookies)
```

**Description**

Destroys request cookies.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookies | Pointer to the [Rcp_RequestCookies](#rcp_requestcookies) to be destroyed. |

#### HMS_Rcp_DestroyResponseCookieAttrEntries()

```
void HMS_Rcp_DestroyResponseCookieAttrEntries (Rcp_CookieAttributeEntry * entries)
```

**Description**

Destroys response cookie attributes.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| entries | Pointer to the [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) to be destroyed. |

#### HMS_Rcp_Fetch()

```
uint32_t HMS_Rcp_Fetch (Rcp_Session * session, Rcp_Request * request, const Rcp_ResponseCallbackObject * responseCallback )
```

**Description**

Sends an asynchronous request and obtains a response.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session used to initiate a request, which points to [Rcp_Session](#rcp_session). |
| request | Request to be sent, which points to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| responseCallback | Pointer to the custom response callback function. For details, please refer to [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object). |

**Returns:**

Value **0** if the operation is successful; [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) if the permission is insufficient; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer; [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed) if the session has been closed or is invalid.

**Permissions:**

ohos.permission.INTERNET (If the **RCP_PATH_PREFERENCE_CELLULAR** option of [PathPreference](#rcp_pathpreference-1) is used, the **ohos.permission.GET_NETWORK_INFO** permission is also required.)

#### HMS_Rcp_FetchSync()

```
Rcp_Response* HMS_Rcp_FetchSync (Rcp_Session * session, Rcp_Request * request, uint32_t * errCode )
```

**Description**

Sends a synchronous request and obtains a response.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session used to initiate a request, which points to [Rcp_Session](#rcp_session). |
| request | Request to be sent, which points to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| errCode | [out]: common error codes. **0**: Successful. [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied): Insufficient permission. [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed): Parameter error. [1007900001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900001-unsupported-protocol): Unsupported protocol. [1007900003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900003-invalid-url-format): Invalid URL format or missing URL. [1007900005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900005-failed-to-resolve-the-domain-name-of-the-proxy-server): Unable to resolve the proxy name. [1007900006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900006-domain-name-resolution-failed): Unable to resolve the host name. [1007900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900007-unable-to-connect-to-the-server): Unable to connect to the server. [1007900008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900008-invalid-data-returned-by-the-server): Abnormal server response. [1007900009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900009-access-to-remote-resources-denied): Access to a remote resource was rejected. [1007900016](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900016-http2-framing-layer-error): An HTTP/2-frame error occurred. [1007900018](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900018-incomplete-data-returned-by-the-server): A part of the file has been transmitted. [1007900025](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900025-upload-failure): Upload failed. [1007900026](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900026-failed-to-open-or-read-local-data-from-a-file-or-app): Failed to open or read local data from a file or app. [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory): Insufficient memory. [1007900028](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900028-operation-timeout): The timeout interval has expired. [1007900047](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900047-redirections-reached-the-maximum): The number of redirections has reached the maximum. [1007900052](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900052-nothing-returned-from-server): No data returned from the server. [1007900055](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900055-failed-to-send-network-data): Failed to send data to the peer. [1007900056](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900056-failed-to-receive-network-data): Failed to receive data from the peer. [1007900058](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900058-local-ssl-certificate-error): Invalid local SSL certificate. [1007900059](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900059-unable-to-use-the-specified-ssl-password): Unable to use the specified SSL key. [1007900060](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900060-incorrect-ssl-certificate-or-ssh-key-of-the-remote-server): The SSL peer certificate or SSH remote key is invalid. [1007900061](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900061-unrecognized-or-incorrect-http-encoding-format): The HTTP content or transport encoding cannot be identified or is incorrect. [1007900063](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900063-maximum-file-size-exceeded): The file size exceeded the maximum. [1007900070](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900070-insufficient-disk-space-of-the-server): The disk is full or the allocated quota is used up. [1007900073](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900073-uploaded-file-already-exists): The remote file already exists. [1007900077](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900077-no-ssl-ca-certificate-or-access-permission): Invalid SSL CA certificate. [1007900078](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900078-url-requested-file-not-found): Cannot find the remote file. [1007900992](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900992-request-canceled): The request has been canceled. [1007900993](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900993-session-closed): The session is closed or invalid. [1007900094](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900094-identity-verification-failed): The identity verification function returned an error. [1007900201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900201-plaintext-based-transmission-not-allowed): Plaintext transmission is not allowed. This error code is added since version 6.1.0(23). [1007900995](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900995-failed-to-obtain-the-system-proxy): Failed to obtain the system proxy. [1007900996](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900996-unsupported-proxy-type): The proxy type is not supported. [1007900997](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900997-invalid-content-type): Invalid content type. [1007900998](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900998-unsupported-request-method): The method is not supported. [1007900999](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900999-internal-error): Internal error. Other error codes are in the format of 1007900000 + Curl error code. For more error codes, please refer to [Curl error codes](https://curl.se/libcurl/c/libcurl-errors.html). |

**Returns:**

**Rcp_Response**: pointer to the response, which points to [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response).

**Permissions:**

ohos.permission.INTERNET (If the **RCP_PATH_PREFERENCE_CELLULAR** option of [PathPreference](#rcp_pathpreference-1) is used, the **ohos.permission.GET_NETWORK_INFO** permission is also required.)

#### HMS_Rcp_GetFormValue()

```
Rcp_FormFieldValue* HMS_Rcp_GetFormValue (Rcp_Form * form, const char * key )
```

**Description**

Obtains a value based on a key from a simple form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| form | Pointer to [Rcp_Form](#rcp_form). |
| key | Key. |

**Returns:**

**Rcp_FormFieldValue**: pointer to {@Rcp_FormFieldValue}.

#### HMS_Rcp_GetHeaderEntries()

```
Rcp_HeaderEntry* HMS_Rcp_GetHeaderEntries (Rcp_Headers * headers)
```

**Description**

Obtains all key-value pairs from a request or response header.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| headers | Pointer to [Rcp_Headers](#rcp_headers) for which all key-value pairs need to be obtained. |

**Returns:**

**Rcp_HeaderEntry**: pointer to the obtained [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry).

#### HMS_Rcp_GetHeaderValue()

```
Rcp_HeaderValue* HMS_Rcp_GetHeaderValue (Rcp_Headers * headers, const char * name)
```

**Description**

Obtains a value based on a key from a request or response header.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| headers | Pointer to the [Rcp_Headers](#rcp_headers) to be obtained. |
| name | Key. |

**Returns:**

**Rcp_HeaderValue**: pointer to the obtained [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value).

#### HMS_Rcp_GetMultipartFormValue()

```
Rcp_MultipartFormFieldValue* HMS_Rcp_GetMultipartFormValue (Rcp_MultipartForm * multipartForm, const char * key)
```

**Description**

Obtains a value based on a key from a multi-part form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| multipartForm | Multi-part form from which a value needs to be obtained, which points to [Rcp_MultipartForm](#rcp_multipartform). |
| key | Key. |

**Returns:**

**Rcp_MultipartFormFieldValue**: pointer to [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value).

#### HMS_Rcp_SetFormOrder()

```
uint32_t HMS_Rcp_SetFormOrder (Rcp_Form * form, Rcp_FormOrder order)
```

**Description**

Sets the sequence in which key-value pairs in a form are sent.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| form | Form to be set, which points to [Rcp_Form](#rcp_form). |
| order | Sequence of the keys. |

**Returns:**

Value **0** if the operation is successful; [1007900401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900401-api-parameter-error) if an input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_SetMultipartFormOrder()

```
uint32_t HMS_Rcp_SetMultipartFormOrder (Rcp_MultipartForm * multipartForm, Rcp_FormOrder order)
```

**Description**

Sets the sequence in which key-value pairs in a multi-part form are sent.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| multipartForm | Pointer to the which points to [Rcp_MultipartForm](#rcp_multipartform). |
| order | Sequence of the keys. |

**Returns:**

Value **0** if the operation is successful; [1007900401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900401-api-parameter-error) if an input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_GetRequestCookieEntries()

```
Rcp_RequestCookieEntry* HMS_Rcp_GetRequestCookieEntries (Rcp_RequestCookies * cookies)
```

**Description**

Obtains all key-value pairs from the request cookies.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookies | Request cookie from which all key-value pairs need to be obtained, which points to [Rcp_RequestCookies](#rcp_requestcookies). |

**Returns:**

**Rcp_RequestCookieEntry**: pointer to [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry).

#### HMS_Rcp_GetRequestCookieValue()

```
char* HMS_Rcp_GetRequestCookieValue (Rcp_RequestCookies * cookies, const char * name)
```

**Description**

Obtains the request cookie value by name.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookies | Request cookie whose value needs to be obtained, which points to [Rcp_RequestCookies](#rcp_requestcookies). |
| name | Key. |

**Returns:**

**char* **: pointer to the returned cookie value.

#### HMS_Rcp_GetResponseCookieAttrEntries()

```
Rcp_CookieAttributeEntry* HMS_Rcp_GetResponseCookieAttrEntries (Rcp_CookieAttributes * cookieAttributes)
```

**Description**

Obtains all response cookie attributes from [Rcp_CookieAttributes](#rcp_cookieattributes).

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookieAttributes | Pointer to the [Rcp_CookieAttributes](#rcp_cookieattributes) for which all cookie attribute values need to be obtained. |

**Returns:**

[Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) *: list of cookie attributes.

#### HMS_Rcp_GetResponseCookieAttrValue()

```
const char* HMS_Rcp_GetResponseCookieAttrValue (Rcp_CookieAttributes * cookieAttributes, const char * name)
```

**Description**

Obtains the cookie attribute value by name.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookieAttributes | Pointer to the [Rcp_CookieAttributes](#rcp_cookieattributes) to be obtained. |
| name | Key. |

**Returns:**

**char**: pointer to cookie attribute values.

#### HMS_Rcp_GetSessionConfiguration()

```
const Rcp_SessionConfiguration* HMS_Rcp_GetSessionConfiguration (Rcp_Session * session)
```

**Description**

Obtains the session configuration.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session whose configuration needs to be obtained, which points to [Rcp_Session](#rcp_session). |

**Returns:**

**Rcp_SessionConfiguration**: pointer to [Rcp_SessionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration).

#### HMS_Rcp_GetSessionId()

```
const char* HMS_Rcp_GetSessionId (Rcp_Session * session)
```

**Description**

Obtains the session ID.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| session | Session whose ID needs to be obtained, which points to [Rcp_Session](#rcp_session). |

**Returns:**

**char**: pointer to the returned session ID.

#### HMS_Rcp_SetFormValue()

```
uint32_t HMS_Rcp_SetFormValue (Rcp_Form * form, const char * key, const Rcp_FormFieldValue * value)
```

**Description**

Sets key-value pairs in a simple form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| form | Form for which key-value pairs need to be set, which points to [Rcp_Form](#rcp_form). |
| key | Key. |
| value | Value. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_SetHeaderValue()

```
uint32_t HMS_Rcp_SetHeaderValue (Rcp_Headers * headers, const char * name, const char * value)
```

**Description**

Sets key-value pairs in a request or response header.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| headers | Pointer to [Rcp_Headers](#rcp_headers). |
| name | Key. |
| value | Value. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_SetMultipartFormValue()

```
uint32_t HMS_Rcp_SetMultipartFormValue (Rcp_MultipartForm * multipartForm, const char * key, const Rcp_MultipartFormFieldValue * value)
```

**Description**

Sets key-value pairs in a multi-part form.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| multipartForm | Multi-part form to be set, which points to [Rcp_MultipartForm](#rcp_multipartform). |
| key | Key. |
| value | Value. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_SetRequestCookieValue()

```
uint32_t HMS_Rcp_SetRequestCookieValue (Rcp_RequestCookies * cookies, const char * name, const char * value)
```

**Description**

Sets request cookies.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| cookies | Request cookie to be set, which points to [Rcp_RequestCookies](#rcp_requestcookies). |
| name | Key. |
| value | Value. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if the input parameter is a null pointer or the size is 0; [1007900027](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900027-insufficient-memory) if the memory is insufficient.

#### HMS_Rcp_SetRequestOnBinaryDataRecvCallback()

```
uint32_t HMS_Rcp_SetRequestOnBinaryDataRecvCallback (Rcp_Request * request, Rcp_OnBinaryReceiveCallback onBinaryReceiveCallback)
```

**Description**

Sets a callback function for receiving binary data upon a request. The callback function works the same as [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration). Once set, the callback function will replace [Rcp_OnDataReceiveCallback](#rcp_ondatareceivecallback) configured in [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration).

**Since:** 5.0.1(13)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Request for which the binary data callback needs to be set, which points to [Rcp_Request](#rcp_request). |
| onBinaryReceiveCallback | Callback function for receiving binary data. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if a parameter error occurs.

#### HMS_Rcp_SetRequestConnectOnly()

```
uint32_t HMS_Rcp_SetRequestConnectOnly (Rcp_Request * request, bool connectOnly)
```

**Description**

Configures the request to establish a connection only, without performing data transmission.

**Since:** 6.1.1(24)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Request that is used only for establishing a connection, which points to [Rcp_Request](#rcp_request). |
| connectOnly | Indicates whether a request is used only for establishing a connection. The options are **true** (yes) and **false** (no). If this parameter is set to **false**, the request can be used to transmit data. The default value is **false**. |

**Returns:**

Value **0** if the configuration is successful; [1007900401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900401-api-parameter-error) if the input parameter is a null pointer.

#### HMS_Rcp_SetRequestOnStatusCodeReceiveCallback()

```
uint32_t HMS_Rcp_SetRequestOnStatusCodeReceiveCallback (Rcp_Request * request, Rcp_OnStatusCodeReceiveCallback onStatusCodeReceiveCallback)
```

**Description**

Sets the callback function for a response status code. This callback function is triggered when a response status code is received from the peer end. You cannot cancel listening by setting [Rcp_OnStatusCodeReceiveCallbackFunc](#rcp_onstatuscodereceivecallbackfunc) to **NULL**.

**Since:** 6.0.1(21)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Request for which the response status code callback function needs to be set, which points to [Rcp_Request](#rcp_request). |
| onStatusCodeReceiveCallback | Callback function for receiving a response status code. |

**Returns:**

Value **0** if the configuration is successful; [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) if a parameter error occurs.

#### HMS_Rcp_SetRequestGetDataCallback()

```
uint32_t HMS_Rcp_SetRequestGetDataCallback (Rcp_Request * request, Rcp_OnGetDataCallback  getDataCallback)
```

**Description**

Sets the callback function for obtaining data. You cannot cancel listening by setting [Rcp_GetDataCallbackFunc](#rcp_getdatacallbackfunc) to **NULL**. After this function is called to set a non-null [Rcp_GetDataCallbackFunc](#rcp_getdatacallbackfunc), the [content](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#content) of [Rcp_Request](#rcp_request) becomes invalid.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| request | Request for which the response callback function needs to be set, which points to [Rcp_Request](#rcp_request). |
| getDataCallback | Callback function used to obtain data. |

**Returns:**

Value **0** if the configuration is successful; [1007900401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007900401-api-parameter-error) if the input parameter **request** is a null pointer.

#### HMS_Rcp_QuicConnSetOpt()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnSetOpt (Rcp_QuicConn *conn, Rcp_QuicConnOpt opt, const void *optVal, uint32_t optLen)
```

**Description**

Sets QUIC connection options, including various parameters and callbacks.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| opt | QUIC connection option type, allowing setting options of the [Rcp_QuicConnOpt](#rcp_quicconnopt) type. |
| optVal | Value of a QUIC connection option. |
| optLen | Length of a QUIC connection option. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC connection option configuration result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC connection option is successfully configured. Other return values indicate that the configuration fails.

#### HMS_Rcp_QuicConnGetInfo()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnGetInfo (Rcp_QuicConn *conn, Rcp_QuicConnInfo info, void *infoVal, uint32_t *infoLen)
```

**Description**

Obtains QUIC connection information after a QUIC connection is successfully established.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| info | QUIC connection information type, which can be used to obtain parameters related to [Rcp_QuicConnInfo](#rcp_quicconninfo). |
| infoVal | QUIC connection information value. |
| infoLen | Length of the QUIC connection information. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC connection information obtaining result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC connection parameters are successfully obtained. Other return values indicate that the obtaining fails.

#### HMS_Rcp_QuicStreamSetOpt()

```
Rcp_QuicErrorCode HMS_Rcp_QuicStreamSetOpt (Rcp_QuicConn *conn, uint64_t streamId, Rcp_QuicStreamOpt opt, const void *optVal, uint32_t optLen)
```

**Description**

Sets stream parameters for a QUIC connection.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |
| opt | QUIC stream option type, allowing setting options of the [Rcp_QuicStreamOpt](#rcp_quicstreamopt) type. |
| optVal | Value of a QUIC stream option. |
| optLen | Length of a QUIC stream option. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC stream option configuration result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC stream option is successfully configured. Other return values indicate that the configuration fails.

#### HMS_Rcp_QuicStreamGetInfo()

```
Rcp_QuicErrorCode HMS_Rcp_QuicStreamGetInfo (Rcp_QuicConn *conn, uint64_t streamId, Rcp_QuicStreamInfo info, void *infoVal, uint32_t *infoLen)
```

**Description**

Obtains information about the stream corresponding to **streamId** in a QUIC connection.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |
| info | QUIC stream information type, which can be used to obtain information of the [Rcp_QuicStreamInfo](#rcp_quicstreaminfo) type. |
| infoVal | Value of the QUIC stream information. |
| infoLen | Length of the QUIC stream information. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC stream information obtaining result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC stream parameters are successfully obtained. Other return values indicate that the obtaining fails.

#### HMS_Rcp_QuicCreateSession()

```
Rcp_QuicSession *HMS_Rcp_QuicCreateSession ()
```

**Description**

Creates a QUIC session object. A QUIC session can manage multiple QUIC connections.

**Since:** 26.0.0

**Returns:**

**[Rcp_QuicSession](#rcp_quicsession)**: pointer to the QUIC session object. If the operation fails, **NULL** is returned.

#### HMS_Rcp_QuicDestroySession()

```
void HMS_Rcp_QuicDestroySession (Rcp_QuicSession *session)
```

**Description**

Destroys a QUIC session object and releases relevant session resources.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| session | QUIC session object. |

#### HMS_Rcp_QuicConnCreate()

```
Rcp_QuicConn *HMS_Rcp_QuicConnCreate (char *alpn, void *userObject)
```

**Description**

Creates a QUIC connection object.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| alpn | Application-Layer Protocol Negotiation (ALPN) string. |
| userObject | Custom object. |

**Returns:**

**[Rcp_QuicConn](#rcp_quicconn)**: pointer to the QUIC connection object. If the operation fails, **NULL** is returned.

#### HMS_Rcp_QuicConnConnect()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnConnect (Rcp_QuicSession *session, Rcp_QuicConn *conn, const char *serverName, uint16_t port)
```

**Description**

Initiates a QUIC connection handshake. The handshake result is returned through the connection callback.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| session | QUIC session object. |
| conn | QUIC connection object. |
| serverName | Server name (domain name or IP address). |
| port | Server port number. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC connection initiation result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC connection is successfully initiated. Other return values indicate that the QUIC connection fails to be initiated.

**Permissions:**

ohos.permission.INTERNET

#### HMS_Rcp_QuicConnDestroy()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnDestroy (Rcp_QuicConn *conn)
```

**Description**

Destroys a QUIC connection. After the connection is destroyed, the [Rcp_QuicConnectionOnClosed](#rcp_quicconnectiononclosed) event is triggered. Do not perform this operation repeatedly on the same [Rcp_QuicConn](#rcp_quicconn) instance.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): result of destroying the QUIC connection object. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC connection object is successfully destroyed. Other return values indicate that the destruction fails.

#### HMS_Rcp_QuicConnStreamOpen()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnStreamOpen (Rcp_QuicConn *conn, Rcp_QuicStreamDirection direction, uint64_t *streamId, void *userObject)
```

**Description**

Opens a QUIC stream in a QUIC connection only after the connection is successfully established.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| direction | QUIC stream direction, which is used to configure the enumeration type of **[Rcp_QuicStreamDirection](#rcp_quicstreamdirection)**. |
| streamId | Pointer to the ID of the created QUIC stream. |
| userObject | User object of the stream callback. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC stream creation result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC stream is successfully created. Other return values indicate that the creation fails.

**Permissions:**

ohos.permission.INTERNET

#### HMS_Rcp_QuicConnStreamSend()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnStreamSend (Rcp_QuicConn *conn, uint64_t streamId, const Rcp_QuicIoVec *ioVec, uint32_t ioVecCount, bool fin)
```

**Description**

Sends data through a QUIC stream.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |
| ioVec | Array of content data vectors to be sent. |
| ioVecCount | Number of content data vectors to be sent. |
| fin | Indicates whether the sent content is the last segment of data. The options are **true** (yes) and **false** (no). |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): result of sending data in a QUIC stream. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the data is successfully sent. Other values indicate that the data fails to be sent.

**Permissions:**

ohos.permission.INTERNET

#### HMS_Rcp_QuicConnStreamWantRead()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnStreamWantRead (Rcp_QuicConn *conn, uint64_t streamId)
```

**Description**

Triggers the QUIC stream data reading callback.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): result of enabling the QUIC stream data read callback. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the callback is enabled successfully. Other return values indicate that the callback fails to be enabled.

#### HMS_Rcp_QuicConnStreamReset()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnStreamReset (Rcp_QuicConn *conn, uint64_t streamId, uint64_t appErr)
```

**Description**

Resets a QUIC stream immediately and discards all data that has not been sent or received.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |
| appErr | App error code. |

**Returns:**

[Rcp_QuicErrorCode](#rcp_quicerrorcode): QUIC stream reset result. The value **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC stream is successfully reset. Other return values indicate that the reset fails.

**Permissions:**

ohos.permission.INTERNET

#### HMS_Rcp_QuicConnStreamShutdown()

```
Rcp_QuicErrorCode HMS_Rcp_QuicConnStreamShutdown (Rcp_QuicConn *conn, uint64_t streamId, Rcp_QuicStreamShutdown flag, uint64_t appErr)
```

**Description**

Disables the read or write operation on the stream specified by **streamId** in a connection.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| conn | QUIC connection object. |
| streamId | ID of a QUIC stream. |
| flag | QUIC stream close flag. The value can be of the [Rcp_QuicStreamShutdown](#rcp_quicstreamshutdown) type. |
| appErr | App error code. |

**Returns:**

**[Rcp_QuicErrorCode](#rcp_quicerrorcode)**: QUIC stream closing result. **RCP_QUIC_ERROR_CODE_SUCCESS** indicates that the QUIC stream is successfully closed. Other return values indicate that the QUIC stream fails to be closed.

**Permissions:**

ohos.permission.INTERNET

#### HMS_Rcp_QuicStreamGetDirection()

```
Rcp_QuicStreamDirection HMS_Rcp_QuicStreamGetDirection (uint64_t streamId)
```

**Description**

Obtains the QUIC stream direction type.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| streamId | ID of a QUIC stream. |

**Returns:**

[Rcp_QuicStreamDirection](#rcp_quicstreamdirection): direction of a QUIC stream. **RCP_QUIC_STREAM_BIDI** indicates a bidirectional stream, and **RCP_QUIC_STREAM_UNI** indicates a unidirectional stream.

#### HMS_Rcp_QuicFreeSlist()

```
void HMS_Rcp_QuicFreeSlist (Rcp_QuicSlist *list)
```

**Description**

Releases all nodes and data in the [Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) linked list.

**Since:** 26.0.0

**Parameters:**

| Name | Description |
| --- | --- |
| list | [Rcp_QuicSlist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) linked list pointer. |
