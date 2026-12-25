package org.jsonparser;

import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class JsonParserTest {
    @Test
    void parsesString() {
        Map<String, Object> result = JsonParser.parse("{\"name\": \"Ana\"}");
        assertEquals("Ana", result.get("name"));
    }

    @Test
    void parsesNumber() {
        Map<String, Object> result = JsonParser.parse("{\"age\": 30}");
        assertEquals(30, ((Number) result.get("age")).intValue());
    }

    @Test
    void parsesLiterals() {
        Map<String, Object> result = JsonParser.parse("{\"a\": true, \"b\": false, \"c\": null}");
        assertEquals(true, result.get("a"));
        assertEquals(false, result.get("b"));
        assertNull(result.get("c"));
        assertTrue(result.containsKey("c"));   // key exists, value is null
    }

    @Test
    void keepsKeyOrder() {
        Map<String, Object> result = JsonParser.parse("{\"z\": 1, \"a\": 2, \"m\": 3}");
        assertEquals(List.of("z", "a", "m"), List.copyOf(result.keySet()));
    }

    @Test
    void ignoresWhitespace() {
        Map<String, Object> result = JsonParser.parse("  {  \"x\" :  1  }  ");
        assertEquals(1, ((Number) result.get("x")).intValue());
    }

    @Test
    void rejectsTrailingGarbage() {
        assertThrows(JsonParseException.class, () -> JsonParser.parse("{} abc"));
    }

    @Test
    void rejectsBadLiteral() {
        assertThrows(JsonParseException.class, () -> JsonParser.parse("{\"a\": tru}"));
    }
}