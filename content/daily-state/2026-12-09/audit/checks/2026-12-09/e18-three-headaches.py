import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-three-headaches', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic Authorization', 'quote': 'That shortcut creates three headaches at once'}


def check(ctx):
    return ctx.require('anthropic', r'Systems can.t tell which agent is calling', r'Agents often get more access than they need', r'Cutting off one agent means replacing the key for all of them', note='Checks the three distinct listed consequences.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
