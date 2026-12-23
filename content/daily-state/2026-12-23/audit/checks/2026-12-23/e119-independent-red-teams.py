import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-independent-red-teams', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind oversight agent', 'quote': 'means little until independent red teams try to break it'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Company-reported early assessment.*independent replication not established'), 'How much weight to give the result is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
