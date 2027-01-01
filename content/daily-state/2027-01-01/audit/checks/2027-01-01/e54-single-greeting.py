import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-single-greeting', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI telemetry', 'quote': 'a single greeting'}


def check(ctx):
    return ctx.require('chatgpt', r'Sending a single greeting in ChatGPT Desktop triggers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
