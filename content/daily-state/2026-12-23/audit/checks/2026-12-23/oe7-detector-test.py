import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-detector-test', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude science backlash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'physical detector test scheduled for early 2027')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:detector|Pathfinder|hardware)[^.!?]{0,100}(?:test|first run)[^.!?]{0,50}early (?:2027|twenty twenty.seven)|(?:test|first run)[^.!?]{0,90}early (?:2027|twenty twenty.seven)') else ctx.fail('framing', q, 'State that the physical detector test is scheduled for early 2027.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
