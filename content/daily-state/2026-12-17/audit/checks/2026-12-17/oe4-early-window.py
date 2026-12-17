import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-early-window', 'artifact': 'episode', 'type': 'objection', 'story': 'Gemini Titanium', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'early 48-hour researcher testing disclosure')
    return ctx.ok('framing', q) if ctx.art_has(r'early (?:trials|testing|access)[\s\S]{0,180}(?:48|forty-eight)[- ]hours?') else ctx.fail('framing', q, 'Identify the discovery figures as early 48-hour testing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
