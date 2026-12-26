import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-apparent-biosafety', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Opus training data', 'quote': 'over apparent biosafety rules'}


def check(ctx):
    return ctx.require('opus', r'Wu says.*apparently due to biosafety concerns', note='The source supports a suspected biosafety rationale, not identification of a specific rule.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
