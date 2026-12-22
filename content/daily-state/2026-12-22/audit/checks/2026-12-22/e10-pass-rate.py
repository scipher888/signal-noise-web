import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-pass-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Voyager', 'quote': 'ninety percent of max-effort designs meeting criteria'}


def check(ctx):
    return ctx.require('openai', r'At maximum reasoning effort, 90% of designs from our model met all three criteria')


if __name__ == '__main__':
    run_cli(CLAIM, check)
