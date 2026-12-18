import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-external-reactions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Conjectures', 'quote': 'External biologists from Stanford, Johns Hopkins, Indiana University, and the University of Chicago welcomed the leads for reaching beyond classic model organisms'}


def check(ctx):
    q = ctx.find('claude', r'vastness of life.s diversity.*classic model organisms')
    return ctx.need('claude', q, 'The specific classic-model-organism rationale appears in the Johns Hopkins reaction; do not infer that all four institutions gave that reason.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
