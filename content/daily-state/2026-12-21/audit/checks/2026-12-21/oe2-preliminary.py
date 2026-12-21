import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-preliminary', 'artifact': 'episode', 'type': 'objection', 'story': 'EIM1 incident', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'findings are preliminary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:preliminary|initial|provisional).{0,40}(?:incident report|findings|assessment)') else ctx.fail('framing', q, 'Label the findings or incident report preliminary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
