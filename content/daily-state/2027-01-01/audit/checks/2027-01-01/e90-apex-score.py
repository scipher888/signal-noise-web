import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-apex-score', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'eighty-four percent on Mercor APEX Agents'}


def check(ctx):
    return ctx.require('spacexsi2', r'Mercor APEX-Agents: On APEX-Agents 1\.1 \(Pass@1\), Grok 5 jumps from 70\.0% to 84\.0%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
