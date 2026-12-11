class Token:
    def __init__(self, kind, value, line, self_closing=False):
        self.kind = kind
        self.value = value
        self.line = line
        self.self_closing = self_closing

whitespace = " \t\r\n"

class HTMLSyntaxError(Exception):
    def __init__(self, line, message):
        super().__init__(f"Line {line}: {message}")
        self.line = line

def skip_s(src, i, line):
    while i < len(src) and src[i] in whitespace:
        if src[i] == "\n":
            line += 1
        i += 1
    return i, line

def read_tag(src, i, line):
    n = len(src)
    start_line = line
    i += 1
    closing = False
    if i < n and src[i] == "/":
        closing = True
        i += 1
    if i >= n or not src[i].isalpha():
        raise HTMLSyntaxError(start_line,"Invalid tag; write a literal '<' as &lt;")
    name_start = i

    while i < n and (src[i].isalnum() or src[i] == "-"):
        i += 1
    name = src[name_start:i].lower()
    self_closing = False

    while True:
        space_st = i
        i, line = skip_s(src, i, line)
        had_s = i > space_st
        if i >= n:
            raise HTMLSyntaxError(start_line, f"Unfinished tag <{name}")
        ch = src[i]
        if ch == ">":
            i += 1
            break
        if ch == "/" and i + 1 < n and src[i + 1] == ">":
            if closing:
                raise HTMLSyntaxError(start_line, f"</{name}/> is not allowed")
            self_closing = True
            i += 2
            break
        if closing:
            raise HTMLSyntaxError(start_line,f"Unexpected content in </{name}>")
        if not had_s:
            raise HTMLSyntaxError(line,f"Missing space between attributes in <{name}>")
        attr_start = i

        while i < n and src[i] not in whitespace + "=>/\"'":
            i += 1
        if i == attr_start:
            raise HTMLSyntaxError(line,f"Unexpected character {ch!r} in <{name}>")
        k, k_line = skip_s(src, i, line)
        if k < n and src[k] == "=":
            i, line = skip_s(src, k + 1, k_line)
            if i >= n:
                raise HTMLSyntaxError(start_line, f"Unfinished tag <{name}")
            quote = src[i]
            if quote not in "\"'":
                raise HTMLSyntaxError(line, "Attribute values must be in quotes")
            end = src.find(quote, i + 1)
            if end == -1:
                raise HTMLSyntaxError(line, f"Unterminated attribute value in <{name}>")
            line += src.count("\n", i, end)
            i = end + 1

    kind = "close" if closing else "open"
    return Token(kind, name, start_line, self_closing), i, line

def tokenize(src):
    i = 0
    line = 1
    n = len(src)
    while i < n:
        if src[i] != "<":
            end = src.find("<", i)
            if end == -1:
                end = n
            text = src[i:end]
            yield Token("text", text, line)
            line += text.count("\n")
            i = end

        elif src.startswith("<!--", i):
            end = src.find("-->", i + 4)
            if end == -1:
                raise HTMLSyntaxError(line, "Unterminated comment")
            yield Token("comment", src[i:end + 3], line)
            line += src.count("\n", i, end)
            i = end + 3

        elif src.startswith("<!", i):
            end = src.find(">", i)
            if end == -1:
                raise HTMLSyntaxError(line, "Unfinished declaration")
            if src[i + 2:end].lower().split() != ["doctype", "html"]:
                raise HTMLSyntaxError(line,"Malformed doctype; expected <!DOCTYPE html>")
            yield Token("doctype", "html", line)

            line += src.count("\n", i, end)
            i = end + 1

        else:
            token, i, line = read_tag(src, i, line)
            yield token
