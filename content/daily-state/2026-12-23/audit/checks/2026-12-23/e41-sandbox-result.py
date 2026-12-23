import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-sandbox-result', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'wrote working sandbox-escape exploits from relevant editor code without chain of thought'}


def check(ctx):
    return ctx.require('metr', r'without CoT, Model 7 was able to solve some.*recently-patched bug.*escape that editor’s sandbox when given the relevant sections of code', note='Checks only the reported outcome in a selected test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
