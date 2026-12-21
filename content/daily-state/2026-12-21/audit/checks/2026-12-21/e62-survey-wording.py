import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-survey-wording', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI household spending', 'quote': 'surveyed households'}


def check(ctx):
    return ctx.support_or_contradict('framing', r'PNC Economics.*household survey', r'PNC Economics US consumer payment sample data', 'The framing identifies payment sample data, not survey responses.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
