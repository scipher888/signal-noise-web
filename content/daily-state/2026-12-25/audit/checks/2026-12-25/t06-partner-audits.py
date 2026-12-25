import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-partner-audits', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini medical benchmarks', 'quote': 'partner audits flagged factual slips'}


def check(ctx):
    return ctx.require('gemini4', r'Post-run audits of every tool call by Gamow Labs.*documenting biological limits and factual slips')


if __name__ == '__main__':
    run_cli(CLAIM, check)
