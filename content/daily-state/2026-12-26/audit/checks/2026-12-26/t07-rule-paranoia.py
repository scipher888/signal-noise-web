import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-rule-paranoia', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'Opus training data', 'quote': 'unintentional rule paranoia'}


def check(ctx):
    return ctx.need('opus', ctx.find('opus', r'Douglas says, is.*too paranoid about rules'), 'This is Douglas’s characterization, not an independently established diagnosis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
