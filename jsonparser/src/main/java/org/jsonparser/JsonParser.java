package org.jsonparser;

import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.Map;

import static org.jsonparser.JsonParserHelper.isDigit;
import static org.jsonparser.JsonParserHelper.isWhitespace;

public class JsonParser {
    private final String s;
    private int pos = 0;

    private JsonParser(String s){
        this.s = s;
    }

    public static Map<String, Object> parse(String s){
        JsonParser parser = new JsonParser(s);
        parser.skipWhiteSpace();
        Map<String, Object> result = parser.parseObject();
        parser.skipWhiteSpace();
        if (parser.pos != parser.s.length()) {
            throw parser.error("unexpected string in the end");
        }
        return result;
    }

    private void skipWhiteSpace(){
        while(pos < s.length() && isWhitespace(s.charAt(pos)) ) {
            pos++;
        }
    }

    // validate and move
    private void expect(char c){
        if(pos>=s.length() || c!=s.charAt(pos)){
            throw error("Expected '" + c + "'");
        }
        pos++;
    }

    private char peek(){
        return pos < s.length() ? s.charAt(pos) : '\0';
    }

    private Object parseValue(){
        skipWhiteSpace();
        if (pos>=s.length()) {
            throw error("unexpected end of JSON object");
        }
        char c = peek();
        if(c=='"') return parseString();
        // minus or number
        if(c=='-' || isDigit(c)) return parseNumber();
        if(c=='t') return parseLiteral("true", true);
        if(c=='f') return parseLiteral("false", false);
        if(c=='n') return parseLiteral("null", null);

        throw error("parsing value receive unexpected character literal");
    }

    private Number parseNumber(){
        skipWhiteSpace();
        int start = pos;
        while(pos<s.length() && "+-eE.012345567890".indexOf(s.charAt(pos)) >= 0) {
            pos++;
        }
        if(pos>=s.length()) {
            throw error("unexpected end of JSON number");
        }

        String valAsString = s.substring(start,pos);

        try {
            if (valAsString.contains(".") ||
                    valAsString.contains("e") ||
                    valAsString.contains("E")) {
                return Double.parseDouble(valAsString);
            } else {
                return Long.parseLong(valAsString);
            }
        } catch (NumberFormatException e) {
            throw error("unexpected number '"  + valAsString + "'");
        }
    }

    private Object parseLiteral(String word, Object val){
        if (pos>=s.length()) {
            throw error("parsing literal unexpected end of JSON object");
        }
        if (s.startsWith(word, pos)){
            pos = pos + word.length();
            return val;
        }
        throw error("parsing literal receive unexpected character literal");
    }

    private String parseString(){
        expect('"');
        int start = pos;
        while(pos < s.length() && s.charAt(pos) != '"'){
            pos++;
        }
        // unclosed String
        if (pos >= s.length()) {
            throw error("unexpected end of string");
        }
        String Result = s.substring(start, pos);
        pos++;
        return Result;
    }

    private JsonParseException error(String message) {
        return new JsonParseException(message + " at position " + pos);
    }

    private Map<String, Object> parseObject(){
        Map<String, Object> result = new LinkedHashMap<>();
        expect('{');
        skipWhiteSpace();
        if (peek() == '}') {
            pos++;
            return result;
        }
        while(true) {
            skipWhiteSpace();
            // key
            String key = parseString();
            skipWhiteSpace();
            // value
            expect(':');
            skipWhiteSpace();
            Object value = parseValue();
            result.put(key, value);
            skipWhiteSpace();
            char c =  peek();
            if (c == '}') {
                pos++;
                return result;
            } else if (c == ',') {
                pos++;
            } else  {
                throw error("parsing object receive unexpected character literal");
            }
        }
    }
}
