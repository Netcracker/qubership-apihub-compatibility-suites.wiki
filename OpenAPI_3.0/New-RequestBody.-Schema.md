For RequestBody schemas, changes are classified according to **Schema Changes** with **Scope Request**.

See: [Schema Changes - Scope Request](Schema-Changes#scope-request)

## Example

To get specific examples for RequestBody schemas, take the schema examples from the [Schema Changes](Schema-Changes) section and insert them into the `requestBody.content.application/json.schema` location of an OpenAPI specification.

Example OpenAPI structure:
```yaml
paths:
  /pets:
    post:
      requestBody:
        content:
          application/json:
            schema:
              # Insert schema from Schema Changes examples here
```