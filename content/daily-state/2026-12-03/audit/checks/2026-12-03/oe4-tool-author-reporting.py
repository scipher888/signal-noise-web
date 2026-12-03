import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-tool-author-reporting', 'artifact': 'episode', 'type': 'objection', 'story': 'Post-quantum audit tool', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported open-source repository')
    if not q:
        return ctx.need('framing', None, 'Author-reporting caveat not found in framing.')
    p = r'author[- ]reported|(?:according to|as reported by)\s+(?:the repository(?: author)?|peteyburn|0xburn)|(?:peteyburn|0xburn|the (?:tool|repository) author)\s+(?:reports|says|describes|documented)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the tool evidence to the repository author.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
