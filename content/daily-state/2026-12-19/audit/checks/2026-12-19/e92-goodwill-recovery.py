import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-goodwill-recovery', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic pretraining restrictions', 'quote': 'the goodwill lost from earlier quiet degradations will take far longer to rebuild than any model update'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'triggering the safeguard invisibly was the wrong choice'), 'The source does not quantify goodwill or recovery time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
