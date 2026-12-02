import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-total-parameters-and-moe', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'a one point one trillion parameter mixture-of-experts coding model'}


def check(ctx):
    q = ctx.find('jeffbezos', r'1\.1 trillion parameter mixture-of-experts model')
    c = ctx.find('amazon', r'frontier open weight model for software engineering and agentic workflows')
    if q and c:
        return ctx.ok('jeffbezos', q, 'AWS identifies software engineering as a target use.')
    return ctx.need('jeffbezos', q, 'Verify both model size and architecture and the coding focus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
