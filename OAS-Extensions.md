# Compatibility suite

| №   | OAS Object                    | Extension Classification | Justification                                  |
| --- | ----------------------------- | ------------------------ | ---------------------------------------------- |
| 1   | Info Object                   | annotation               | Purely documentation information about the API |
| 2   | Contact Object                | annotation               | Contact information - documentation            |
| 3   | License Object                | annotation               | License Information - documentation            |
| 4   | Server Object                 | unclassified             | May affect the connection to the server.       |
| 5   | Server Variable Object        | unclassified             | Affects the formation of server URLs           |
| 6   | External Documentation Object | annotation               | Links to external documentation                |
| 7   | Tag Object                    | annotation               | Metadata for grouping operations               |
| 8   | OpenAPI Object (root)         | unclassified             | Global metadata specifications                 |
| 9   | Paths Object                  | unclassified             | May affect the routing                         |
| 10  | Path Item Object              | unclassified             | May affect the processing of operations.       |
| 11  | Operation Object              | unclassified             | May affect the logic of operations.            |
| 12  | Parameter Object              | unclassified             | May affect the validation of parameters.       |
| 13  | Request Body Object           | unclassified             | May affect the processing of requests.         |
| 14  | Media Type Object             | unclassified             | May affect serialization/deserialization       |
| 15  | Encoding Object               | unclassified             | Affects data encoding                          |
| 16  | Responses Object              | unclassified             | May affect the processing of responses.        |
| 17  | Response Object               | unclassified             | May influence the formation of responses.      |
| 18  | Header Object                 | unclassified             | May affect the processing of headers.          |
| 19  | Example Object                | annotation               | Examples for documentation                     |
| 20  | Link Object                   | unclassified             | Affects navigation between operations          |
| 21  | Callback Object               | unclassified             | Affects the callback functionality             |
| 22  | Schema Object                 | unclassified             | May affect data validation.                    |
| 23  | XML Object                    | unclassified             | Affects XML serialization                      |
| 24  | Security Scheme Object        | unclassified             | Affects authentication                         |
| 25  | OAuth Flow Object             | unclassified             | Affects the OAuth process                      |
| 26  | Components Object             | unclassified             | Container for reusable components              |

# Human-readable-description

## Variables for Extensions

### General Variables:

<**Action**>:

- Added
- Changed
- Deleted

### <**preposition**>:

- "to" if action = add
- "for" if action = change
- "from" if action = delete

<**extension-name**> - name of the OAS extension (e.g., x-logo, x-cache-ttl, x-internal-use)
<**object-context**> - context where extension is used, can have one of the following values depending on the object type:

## Object-specific contexts:

### Objects with unique identifiers:

- Parameter Object: <in> parameter '<parameter-name>' (e.g., query parameter 'offset')
- Response Object: response '<response-code>' (e.g., response '200')
- Path Item Object: path '<path>' (e.g., path '/pets')
- Operation Object: operation '<operation-id>' (e.g., operation 'getPets')
- Header Object: header '<header-name>' (e.g., header 'X-Rate-Limit')
- Tag Object: tag '<tag-name>' (e.g., tag 'pets')
- Server Object: server '<server-url>' (e.g., server 'https://api.example.com')
- Example Object: example '<example-name>' (e.g., example 'userExample')
- Link Object: link '<link-name>' (e.g., link 'GetUserById')
- Security Scheme Object: security scheme '<scheme-name>' (e.g., security scheme 'ApiKeyAuth')

### Objects without unique identifiers:

- Info Object: info
- Contact Object: contact
- License Object: license
- Server Variable Object: server variable
- External Documentation Object: externalDocs
- OpenAPI Object (root): root
- Paths Object: paths
- Request Body Object: request body
- Media Type Object: media type
- Encoding Object: encoding
- Responses Object: responses
- Callback Object: callback
- XML Object: xml
- OAuth Flow Object: oauth flow
- OAuth Flows Object: oauth flows
- Components Object: components
- Schema Object: schema

| №   | Property                                                 | ID                        | Description                     | Human-readable description                                                            | Example                                                                |
| --- | -------------------------------------------------------- | ------------------------- | ------------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 1   | info.[<custom prop>]                                     | info-extension            | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> info                              | [Added] extension 'x-logo' to info                                     |
| 2   | info.contact.[<custom prop>]                             | contact-extension         | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> contact                           | [Changed] extension 'x-team' for contact                               |
| 3   | info.license.[<custom prop>]                             | license-extension         | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> license                           | [Deleted] extension 'x-compliance' from license                        |
| 4   | servers.[*].[<custom prop>]                              | server-extension          | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> server '<server-url>'             | [Added] extension 'x-region' to server 'https://api.example.com'       |
| 5   | servers.[*].variables.[*].[<custom prop>]                | server-variable-extension | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> server variable                   | [Changed] extension 'x-load-balancer' for server variable              |
| 6   | paths.[*].[*].externalDocs.[<custom prop>]               | external-docs-extension   | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> externalDocs                      | [Added] extension 'x-category' to externalDocs                         |
| 7   | tags.[*].[<custom prop>]                                 | tag-extension             | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> tag '<tag-name>'                  | [Deleted] extension 'x-display-order' from tag 'pets'                  |
| 8   | [<custom prop>]                                          | root-extension            | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> root                              | [Added] extension 'x-api-version' to root                              |
| 9   | paths.[<custom prop>]                                    | paths-extension           | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> paths                             | [Changed] extension 'x-rate-limit' for paths                           |
| 10  | paths.[*].[<custom prop>]                                | path-item-extension       | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> path '<path>'                     | [Added] extension 'x-cache-ttl' to path '/pets'                        |
| 11  | paths.[*].[*].[<custom prop>]                            | operation-extension       | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> operation '<operation-id>'        | [Deleted] extension 'x-internal-use' from operation 'getPets'          |
| 12  | paths.[*].[*].parameters.[*].[<custom prop>]             | parameter-extension       | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> <in> parameter '<parameter-name>' | [Changed] extension 'x-validation-rule' for query parameter 'offset'   |
| 13  | paths.[*].[*].requestBody.[<custom prop>]                | request-body-extension    | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> request body                      | [Added] extension 'x-max-size' to request body                         |
| 14  | content.[<mediaType>].[<custom prop>]                    | media-type-extension      | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> media type                        | [Changed] extension 'x-serializer' for media type                      |
| 15  | encoding.[*].[<custom prop>]                             | encoding-extension        | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> encoding                          | [Deleted] extension 'x-compression' from encoding                      |
| 16  | paths.[*].[*].responses.[<custom prop>]                  | responses-extension       | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> responses                         | [Added] extension 'x-default-cache-control' to responses               |
| 17  | paths.[*].[*].responses.[<code>].[<custom prop>]         | response-extension        | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> response '<response-code>'        | [Changed] extension 'x-cache-control' for response '200'               |
| 18  | headers.[*].[<custom prop>]                              | header-extension          | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> header '<header-name>'            | [Deleted] extension 'x-unit' from header 'X-Rate-Limit'                |
| 19  | examples.[*].[<custom prop>]                             | example-extension         | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> example '<example-name>'          | [Added] extension 'x-test-category' to example 'userExample'           |
| 20  | links.[*].[<custom prop>]                                | link-extension            | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> link '<link-name>'                | [Changed] extension 'x-timeout' for link 'GetUserById'                 |
| 21  | callbacks.[*].[<custom prop>]                            | callback-extension        | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> callback                          | [Deleted] extension 'x-retry-attempts' from callback                   |
| 22  | schema.[<custom prop>]                                   | schema-extension          | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> schema                            | [Added] extension 'x-table-name' to schema                             |
| 23  | xml.[<custom prop>]                                      | xml-extension             | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> xml                               | [Changed] extension 'x-namespace-prefix' for xml                       |
| 24  | components.securitySchemes.[*].[<custom prop>]           | security-scheme-extension | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> security scheme '<scheme-name>'   | [Deleted] extension 'x-token-format' from security scheme 'ApiKeyAuth' |
| 25  | components.securitySchemes.[*].flows.[<custom prop>]     | oauth-flows-extension     | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> oauth flows                       | [Added] extension 'x-flow-config' to oauth flows                       |
| 26  | components.securitySchemes.[*].flows.[*].[<custom prop>] | oauth-flow-extension      | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> oauth flow                        | [Changed] extension 'x-pkce-required' for oauth flow                   |
| 27  | components.[<custom prop>]                               | components-extension      | Add/change/remove OAS extension | [Action] extension '<extension-name>' <preposition> components                        | [Deleted] extension 'x-schema-version' from components                 |
