package org.jsonparser;

public class JsonParserHelper {
    public static boolean isDigit(char c){
        return c >= '0' && c <= '9';
    }

    public static boolean isWhitespace(char c){
        if (c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\f') {
            return true;
        }
        return false;
    }
}
