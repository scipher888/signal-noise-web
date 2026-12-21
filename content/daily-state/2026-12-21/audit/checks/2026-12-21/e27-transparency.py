import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-transparency', 'artifact': 'episode', 'type': 'comparison', 'story': 'EIM1 incident', 'quote': "OpenAI's increased transparency since its Hugging Face incident"}


def check(ctx):
    return ctx.require('ramez', r'I really appreciate OpenAI.s increased transparency since HuggingFace', note='Supports Naam’s assessment, not an independent measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
