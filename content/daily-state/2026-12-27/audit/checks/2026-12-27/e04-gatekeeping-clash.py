import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-gatekeeping-clash', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'an anti-gatekeeping clash between open-weight advocates and closed labs'}


def check(ctx):
    return ctx.require('ai_emeraldapple', r'advocates for anti-gatekeeping.*refusals degrade.*closed institutions', r'Anthropic and OpenAI are trying to sprint towards regulatory capture')


if __name__ == '__main__':
    run_cli(CLAIM, check)
