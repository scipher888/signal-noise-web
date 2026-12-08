import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-cli-task-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MIT–Anthropic trial', 'quote': 'the command-line tool stayed mostly inside coding and robustness checks rather than broader tasks like organizing qualitative text'}


def check(ctx):
    return ctx.require('anthropic', r'Treated participants primarily increased AI use to do coding and robustness checks', r'patterns of use among early adopters suggest.*categorize a substantial corpus of qualitative text', note='This describes observed use, not a restriction on what the tool can do.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
