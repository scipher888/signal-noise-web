import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-continuing-subagents', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'a lead agent and sixteen continuing subagents tasked with chip optimization'}


def check(ctx):
    return ctx.require('openai22', r'configured Codex to use EIM-1.*for chip software optimization work', r'consisted of a lead agent and 16 subagents', r'By the start of the festival, all 17 continuing agents had used')


if __name__ == '__main__':
    run_cli(CLAIM, check)
