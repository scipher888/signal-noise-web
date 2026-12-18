import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-hypothetical-failure', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'Even if nine out of ten conjectures fail at the bench'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Some will undoubtedly prove false'), 'Nine out of ten is a hypothetical, not a sourced failure-rate estimate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
