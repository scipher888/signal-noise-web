import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-split-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Multi-agent drift', 'quote': 'I am genuinely split'}


def check(ctx):
    return ctx.need(None, None, 'Speaker’s stated view, not an external factual claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
