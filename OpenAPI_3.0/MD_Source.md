| # | Path | ChangeID | ExpectedResultScopeRequest | ExpectedResultScopeResponse | Approved | Link |
|----|----|----|----|----|----|----|
| 1 | additionalProperties. value | add-additional-props-with-false-value | [not supported] breaking | [Not Supported] | Pending | add-additional-props-with-false-value |
| 2 | allOf | add-all-of | ? | ? | Pending | add-all-of |
| 3 | allOf. [\*] | add-all-of-option | non-breaking | non-breaking | Pending | add-all-of-option |
| 4 | anyOf | add-any-of | non-breaking | breaking | Approved (Response Scope) | add-any-of |
| 5 | anyOf. [\*] | add-any-of-option | non-breaking | breaking | Approved (Response Scope) | add-any-of-option |
| 6 |  | add-attribute-with-default-value-for-xml | [not supported] <no changes> | <no changes> [not supported] | Pending | add-attribute-with-default-value-for-xml |
| 7 | .links.[\*] . description | add-description | [not applicable] | annotation | Pending | add-description |
| 8 | .discriminator.[\*] | add-discriminator | [NOT SUPPORTED] non-breaking ? | non-breaking | Approved (Response Scope) | add-discriminator |
| 9 | anyOf.discriminator.[\*] | add-discriminator-for-any-of | [not applicable] | ? | Pending | add-discriminator-for-any-of |
| 10 | oneOf.discriminator.[\*] | add-discriminator-for-one-of | [not applicable] | ? | Pending | add-discriminator-for-one-of |
| 11 | discriminator. mapping | add-discriminator-mapping | non-breaking | non-breaking | Pending | add-discriminator-mapping |
| 12 |  | add-discriminator-mapping-element | non-breaking | non-breaking? | Pending | add-discriminator-mapping-element |
| 13 | enum | add-enum | breaking | non-breaking | Approved | add-enum |
| 14 | enum. value | add-enum-value | non-breaking | requires attention | Approved | add-enum-value |
| 15 | format. value | add-format-for-number-property | breaking | non-breaking | Approved | add-format-for-number-property |
| 16 | format. value | add-format-for-string-property | breaking | non-breaking | Approved | add-format-for-string-property |
| 17 | .links | add-link | [not applicable] | non-breaking | Pending | add-link |
| 18 | maxItems. value | add-max-items-for-array-property | breaking | non-breaking | Pending | add-max-items-for-array-property |
| 19 | maxLength. value | add-max-length-for-string-property | breaking | non-breaking | Pending | add-max-length-for-string-property |
| 20 | maxProperties. value | add-max-properties-for-object-property | breaking | non-breaking | Pending | add-max-properties-for-object-property |
| 21 | maximum. value | add-maximum-for-number-property | breaking | non-breaking | Pending | add-maximum-for-number-property |
| 22 | minItems. value | add-min-items-for-array-property | breaking | non-breaking | Pending | add-min-items-for-array-property |
| 23 | (for array type) minItems. value | add-min-items-with-default-value-for-array-property | [not applicable] | ? | Pending | add-min-items-with-default-value-for-array-property |
| 24 | minLength. value | add-min-length-for-string-property | breaking | non-breaking | Pending | add-min-length-for-string-property |
| 25 | minProperties. value | add-min-properties-for-object-property | breaking | non-breaking | Pending | add-min-properties-for-object-property |
| 26 | (for object type) minProperties. value | add-min-properties-with-default-value-for-object-property | [not applicable] | ? | Pending | add-min-properties-with-default-value-for-object-property |
| 27 | minimum. value | add-minimum-for-number-property | breaking | non-breaking | Pending | add-minimum-for-number-property |
| 28 | multiplyOf. value | add-multiple-of-for-number-property | breaking | non-breaking | Pending | add-multiple-of-for-number-property |
| 29 | properties. value | add-new-property | non-breaking | [NOT SUPPORTED] breaking | Pending | add-new-property |
| 30 | properties. value | add-new-property-compliance | non-breaking | non-breaking | Approved (Response Scope) | add-new-property-compliance |
| 31 | additionalProperties.type. value | add-non-boolean-additional-properties | breaking | requires attention | Approved (Response Scope) | add-non-boolean-additional-properties |
| 32 | oneOf | add-one-of | N non-breaking | breaking | Approved (Response Scope) | add-one-of |
| 33 | oneOf. [\*] | add-one-of-option | non-breaking | breaking | Approved (Response Scope) | add-one-of-option |
| 34 | .links.[\*] .parameters | add-parameters | [not applicable] | non-breaking | Pending | add-parameters |
| 35 | pattern. value | add-pattern-for-string-property | breaking | non-breaking | Pending | add-pattern-for-string-property |
| 36 | required. value | add-required-property | breaking | non-breaking | Approved (Response Scope) | add-required-property |
| 37 | required. value | add-required-property-with-default | breaking | non-breaking | Approved | add-required-property-with-default |
| 38 | title. value | add-schema-title | annotation | annotation | Pending | add-schema-title |
| 39 | .links.[\*] . server | add-server | [not applicable] | non-breaking | Pending | add-server |
| 40 | (for array type) uniqueItems. value | add-unique-items-with-default-value-for-array-property | [not applicable] | ? | Pending | add-unique-items-with-default-value-for-array-property |
| 41 |  | add-xml-name-replacement-for-property | [not supported] breaking ? | non-breaking | Approved (Response Scope) | add-xml-name-replacement-for-property |
| 42 |  | add-xml-name-replacement-for-schema | [not supported] breaking ? | requires attention | Approved (Response Scope) | add-xml-name-replacement-for-schema |
| 43 |  | add-xml-prefix-and-namespace-for-schema | [not supported] 2 breaking ? | breaking ? | Pending | add-xml-prefix-and-namespace-for-schema |
| 44 |  | add-xml-wrapped-for-array-property | [not supported] breaking ? | breaking [not supported] | Pending | add-xml-wrapped-for-array-property |
| 45 |  | add-xml-wrapped-with-default-value-for-array-property | [not supported] <no changes> | <no changes> [not supported] | Pending | add-xml-wrapped-with-default-value-for-array-property |
| 46 | uniqueItems. value | allow-non-unique-items-for-array-property | non-breaking | breaking | Approved (Response Scope) | allow-non-unique-items-for-array-property |
| 47 | discriminator. propertyName | update-discriminator-propertyName | breaking | breaking | Approved | update-discriminator-propertyName |
| 48 | maxItems. value | decrease-max-items-for-array-property | breaking | non-breaking | Pending | decrease-max-items-for-array-property |
| 49 | maxLength. value | decrease-max-length-for-string-property | breaking | non-breaking | Pending | decrease-max-length-for-string-property |
| 50 | maxProperties. value | decrease-max-properties-for-object-property | breaking | non-breaking | Pending | decrease-max-properties-for-object-property |
| 51 | maximum. value | decrease-maximum-for-number-property | breaking | non-breaking | Pending | decrease-maximum-for-number-property |
| 52 | minItems. value | decrease-min-items-for-array-property | non-breaking | breaking | Approved (Response Scope) | decrease-min-items-for-array-property |
| 53 | minLength. value | decrease-min-length-for-string-property | non-breaking | requires attention | Approved (Response Scope) | decrease-min-length-for-string-property |
| 54 | minProperties. value | decrease-min-properties-for-object-property | non-breaking | breaking | Approved (Response Scope) | decrease-min-properties-for-object-property |
| 55 | minimum. value | decrease-minimum-for-number-property | non-breaking | requires attention | Approved (Response Scope) | decrease-minimum-for-number-property |
| 56 | maxItems. value | increase-max-items-for-array-property | non-breaking | breaking | Approved (Response Scope) | increase-max-items-for-array-property |
| 57 | maxLength. value | increase-max-length-for-string-property | non-breaking | breaking | Approved (Response Scope) | increase-max-length-for-string-property |
| 58 | maxProperties. value | increase-max-properties-for-object-property | non-breaking | requires attention | Approved (Response Scope) | increase-max-properties-for-object-property |
| 59 | maximum. value | increase-maximum-for-number-property | non-breaking | requires attention | Approved (Response Scope) | increase-maximum-for-number-property |
| 60 | minItems. value | increase-min-items-for-array-property | breaking | non-breaking | Pending | increase-min-items-for-array-property |
| 61 | minLength. value | increase-min-length-for-string-property | breaking | non-breaking | Pending | increase-min-length-for-string-property |
| 62 | minProperties. value | increase-min-properties-for-object-property | breaking | non-breaking | Pending | increase-min-properties-for-object-property |
| 63 | minimum. value | increase-minimum-for-number-property | breaking | non-breaking | Pending | increase-minimum-for-number-property |
| 64 | exclusiveMaximum. value | mark-maximum-value-as-exclusive-for-number-property | breaking + non-breaking | non-breaking | Pending | mark-maximum-value-as-exclusive-for-number-property |
| 65 | exclusiveMaximum. value | mark-maximum-value-as-inclusive-for-number-property | non-breaking | requires attention | Approved (Response Scope) | mark-maximum-value-as-inclusive-for-number-property |
| 66 | exclusiveMinimum. value | mark-minimum-value-as-exclusive-for-number-property | breaking + non-breaking | non-breaking | Pending | mark-minimum-value-as-exclusive-for-number-property |
| 67 | minimum. value | mark-minimum-value-as-inclusive-for-number-property | non-breaking | requires attention | Approved (Response Scope) | mark-minimum-value-as-inclusive-for-number-property |
| 68 | readOnly. value | mark-object-property-as-not-read-only | non-breaking | non-breaking | Pending | mark-object-property-as-not-read-only |
| 69 | writeOnly. value | mark-object-property-as-not-write-only | non-breaking | non-breaking | Pending | mark-object-property-as-not-write-only |
| 70 | readOnly. value | mark-object-property-as-read-only | breaking | non-breaking | Pending | mark-object-property-as-read-only |
| 71 | writeOnly. value | mark-object-property-as-write-only | non-breaking | non-breaking | Pending | mark-object-property-as-write-only |
| 72 |  | mark-property-as-xml-attribute | [not supported] breaking | requires attention | Approved (Response Scope) | mark-property-as-xml-attribute |
| 73 |  | mark-property-as-xml-element | [not supported] breaking ? | non-breaking | Approved (Response Scope) | mark-property-as-xml-element |
| 74 | nullable. value | mark-schema-value-as-non-nullable | breaking | [not applicable] | Pending | mark-schema-value-as-non-nullable |
| 75 | nullable. value | mark-schema-value-as-nullable | non-breaking | breaking | Approved (Request Scope) | mark-schema-value-as-nullable |
| 76 | allOf.[\*] | non-breaking | non-breaking | non-breaking | Pending | non-breaking |
| 77 | uniqueItems. value | prohibit-non-unique-items-for-array-property | breaking | non-breaking | Pending | prohibit-non-unique-items-for-array-property |
| 78 | additionalProperties.type. value | remove-additional-properties | breaking | breaking | Approved (Response Scope) | remove-additional-properties |
| 79 | additionalProperties. value | remove-additional-props-with-false-value | [not supported] non-breaking | [Not Supported] | Pending | remove-additional-props-with-false-value |
| 80 | allOf. [\*] | remove-all-of | breaking (breaking of functionality) | non-breaking | Pending | remove-all-of |
| 81 | allOf. [\*] | remove-all-of-option | breaking (breaking of functionality) | non-breaking | Pending | remove-all-of-option |
| 82 | anyOf. [\*] | remove-any-of | breaking | non-breaking | Pending | remove-any-of |
| 83 | anyOf. [\*] | remove-any-of-option | breaking | non-breaking | Pending | remove-any-of-option |
| 84 |  | remove-attribute-with-default-value-for-xml | [not supported] <no changes> | <no changes> [not supported] | Pending | remove-attribute-with-default-value-for-xml |
| 85 |  | remove-description | [not applicable] | annotation | Pending | remove-description |
| 86 |  | remove-discriminator | [NOT SUPPORTED] non-breaking ? | non-breaking | Approved (Response Scope) | remove-discriminator |
| 87 |  | remove-discriminator-for-any-of | [not applicable] | ? | Pending | remove-discriminator-for-any-of |
| 88 |  | remove-discriminator-for-one-of | [not applicable] | ? | Pending | remove-discriminator-for-one-of |
| 89 |  | remove-discriminator-mapping | requires attention | requires attention | Approved | remove-discriminator-mapping |
| 90 |  | remove-discriminator-mapping-element | breaking | non-breaking | Approved (Response Scope) | remove-discriminator-mapping-element |
| 91 | enum | remove-enum | non-breaking | breaking | Approved | remove-enum |
| 92 | enum. value | remove-enum-value | breaking | requires attention | Approved | remove-enum-value |
| 93 | format. value | remove-format-for-number-property | non-breaking | breaking | Approved | remove-format-for-number-property |
| 94 | format. value | remove-format-for-string-property | non-breaking | breaking | Approved | remove-format-for-string-property |
| 95 |  | remove-link | [not applicable] | breaking | Pending | remove-link |
| 96 | maxItems. value | remove-max-items-for-array-property | non-breaking | breaking | Approved (Response Scope) | remove-max-items-for-array-property |
| 97 | maxLength. value | remove-max-length-for-string-property | non-breaking | breaking | Approved (Response Scope) | remove-max-length-for-string-property |
| 98 | maxProperties. value | remove-max-properties-for-object-property | non-breaking | requires attention | Approved (Response Scope) | remove-max-properties-for-object-property |
| 99 | maximum. value | remove-maximum-for-number-property | non-breaking | requires attention | Approved (Response Scope) | remove-maximum-for-number-property |
| 100 | minItems. value | remove-min-items-for-array-property | non-breaking | breaking | Approved (Response Scope) | remove-min-items-for-array-property |
| 101 |  | remove-min-items-with-default-value-for-array-property | [not applicable] | ? | Pending | remove-min-items-with-default-value-for-array-property |
| 102 | minLength. value | remove-min-length-for-string-property | non-breaking | breaking | Approved (Response Scope) | remove-min-length-for-string-property |
| 103 | minProperties. value | remove-min-properties-for-object-property | non-breaking | breaking | Approved (Response Scope) | remove-min-properties-for-object-property |
| 104 |  | remove-min-properties-with-default-value-for-object-property | [not applicable] | ? | Pending | remove-min-properties-with-default-value-for-object-property |
| 105 | minimum. value | remove-minimum-for-number-property | non-breaking | requires attention | Approved (Response Scope) | remove-minimum-for-number-property |
| 106 | multiplyOf. value | remove-multiple-of-for-number-property | non-breaking | breaking ? | Pending | remove-multiple-of-for-number-property |
| 107 | oneOf | remove-one-of | N breaking | N non-breaking | Pending | remove-one-of |
| 108 | oneOf. [\*] | remove-one-of-option | breaking | non-breaking | Pending | remove-one-of-option |
| 109 |  | remove-parameters | [not applicable] | breaking | Pending | remove-parameters |
| 110 | pattern. value | remove-pattern-for-string-property | non-breaking | breaking | Approved (Response Scope) | remove-pattern-for-string-property |
| 111 | properties. value | remove-property | breaking (breaking of functionality) | [NOT SUPPORTED] non-breaking | Pending | remove-property |
| 112 | properties. value | remove-property-compliance | non-breaking | non-breaking | Approved | remove-property-compliance |
| 113 | required. value | remove-required-property | non-breaking | breaking | Approved (Response Scope) | remove-required-property |
| 114 | required. value | remove-required-property-compliance | breaking | breaking | Approved | remove-required-property-compliance |
| 115 | title. value | remove-schema-title | annotation | annotation | Pending | remove-schema-title |
| 116 |  | remove-server | [not applicable] | breaking | Pending | remove-server |
| 117 |  | remove-unique-items-with-default-value-for-array-property | [not applicable] | ? | Pending | remove-unique-items-with-default-value-for-array-property |
| 118 |  | remove-xml-name-replacement-for-property | [not supported] breaking ? | requires attention | Approved (Response Scope) | remove-xml-name-replacement-for-property |
| 119 |  | remove-xml-name-replacement-for-schema | [not supported] breaking ? | breaking | Approved (Response Scope) | remove-xml-name-replacement-for-schema |
| 120 |  | remove-xml-prefix-and-namespace-for-schema | [not supported] 2 breaking ? | breaking ? | Pending | remove-xml-prefix-and-namespace-for-schema |
| 121 |  | remove-xml-wrapped-for-array-property | [not supported] breaking ? | breaking [not supported] | Pending | remove-xml-wrapped-for-array-property |
| 122 |  | remove-xml-wrapped-with-default-value-for-array-property | [not supported] <no changes> | <no changes> [not supported] | Pending | remove-xml-wrapped-with-default-value-for-array-property |
| 123 | additionalProperties. value | update-additional-props-from-any-to-false | [not supported] breaking | [Not Supported] | Pending | update-additional-props-from-any-to-false |
| 124 | additionalProperties. value | update-additional-props-from-false-to-any | [not supported] non-breaking | [Not Supported] | Pending | update-additional-props-from-false-to-any |
| 125 | additionalProperties. value | update-additional-props-from-false-to-some-type | [not supported] non-breaking | [Not Supported] | Pending | update-additional-props-from-false-to-some-type |
| 126 | additionalProperties. value | update-additional-props-from-false-to-true | [not supported] non-breaking | [Not Supported] | Pending | update-additional-props-from-false-to-true |
| 127 | additionalProperties.type. value | update-additional-props-from-some-type-to-false | [not supported] breaking | [Not Supported] | Pending | update-additional-props-from-some-type-to-false |
| 128 | additionalProperties. value | update-additional-props-from-true-to-false | [not supported] breaking | [Not Supported] | Pending | update-additional-props-from-true-to-false |
| 129 | anyOf | update-combiner-key-from-anyof-to-empty-oneof | [not supported] non-breaking | breaking | Approved (Response Scope) | update-combiner-key-from-anyof-to-empty-oneof |
| 130 | anyOf | update-combiner-key-from-anyof-to-oneof | [not supported] breaking | breaking | Approved (Response Scope) | update-combiner-key-from-anyof-to-oneof |
| 131 | anyOf | update-combiner-key-from-anyof-to-oneof-and-update-content | breaking | breaking | Approved | update-combiner-key-from-anyof-to-oneof-and-update-content |
| 132 | oneOf | update-combiner-key-from-oneof-to-anyof | [not supported] breaking | breaking | Approved (Response Scope) | update-combiner-key-from-oneof-to-anyof |
| 133 | oneOf | update-combiner-key-from-oneof-to-anyof-and-update-content | [not supported] breaking | breaking | Approved (Response Scope) | update-combiner-key-from-oneof-to-anyof-and-update-content |
| 134 | oneOf | update-combiner-key-from-oneof-to-empty-anyof | [not supported] non-breaking | breaking | Approved (Response Scope) | update-combiner-key-from-oneof-to-empty-anyof |
| 135 | additionalProperties. value | update-definition-of-free-form-object | non-breaking ? | non-breaking no changes (effectively nothing was changed) | Pending | update-definition-of-free-form-object |
| 136 |  | update-description | [not applicable] | annotation | Pending | update-description |
| 137 |  | update-discriminator | [NOT SUPPORTED] non-breaking ? | [NOT SUPPORTED] breaking ? | Pending | update-discriminator |
| 138 |  | update-discriminator-for-any-of | [not applicable] | ? | Pending | update-discriminator-for-any-of |
| 139 |  | update-discriminator-for-one-of | [not applicable] | ? | Pending | update-discriminator-for-one-of |
| 140 |  | update-discriminator-mapping | breaking | breaking | Approved (Response Scope) | update-discriminator-mapping |
| 141 |  | update-discriminator-mapping-element | breaking | breaking | Approved (Response Scope) | update-discriminator-mapping-element |
| 142 | enum. value | update-enum-value | 1 breaking (for removed enum) and 1 non-breaking (for added enum) ? | 1 requires attention (for added enum value) and 1 non-breaking (for deleted enum value) | Approved | update-enum-value |
| 143 | format. value | update-format-for-number-property | breaking | breaking | Approved | update-format-for-number-property |
| 144 | format. value | update-format-for-string-property | breaking | breaking | Approved | update-format-for-string-property |
| 145 | anyOf | update-from-empty-anyof-to-oneof-with-content | [not supported] breaking | requires attention | Approved (Response Scope) | update-from-empty-anyof-to-oneof-with-content |
| 146 | oneOf | update-from-empty-oneof-to-anyof-with-content | breaking | breaking | Approved | update-from-empty-oneof-to-anyof-with-content |
| 147 |  | update-link | [not applicable] | breaking | Pending | update-link |
| 148 | multiplyOf. value | update-multiple-of-for-number-property | breaking | requires attention | Approved (Response Scope) | update-multiple-of-for-number-property |
| 149 |  | update-parameters | [not applicable] | breaking | Pending | update-parameters |
| 150 | pattern. value | update-pattern-for-string-property | breaking | breaking | Approved (Response Scope) | update-pattern-for-string-property |
| 151 | required. value | update-required-property | 2 changes: breaking for adding required property for prop2 non-breaking for removing required property for prop1 | 2 changes: breaking for removing required property for prop1 non-breaking for adding required property for prop2 | Approved (Response Scope) | update-required-property |
| 152 | title. value | update-schema-title | annotation | annotation | Pending | update-schema-title |
| 153 | type. value | update-schema-type | breaking | breaking | Approved | update-schema-type |
| 154 | type. value | update-schema-type-from-any-type-to-specific-type | [not supported] breaking | [not supported] non-breaking | Pending | update-schema-type-from-any-type-to-specific-type |
| 155 | type. value | update-schema-type-from-nothing-to-specific-type | [not supported] non-breaking | [not applicable] | Pending | update-schema-type-from-nothing-to-specific-type |
| 156 |  | update-schema-type-from-nothing-type-to-string-type | [not applicable] | [not supported] non-breaking | Pending | update-schema-type-from-nothing-type-to-string-type |
| 157 | type. value | update-schema-type-from-specific-type-to-any-type | non-breaking | breaking | Approved (Request Scope) | update-schema-type-from-specific-type-to-any-type |
| 158 | type. value | update-schema-type-from-specific-type-to-nothing | breaking | [not applicable] | Approved (Request Scope) | update-schema-type-from-specific-type-to-nothing |
| 159 |  | update-schema-type-from-string-type-to-nothing-type | [not applicable] | breaking | Approved (Response Scope) | update-schema-type-from-string-type-to-nothing-type |
| 160 | type. value | update-schema-type-to-an-equivalent-value | ? | non-breaking no changes (effectively nothing was changed) | Pending | update-schema-type-to-an-equivalent-value |
| 161 |  | update-server | [not applicable] | breaking | Pending | update-server |
| 162 | additionalProperties.type. value | update-type-of-additional-properties | breaking | breaking | Approved (Response Scope) | update-type-of-additional-properties |
| 163 |  | update-xml-name-replacement-for-property | [not supported] breaking ? | requires attention | Approved (Response Scope) | update-xml-name-replacement-for-property |
| 164 |  | update-xml-name-replacement-for-schema | [not supported] breaking ? | requires attention | Approved (Response Scope) | update-xml-name-replacement-for-schema |
| 165 |  | update-xml-prefix-for-schema | [not supported] breaking ? | breaking ? | Pending | update-xml-prefix-for-schema |