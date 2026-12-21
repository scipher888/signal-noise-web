import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-claude-average', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'Claude averages forty-five dollars'}


def check(ctx):
    return ctx.require('a16z2', r'Average monthly spend per paying household', r'Claude: \$45\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
