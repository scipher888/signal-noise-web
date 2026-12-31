import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-weekly-cap', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'a two-hundred-dollar weekly cap'}


def check(ctx):
    return ctx.require('spacex', r'Tesla capped employee AI spending at \$200 a week unless they get approval to go over')


if __name__ == '__main__':
    run_cli(CLAIM, check)
