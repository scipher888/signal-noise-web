import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-naam-proposal', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': "Ramez Naam praised OpenAI's increased transparency since its Hugging Face incident and urged an independent safety board"}


def check(ctx):
    return ctx.require('ramez', r'@ramez: I really appreciate OpenAI.s increased transparency since HuggingFace', r'Policy proposal I support: An .NTSB. for AI', r'An agency whose job it is simply to investigate AI safety')


if __name__ == '__main__':
    run_cli(CLAIM, check)
