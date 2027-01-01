import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-rust-opt-out', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'the Rust runtime honored the opt-out'}


def check(ctx):
    return ctx.require('chatgpt', r'The Rust runtime honors the local opt-out and shuts down its analytics queue')


if __name__ == '__main__':
    run_cli(CLAIM, check)
