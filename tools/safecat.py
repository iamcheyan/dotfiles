#!/usr/bin/env python3
"""Preview config files with credential values masked."""

import argparse
import os
import re
import signal
import sys


FIELD = re.compile(
    rb'''(?P<prefix>
        (?:^[ \t]*(?:(?:export|[-#;])[ \t]+)?|(?P<flow>(?<=[{,])[ \t]*))
        (?P<keyquote>["']?)[a-z0-9_.-]*
        (?:api[_.-]?key|access[_.-]?key(?:[_.-]?id)?|private[_.-]?key|
           token|secret|pass(?:word|wd|phrase)|authorization|cookie)
        (?P=keyquote)[ \t]*[:=])
        (?P<space>[ \t]*)
        (?:
            "(?P<double>(?:[^"\\\r\n]|\\[^\r\n])*+)(?P<double_end>"?) |
            '(?P<single>(?:[^'\r\n]|'')*+)(?P<single_end>'?) |
            (?P<value>(?(flow)[^,}\]\r\n]*|[^\r\n]*))
        )''',
    re.IGNORECASE | re.VERBOSE,
)
COMMENT = re.compile(rb"[ \t]+#")
VISIBLE_END = re.compile(rb"[a-zA-Z0-9_./+=-]{4}")
STARS = b"********"
ENV_ASSIGNMENT = re.compile(rb"^[ \t]*(?:export[ \t]+)?[a-zA-Z_][a-zA-Z0-9_]*[ \t]*=[ \t]*")
# Reveal edges only for simple, single-line scalars, not shell expressions.
ENV_SCALAR = re.compile(rb'''(?P<quote>["']?)(?P<body>[a-zA-Z0-9_./+=-]*)(?P=quote)''')


def mask(value, full):
    if not value:
        return value
    if (not full and len(value) >= 12
            and VISIBLE_END.fullmatch(value[:4]) and VISIBLE_END.fullmatch(value[-4:])):
        return value[:4] + STARS + value[-4:]
    return STARS


def redact(line, full):
    def replace(match):
        prefix = match["prefix"] + match["space"]
        for group, quote in (("double", b'"'), ("single", b"'")):
            if match[group] is not None:
                return prefix + quote + mask(match[group], full) + match[group + "_end"]
        value = match["value"]
        if match["space"] and value.startswith(b"#"):
            return prefix + value  # A comment after an empty assignment.
        comment = COMMENT.search(value)
        body = value[:comment.start()] if comment else value
        body = body.rstrip(b" \t")
        return prefix + mask(body, full) + value[len(body):]

    return FIELD.sub(replace, line)


def env_value_end(value, quote):
    """Find an unquoted inline comment and track common line continuations."""
    escaped = False
    for index, char in enumerate(value):
        if escaped:
            escaped = False
        elif char == 92 and quote != 39:  # Backslash outside single quotes.
            escaped = True
        elif quote:
            if char == quote:
                quote = 0
        elif char in (34, 39):
            quote = char
        elif char == 35 and index and value[index - 1] in b" \t":
            return index, 0, False
    return len(value), quote, escaped


def redact_env(source, full):
    quote = 0
    continued = False
    for line in source:
        body = line.removesuffix(b"\n")
        if body != line:
            body = body.removesuffix(b"\r")
        ending = line[len(body):]
        if quote or continued:
            _, quote, continued = env_value_end(body, quote)
            yield STARS + ending
            continue

        text = body.lstrip(b" \t")
        if not text:
            yield line
            continue
        if text.startswith(b"#"):
            if full:
                yield body[:len(body) - len(text)] + b"# " + STARS + ending
            elif commented := ENV_ASSIGNMENT.match(text[1:]):
                # Disabled assignments can contain real credentials, too.
                yield body[:len(body) - len(text) + 1] + commented[0] + STARS + ending
            else:
                yield line
            continue

        assignment = ENV_ASSIGNMENT.match(body)
        if not assignment:
            _, quote, continued = env_value_end(body, 0)
            yield STARS + ending
            continue

        prefix = assignment[0]
        value = body[assignment.end():]
        # A leading # after whitespace denotes a comment rather than a value.
        if value.startswith(b"#") and prefix[-1:] in (b" ", b"\t"):
            value = b""
        end, quote, continued = env_value_end(value, 0)
        scalar = ENV_SCALAR.fullmatch(value[:end].rstrip(b" \t"))
        if scalar and not (quote or continued):
            delimiter = scalar["quote"]
            yield prefix + delimiter + mask(scalar["body"], full) + delimiter + ending
        else:
            yield prefix + STARS + ending


def preview(source, filename, args):
    name = os.path.basename(filename).lower()
    if args.env or name.endswith(".env") or ".env." in name:
        return redact_env(source, args.full)
    return (redact(line, args.full) for line in source)


def main():
    parser = argparse.ArgumentParser(
        description="Preview config with credentials masked. .env files mask every value. Review before sharing.",
        allow_abbrev=False,
    )
    parser.add_argument("--full", action="store_true", help="hide entire masked values and .env comments")
    parser.add_argument("--env", action="store_true", help="mask all assignments, including on stdin")
    parser.add_argument("files", nargs="*", metavar="FILE", help="read stdin if omitted, or use '-' for stdin")
    args = parser.parse_intermixed_args()

    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    output = sys.stdout.buffer
    status = 0
    for filename in args.files or ["-"]:
        try:
            if filename == "-":
                output.writelines(preview(sys.stdin.buffer, filename, args))
            else:
                with open(filename, "rb") as source:
                    output.writelines(preview(source, filename, args))
        except OSError as error:
            print(f"safecat: {filename!r}: {error.strerror}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
