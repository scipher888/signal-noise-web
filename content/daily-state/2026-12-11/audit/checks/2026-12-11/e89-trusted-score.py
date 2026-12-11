import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-trusted-score', 'artifact': 'episode', 'type': 'opinion', 'story': 'Cross-report synthesis', 'quote': 'Where labs grade themselves behind redactions and citizens weigh personal gains against collective anxiety, nobody has a trusted way to settle the score.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial conclusion about trust across the stories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
