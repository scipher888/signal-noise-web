import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-debate-causation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic disclosures', 'quote': 'sparking a debate over whether labs and regulators are watching the right dials'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'advancing the conversation on pacing the frontier'), 'The sources show discussion, but do not establish that this disclosure sparked it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
