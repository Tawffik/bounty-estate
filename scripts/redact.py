"""Credential redaction for the writers. One function, called where words become a line."""
import re

# Provider prefixes main named: thk_ (Token Harbor), xpl_ (Experiential Labs), sk-num (Numes).
# The rest are the same class of value and cost nothing to catch; drop any line to narrow it.
PATTERNS = [
    (re.compile(r'\bthk_[A-Za-z0-9_\-]{20,}'), 'redacted: provider key'),
    (re.compile(r'\bxpl_[A-Za-z0-9_\-]{20,}'), 'redacted: provider key'),
    (re.compile(r'\bsk-num[A-Za-z0-9_\-]{16,}'), 'redacted: provider key'),
    (re.compile(r'\bsk-(?:proj-|ant-|or-)[A-Za-z0-9_\-]{16,}'), 'redacted: provider key'),
    (re.compile(r'\bgh[pousr]_[A-Za-z0-9]{36,}'), 'redacted: provider token'),
    (re.compile(r'\bgithub_pat_[A-Za-z0-9_]{22,}'), 'redacted: provider token'),
    (re.compile(r'\bAKIA[0-9A-Z]{16}\b'), 'redacted: aws key id'),
    (re.compile(r'\bAIza[0-9A-Za-z_\-]{35}\b'), 'redacted: google key'),
    # Telegram secrets start AA after the id. Without that anchor the pattern matches archive timestamps
    # (cdx.txt: "1776968958:K..."), which is 900 false positives in bounty-targets' tree; bounty-targets'
    # own scanner uses the same AA anchor for the same reason.
    (re.compile(r'\b\d{8,10}:AA[A-Za-z0-9_-]{30,}\b'), 'redacted: bot token'),
    (re.compile(r'\beyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}'), 'redacted: session token'),
    (re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), 'redacted: private key'),
]

def redact(text):
    """Replace credential-shaped values with a plain marker, leaving the sentence around them."""
    if not text:
        return text
    for rx, mark in PATTERNS:
        text = rx.sub(mark, text)
    return text
