import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-gruber-commentary', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic telemetry and retention', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Tech commentary highlighting Seoul National University researcher Martin Steinegger.s stated departure')
    p = r'(?:Gruber|Daring Fireball)[^.!?\n]{0,130}(?:Steinegger|a researcher.s (?:account|decision|stated departure))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish Gruber’s commentary and its cited researcher account from broad evidence of developer sentiment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
