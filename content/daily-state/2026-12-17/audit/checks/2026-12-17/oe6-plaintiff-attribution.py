import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-plaintiff-attribution', 'artifact': 'episode', 'type': 'objection', 'story': 'Four-state lawsuit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'allegations regarding model escapes and hacking incidents reflect plaintiffs')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:complaint|filings|plaintiffs|states)[^.!?]{0,100}alleg(?:e|es|ations)|according to (?:the complaint|the states|the plaintiffs)') else ctx.fail('framing', q, 'Attribute disputed conduct to plaintiffs or filings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
