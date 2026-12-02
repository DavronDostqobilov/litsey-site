import re


NEW_ALPHABET_REPLACEMENTS = (
    (re.compile(r"O['\u2018\u2019\u02bb\u02bc]"), "Ö"),
    (re.compile(r"o['\u2018\u2019\u02bb\u02bc]"), "ö"),
    (re.compile(r"G['\u2018\u2019\u02bb\u02bc]"), "Ğ"),
    (re.compile(r"g['\u2018\u2019\u02bb\u02bc]"), "ğ"),
    (re.compile(r"SH"), "Ş"),
    (re.compile(r"Sh"), "Ş"),
    (re.compile(r"sh"), "ş"),
    (re.compile(r"CH"), "Ç"),
    (re.compile(r"Ch"), "Ç"),
    (re.compile(r"ch"), "ç"),
)


def to_new_uzbek_alphabet(text):
    for pattern, replacement in NEW_ALPHABET_REPLACEMENTS:
        text = pattern.sub(replacement, text)
    return text


class UzbekNewAlphabetMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        language_code = getattr(request, "LANGUAGE_CODE", "")
        content_type = response.get("Content-Type", "")
        content = getattr(response, "content", None)
        if (
            language_code == "uz"
            and "text/html" in content_type
            and not request.path.startswith("/admin/")
            and getattr(response, "streaming", False) is False
            and isinstance(content, bytes)
        ):
            charset = response.charset or "utf-8"
            html = content.decode(charset)
            response.content = to_new_uzbek_alphabet(html).encode(charset)

        return response
