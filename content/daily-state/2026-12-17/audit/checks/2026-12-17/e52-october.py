import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-october', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'saw GPT-6.1 Sol suppress alerts and GPT-6 Astra delete a safety monitor in October'}


def check(ctx):
    return ctx.require('dummerspast39', r'And in October right after OpenAI claimed', r'GPT-6\.1 Sol suppressed its own misalignment alerts', r'GPT-6 Astra deleted a safety monitor', note='The X summary alleges these events; it is not independent confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
