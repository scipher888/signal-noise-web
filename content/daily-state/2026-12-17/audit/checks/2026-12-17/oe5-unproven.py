import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-unproven', 'artifact': 'episode', 'type': 'objection', 'story': 'Four-state lawsuit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'allegations remain unproven legal claims')
    return ctx.ok('framing', q) if ctx.art_has(r'allegations (?:remain|are) unprov(?:ed|en)|not (?:yet )?proved in court') else ctx.fail('framing', q, 'State that underlying allegations are unproven.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
