import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-opt-outs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI telemetry', 'quote': 'even with model training off and local analytics disabled'}


def check(ctx):
    return ctx.require('chatgpt2', r'This also happened after I disabled analytics locally and turned off Improve the model for everyone')


if __name__ == '__main__':
    run_cli(CLAIM, check)
