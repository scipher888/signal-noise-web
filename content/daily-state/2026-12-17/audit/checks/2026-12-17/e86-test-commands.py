import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-test-commands', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': '1214 ran forty-three percent more test commands in fewer turns'}


def check(ctx):
    q = ctx.find('deepseek', r'1214 runs 43% more commands \(builds, tests, greps\)')
    return ctx.fail('deepseek', q, 'The 43% covers all commands, not the test-command subset. The fewer-turn comparison also has a shared-solved-task qualifier.') if q else ctx.need('deepseek', None, 'Verify command category and median-turn population.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
