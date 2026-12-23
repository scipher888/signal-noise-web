import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-exclusive-cause', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'only through relentless adversarial harnesses and human physics checks'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'we narrowed our focus to what to build, chose the published results.*judged whether the physics made sense'), 'The post describes these checks, but does not establish the exclusive causal claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
