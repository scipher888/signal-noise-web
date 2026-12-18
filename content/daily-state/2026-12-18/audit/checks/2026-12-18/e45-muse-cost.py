import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-muse-cost', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'Artificial Analysis notes Muse Ember 1.1 undercuts Nano on cost per task'}


def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Nano \(max\) costs \$0\.48 per Intelligence Index task', r'Muse Ember 1\.1 \(max\) scores higher \(41\) at \$0\.08, about a sixth of Nano.s Cost per Task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
