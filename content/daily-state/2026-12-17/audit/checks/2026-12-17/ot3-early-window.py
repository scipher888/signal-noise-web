import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-early-window', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini Titanium launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'early 48-hour researcher testing disclosure')
    return ctx.ok('framing', q) if ctx.art_has(r'early [^.!?]{0,100}(?:48|forty-eight)[- ]hours?') else ctx.fail('framing', q, 'Give the early 48-hour context for the discovery count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
