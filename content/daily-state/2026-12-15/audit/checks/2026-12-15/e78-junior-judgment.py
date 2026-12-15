import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-junior-judgment', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'automation erodes how junior researchers build judgment'}


def check(ctx):
    q = ctx.find('openai22', r'As more research is automated, how will new researchers gain the experience needed to exercise independent judgment')
    return ctx.fail('openai22', q, 'The source poses a training question; it does not assert an observed causal effect.') if q else ctx.need('openai22', None, 'Verify whether erosion is asserted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
