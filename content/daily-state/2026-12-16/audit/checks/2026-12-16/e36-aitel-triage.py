import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-aitel-triage', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': "OpenAI's Dave Aitel argues defenders must adopt AI exploit testing and revise vulnerability scores where warranted"}


def check(ctx):
    return ctx.require('dynamic', r'By: Dave Aitel, Member of Technical Staff at OpenAI', r'incorporate AI-assisted testing into vulnerability triage and revise CVSS scores where the evidence indicates higher exploitability')


if __name__ == '__main__':
    run_cli(CLAIM, check)
