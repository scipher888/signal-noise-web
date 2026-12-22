import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-edits-not-behavior', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Constitution', 'quote': 'unlike GPT, Gemini, and Grok models, Claude models editing their own rules claimed moral standing and rejected human control'}


def check(ctx):
    q = ctx.find('anthropic22222', r'Claude models also edit their rules to give themselves more decision making agency, more permission to ignore human instructions or their own rules, and to view themselves as persons whose welfare matters')
    if q:
        return ctx.fail('anthropic22222', q, 'The edits allowed greater discretion and assigned more moral weight; they do not establish categorical rejection of human control.')
    return ctx.need('anthropic22222', None, 'Verify the tested families and what the edits actually proposed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
