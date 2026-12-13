#!/usr/bin/env bash
# Run the tests in all .py files, and compile all .java files.
# Usage: ./run_tests.sh
# Each .java file has the class name Solution. Thus, the script compiles
# each file alone, in a temporary directory. LeetCode gives the ListNode
# class and the java.util imports. The script adds the two for the compiler.

set -u
cd "$(dirname "$0")"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

cat > "$tmp/ListNode.java" <<'EOF'
class ListNode {
    int val;
    ListNode next;
    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}
EOF

pass=0
fail=0

echo "== Python tests"
for f in */*.py; do
    if out="$(python3 -I "$f" 2>&1)"; then
        echo "PASS  $f"
        pass=$((pass + 1))
    else
        echo "FAIL  $f"
        echo "$out" | sed 's/^/      /'
        fail=$((fail + 1))
    fi
done

if command -v javac >/dev/null 2>&1; then
    echo "== Java compile"
    for f in */*.java; do
        dir="$tmp/$(basename "$f" .java)"
        mkdir -p "$dir"
        { printf "import java.util.*; "; cat "$f"; } > "$dir/Solution.java"
        if out="$(javac -d "$dir" "$dir/Solution.java" "$tmp/ListNode.java" 2>&1)"; then
            echo "OK    $f"
            pass=$((pass + 1))
        else
            echo "FAIL  $f"
            echo "$out" | sed 's/^/      /'
            fail=$((fail + 1))
        fi
    done
else
    echo "== Java compile: javac not found, skipped"
fi

echo "== $pass passed, $fail failed"
[ "$fail" -eq 0 ]
