import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-defender-testing', 'artifact': 'episode', 'type': 'opinion', 'story': 'Adaptive exploits', 'quote': 'defenders must test live exploitability with the same tools'}


def check(ctx):
    return ctx.need('dynamic', ctx.find('dynamic', r'defenders need to measure exploitability with those same capabilities'), 'Normative recommendation; applicability needs human review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
