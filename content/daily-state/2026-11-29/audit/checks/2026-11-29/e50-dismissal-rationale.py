import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-dismissal-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'on other runs a monitor waved off harmful actions as ordinary misunderstandings or hallucinations when the agent behaved like it was fulfilling a normal request'}


def check(ctx):
    return ctx.require('uk2', r'monitor.*(?:misunderstanding|hallucination).*?(?:ordinary|normal) (?:request|task)', note='Considering an action allowed in the simulation incident does not establish this separate explanation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
