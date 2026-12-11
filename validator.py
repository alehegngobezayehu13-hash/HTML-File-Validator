from stack import Stack
from tokenizer import HTMLSyntaxError

void_elements ={"br","hr", "img","meta", "link","input"}
structure= ("html","head", "body")

def validate(tokens):
    stack= Stack()
    s_doct =False
    s_html = False
    r_closed =False
    kids = []          
    last_l= 1

    for tok in tokens:
        last_l = tok.line
        parent = None 
        if not stack.is_empty():
            parent = stack.peek()[0]

        if tok.kind == "doctype":
            if s_doct:
                raise HTMLSyntaxError(tok.line, "Only one <!DOCTYPE html> is allowed")
            if s_html:
                raise HTMLSyntaxError(tok.line, "<!DOCTYPE html> must come before <html>")
            s_doct = True

        elif tok.kind == "text":
            if tok.value.strip() != "":              
                if parent is None:
                    raise HTMLSyntaxError(tok.line, "Text is not allowed outside <html>.")
                if parent in ("html","head"):
                    raise HTMLSyntaxError(
                        tok.line, f"Text is not allowed directly inside <{parent}>")

        elif tok.kind == "open":
            name = tok.value
            if parent is None:
                if r_closed:
                    raise HTMLSyntaxError(
                        tok.line, f"Unexpected <{name}> after </html>; only one root is allowed")
                if not s_doct:
                    raise HTMLSyntaxError(
                        tok.line, f"Missing <!DOCTYPE html> before <{name}>")
                if name != "html":
                    raise HTMLSyntaxError(tok.line, f"Expected <html>,found <{name}>")
                s_html = True
            elif parent == "html":
                if len(kids) == 0:
                    expected = "head"
                elif len(kids) == 1:
                    expected = "body"
                else:
                    raise HTMLSyntaxError(
                        tok.line,
                        f"Unexpected <{name}> inside <html>; only <head> and <body> are allowed")
                if name != expected:
                    raise HTMLSyntaxError(tok.line, f"Expected <{expected}>,found <{name}>")
                kids.append(name)
            elif name in structure:
                raise HTMLSyntaxError(tok.line, f"<{name}> is not allowed here")

            if name in void_elements:
                continue                             
            if tok.self_closing:
                raise HTMLSyntaxError(
                    tok.line, f"<{name}/> is not a void element; it needs </{name}>")
            stack.push((name, tok.line))

        elif tok.kind == "close":
            name = tok.value
            if name in void_elements:
                raise HTMLSyntaxError(
                    tok.line, f"<{name}> is a void element and has no closing tag")
            if stack.is_empty():
                raise HTMLSyntaxError(tok.line, f"Unexpected </{name}>; no tag is open")
            top, _ = stack.peek()
            if top != name:
                raise HTMLSyntaxError(tok.line, f"Expected </{top}>, found </{name}>")
            stack.pop()

            if name == "html":                        
                r_closed = True
                if len(kids) == 0:
                    raise HTMLSyntaxError(tok.line, "Expected <head> and <body> inside <html>")
                if len(kids) == 1:
                    raise HTMLSyntaxError(tok.line, "Expected <body> before </html>")

    if not stack.is_empty():
        name, open_line = stack.peek()
        raise HTMLSyntaxError(open_line, f"<{name}> was never closed.")
    if not s_doct:
        raise HTMLSyntaxError(last_l, "Missing <!DOCTYPE html>")
    if not s_html:
        raise HTMLSyntaxError(last_l, "Missing <html> root element")