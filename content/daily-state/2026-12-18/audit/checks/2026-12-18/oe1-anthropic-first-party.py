import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-first-party', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Conjectures', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and grant program')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Anthropic (?:reports|says|announced)|company[- ]reported[^.!?]*conjectures') else ctx.fail('framing', q, 'Identify Anthropic as the first-party source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
