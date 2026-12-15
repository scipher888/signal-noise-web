import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-deepseek-harness', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepSeek Flash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'coding agent scores used the Claude Code harness')
    return ctx.ok('framing', q) if ctx.art_has(r'Claude Code harness') else ctx.fail('framing', q, 'Disclose the Claude Code harness for the coding-agent scores.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
