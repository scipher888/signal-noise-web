import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-live-streams', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'Skydive streams live desktop video and voice audio tokens'}


def check(ctx):
    return ctx.require('openai', r'Skydive instead sends a live video feed of the entire desktop', r'your voice goes straight into the model as a stream of audio tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
