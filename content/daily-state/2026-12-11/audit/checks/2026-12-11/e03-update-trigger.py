import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-update-trigger', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'not because an AI went rogue, but because its newest internal model is outrunning the tests meant to keep it in check'}


def check(ctx):
    q = ctx.find('anthropic', r'makes it inherently harder than before to be confident in our assessments')
    if q:
        return ctx.fail('anthropic', q, 'Reduced assessment confidence does not establish that the model is outrunning its safeguards.')
    return ctx.need('anthropic', None, 'Check the distinction between assessment confidence and safeguard effectiveness.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
