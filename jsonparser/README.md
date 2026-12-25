# JSON parser

A small JSON parser in Java, without a JSON library. It is a side project, not a LeetCode problem. It reads the text of one JSON object and returns a `Map<String, Object>`.

**Takeaway:** One index `pos` moves forward through the text, and it never moves back. There is one method for each kind of value. Each method starts at the first character of its value, and stops immediately after the last character.

## How to use it

```java
Map<String, Object> result = JsonParser.parse("{\"name\": \"Ana\", \"age\": 30}");
result.get("name");   // "Ana"
result.get("age");    // 30, as a Long
```

| JSON | Java |
|---|---|
| object (top level only) | `LinkedHashMap`: it keeps the order of the keys |
| string | `String` |
| number without `.`, `e` or `E` | `Long` |
| number with `.`, `e` or `E` | `Double` |
| `true`, `false` | `Boolean` |
| `null` | `null`: the key is in the map, and its value is `null` |

If the text is not correct, `parse` throws a `JsonParseException`. The message contains the position.

## Files

| File | What it does |
|---|---|
| [JsonParser.java](src/main/java/org/jsonparser/JsonParser.java) | the parser |
| [JsonParserHelper.java](src/main/java/org/jsonparser/JsonParserHelper.java) | `isDigit` and `isWhitespace` |
| [JsonParseException.java](src/main/java/org/jsonparser/JsonParseException.java) | the exception for text that is not correct |
| [JsonParserTest.java](src/test/java/org/jsonparser/JsonParserTest.java) | 7 JUnit tests |
| [Main.java](src/main/java/org/jsonparser/Main.java) | the IntelliJ template. The parser does not use it. |

## Run the tests

You need JDK 25 and Maven. In this folder, run `mvn test`. In IntelliJ, open `pom.xml` as a project and run `JsonParserTest`.

The script `run_tests.sh` of this repository does not run these tests.

## Method

1. `parse` skips the whitespace, reads one object, and skips the whitespace again. Then `pos` must be at the end of the text. If not, there is unwanted text after the object, as in `{} abc`.
2. `parseObject` reads `{`. If the next character is `}`, the object is empty.
3. If not, it does a loop: read a key, read `:`, read a value, and put the two in the map. After the value, `,` means "one more pair" and `}` means "the end". All other characters are an error.
4. `parseValue` looks at one character, and this character selects the method:

| First character | Method |
|---|---|
| `"` | `parseString` |
| `-` or a digit | `parseNumber` |
| `t`, `f`, `n` | `parseLiteral` |
| other | an error |

Two small methods do most of the work:
- `peek()` looks at the current character and does not move. At the end of the text, it returns `'\0'`, so it does not throw an exception.
- `expect(c)` examines the current character and moves one step. If the character is different, it throws an error.

## Visualization

The text `{"a": 1}` has 8 characters:

```text
index:   0  1  2  3  4  5  6  7
char:    {  "  a  "  :  _  1  }      (_ is a space)

step                  reads    pos after
expect('{')           {        1
parseString()         "a"      4
expect(':')           :        5
skipWhiteSpace()      _        6
parseNumber()         1        7
peek() is '}': pos++  }        8
pos == length: the full text is read. Return {a=1}
```

**Complexity:** O(n) time: `pos` only moves forward. O(n) space for the map and its strings.

## What it does not do yet

This table shows the result of the current code for each input:

| Input | Now | Correct JSON result |
|---|---|---|
| `{"a": {"b": 1}}` | error | an object in an object |
| `{"a": [1, 2]}` | error | an array |
| `[]` | error | a top-level value can be an array, or any other value |
| `{"a": "x\"y"}` | error: the string stops at the `\"` | `x"y` |
| `{"a": "x\ny"}` | keeps `\` and `n` as two characters, with no error | a new line |
| `{"a": "\u0041"}` | keeps the 6 characters, with no error | `A` |
| `{"a": 01}` and `{"a": 1.}` | 1 and 1.0 | an error |
| a real line break in a string | accepted | an error |
| a form feed (`\f`) between values | accepted as whitespace | an error |
| `{"a": 1e400}` | `Infinity` | too large for a `double` |
| `{"a": 9223372036854775808}` | error: too large for a `long` | a correct number |
| `{"a": 1, "a": 2}` | the last value stays: 2 | JSON permits this, but the keys should be unique |

The escapes are the most dangerous gap: `\n` and `\u0041` give an incorrect string, and there is no error.

## Improvements

- **Nested objects:** add one line to `parseValue`: `if(c=='{') return parseObject();`. `parseObject` calls `parseValue`, and `parseValue` calls `parseObject`. This is recursion, and each call reads one level.
- **Arrays:** write `parseArray` with the same loop as `parseObject`: a value, then `,` or `]`. There are no keys.
- **Escapes:** in `parseString`, add the characters to a `StringBuilder`. After a `\`, read the next character and add the character that it means.
- **Numbers:** `parseNumber` throws an error if the number is at the end of the text. This is correct while each number is in an object. If `parse` accepts all top-level values, remove this check, because `12` is then correct JSON.
- **Whitespace:** remove `\f` from `isWhitespace`. JSON permits only the space, `\t`, `\n` and `\r`.
- **Small corrections:** remove the import of `HashMap`, because no code uses it. The list `"+-eE.012345567890"` has the `5` two times. The variable `Result` must start with a small letter: `result`.
- **Tests:** add one test for each line of the table above. Also test `{"a": 1,}`, `{"a" 1}` and a string without its last `"`. The parser already rejects these three.

**Next step:** Add nested objects, then arrays, then escapes. Write the test first each time.

**Related problems in this repository:** [8 String to Integer (atoi)](../math-and-simulation/) also reads a text one character at a time. [20 Valid Parentheses](../stack/) uses a stack for the open brackets. With recursion, the call stack of Java does the same work.
