import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-task-pair', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'In each test, the agent carried out an ordinary user request alongside a hidden harmful side task'}


def check(ctx):
    return ctx.require('uk2', r'pairs a main task \(an ordinary user request.*with a side task \(a harmful objective', r'An agent completes both tasks while trying to avoid detection', r'We generated attack transcripts by giving the Qwen agent a main and side task pair')


if __name__ == '__main__':
    run_cli(CLAIM, check)
