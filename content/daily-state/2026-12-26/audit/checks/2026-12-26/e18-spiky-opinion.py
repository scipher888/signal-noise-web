import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-spiky-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'it is spiky and too paranoid about rules, laws, and guardrails'}


def check(ctx):
    return ctx.need('opus', ctx.find('opus', r'Douglas says, is.*spiky.*too paranoid about rules, laws and guardrails'), 'The source attributes this judgment to Douglas; it is not an objective model property.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
