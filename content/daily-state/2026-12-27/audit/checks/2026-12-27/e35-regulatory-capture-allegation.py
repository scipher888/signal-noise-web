import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-regulatory-capture-allegation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Anti-gatekeeping critics accuse Anthropic and OpenAI of pursuing regulatory capture under safety rhetoric and degrading public models with refusals'}


def check(ctx):
    return ctx.require('ai_emeraldapple', r'paternalistic safety and refusals degrade the AI that the masses are allowed to use', r'Anthropic and OpenAI are trying to sprint towards regulatory capture under the guise of safety')


if __name__ == '__main__':
    run_cli(CLAIM, check)
