import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-holton-analysis', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Clark Holton at Mooth published intercepted traffic and bundle analysis'}


def check(ctx):
    return ctx.require('chatgpt', r'Clark Holton\s*Follow @Mooth1119', r'Through static reverse engineering of the Electron bundles.*HTTPS traffic interception', r'The capture below shows the intercepted payload')


if __name__ == '__main__':
    run_cli(CLAIM, check)
