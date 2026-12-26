import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-claude-code-evals', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'running several evaluations in Claude Code'}


def check(ctx):
    return ctx.require('ling', r'We report Almost Solved scores .*using Claude Code', r'We report binary resolved scores.*using Claude Code', r'All models are evaluated using Claude Code v2\.1\.152')


if __name__ == '__main__':
    run_cli(CLAIM, check)
