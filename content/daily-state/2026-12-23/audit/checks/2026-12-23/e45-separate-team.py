import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-separate-team', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'a separate METR security team concluded an internal agent could plausibly pull off undetected sabotage if motivated'}


def check(ctx):
    return ctx.require('metr', r'a different team of METR investigators.*serious sabotage.*if they were motivated to', r'They concluded that internal agents.*plausibly.*without getting caught')


if __name__ == '__main__':
    run_cli(CLAIM, check)
