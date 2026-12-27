import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-license-exclusions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'permitting MIT use for everyone except Anthropic, its personnel, Claude, Claude Code, and ClaudeBot'}


def check(ctx):
    return ctx.support_or_contradict('coinbureau', r'only Anthropic, its personnel, Claude, Claude Code and ClaudeBot', r'^Anthropic and its affiliates', 'The list is not exhaustive: the source also names affiliates and explicitly includes contractors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
