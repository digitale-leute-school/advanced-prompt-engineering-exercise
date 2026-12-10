# Exercise 1: Second-Case

In a fresh conversation, paste your revised instructions from case 1, then the complete block below. Do not retune after seeing this case.

````text


<schema>
{
  "type": "object",
  "properties": {
    "summary": {
      "type": "string"
    },
    "breaking_changes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string"
          },
          "change": {
            "type": "string"
          },
          "migration": {
            "type": [
              "string",
              "null"
            ]
          },
          "evidence": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        },
        "required": [
          "symbol",
          "change",
          "migration",
          "evidence"
        ],
        "additionalProperties": false
      }
    },
    "other_changes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string"
          },
          "change": {
            "type": "string"
          },
          "migration": {
            "type": [
              "string",
              "null"
            ]
          },
          "evidence": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        },
        "required": [
          "symbol",
          "change",
          "migration",
          "evidence"
        ],
        "additionalProperties": false
      }
    },
    "unknowns": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "summary",
    "breaking_changes",
    "other_changes",
    "unknowns"
  ],
  "additionalProperties": false
}
</schema>

<diff>
diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -1,2 +1,4 @@
 # OrderService
 Process orders and retrieve summaries.
+Validation failures raise ValidationError; callers must catch it.
+Run the existing test suite with pytest.
</diff>
````
