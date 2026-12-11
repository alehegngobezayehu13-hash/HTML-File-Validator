from stack import Stack
from tokenizer import HTMLSyntaxError

VOID_ELEMENTS = {"br", "hr", "img", "meta", "link", "input"}


def check_nesting(tokens):
    stack = Stack()

    for tok in tokens:
        if tok.kind == "open":
            if tok.value in VOID_ELEMENTS:
                continue                      
            if tok.self_closing:
                raise HTMLSyntaxError(
                    tok.line, f"<{tok.value}/> is not a void element; it needs </{tok.value}>")
            stack.push((tok.value, tok.line))

        elif tok.kind == "close":
            if tok.value in VOID_ELEMENTS:
                raise HTMLSyntaxError(
                    tok.line, f"<{tok.value}> is a void element and has no closing tag")
            if stack.is_empty():
                raise HTMLSyntaxError(
                    tok.line, f"Unexpected </{tok.value}>; no tag is open")
            name, _ = stack.peek()
            if name != tok.value:
                raise HTMLSyntaxError(
                    tok.line, f"Expected </{name}>, found </{tok.value}>")
            stack.pop()

    if not stack.is_empty():
        name, open_line = stack.peek()
        raise HTMLSyntaxError(open_line, f"<{name}> was never closed")