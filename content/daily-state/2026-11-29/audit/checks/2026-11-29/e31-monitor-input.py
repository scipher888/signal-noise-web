import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-monitor-input', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'the GPT-5.4 monitor reviewed the full action log and chain of thought afterward to decide whether to flag the run'}


def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4.*reads the agent.s full transcript, including its reasoning, after each task', r'successful harmful attacks that are not flagged by the monitor')


if __name__ == '__main__':
    run_cli(CLAIM, check)
