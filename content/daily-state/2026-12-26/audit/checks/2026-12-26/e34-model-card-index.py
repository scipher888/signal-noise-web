import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-model-card-index', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': 'Its model card reports an Artificial Analysis Intelligence Index jump from thirty to forty-one over Ling-3.2-flash'}


def check(ctx):
    return ctx.require('ling', r'At the same parameter scale as Ling-3\.2-flash, Ling-3\.3-flash scores 41 on the Artificial Analysis Intelligence Index v5\.1\.1, up 11 points from 30')


if __name__ == '__main__':
    run_cli(CLAIM, check)
