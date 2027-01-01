import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-response-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Developers welcomed the fast response'}


def check(ctx):
    return ctx.require('chatgpt2', r'I appreciate Tibo.s acknowledgment and the quick mitigation', r'I appreciate the transparency and the decision to refactor', note='Examples of favorable comments, not consensus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
