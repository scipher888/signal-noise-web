import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-cleanest-test', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': 'funding wet labs to test AI-generated leads is the cleanest possible way to separate real pattern-finding from plausible-sounding noise'}


def check(ctx):
    return ctx.need(None, None, 'Opinion about the best validation method.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
