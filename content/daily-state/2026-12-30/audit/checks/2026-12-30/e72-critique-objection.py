import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-critique-objection', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'Navon submitted a thirty-five-page critique objecting to barring severe or irreversible harm in the world'}


def check(ctx):
    return ctx.require('wallyrashid', r'In a 35-page response, he wrote', r'Navon also objected to a line saying Claude should not take actions that could cause .severe or irreversible harm in the world', note='The interview corroborates the length; Rashid supplies the specific objection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
