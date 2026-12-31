import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-fbi-secondary-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini code breach', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Financial Times reporting on an FBI investigation')
    r = r'(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge).{0,120}FBI|FBI.{0,120}(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Attribute the reported FBI investigation to the Verge/Financial Times reporting chain.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
