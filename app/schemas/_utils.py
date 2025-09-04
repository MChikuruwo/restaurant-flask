# small helper to convert camelCase JSON from frontends (like your Java DTO names)
def camel_to_snake(s: str) -> str:
    out = []
    for ch in s:
        if ch.isupper():
            out.append('_')
            out.append(ch.lower())
        else:
            out.append(ch)
    return ''.join(out).lstrip('_')