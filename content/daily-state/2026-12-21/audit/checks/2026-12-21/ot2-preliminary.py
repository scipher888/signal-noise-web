import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-preliminary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'EIM1 training disclosure', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'findings are preliminary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:preliminary|initial|provisional).{0,35}(?:incident report|findings|assessment)') else ctx.fail('framing', q, 'Label the incident report or its findings preliminary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
