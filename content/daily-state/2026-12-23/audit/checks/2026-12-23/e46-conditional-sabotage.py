import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-conditional-sabotage', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'could plausibly pull off undetected sabotage if motivated'}


def check(ctx):
    return ctx.require('metr', r'serious sabotage without being caught or stopped.*if they were motivated to', r'internal agents.*would plausibly have been able.*without getting caught')


if __name__ == '__main__':
    run_cli(CLAIM, check)
