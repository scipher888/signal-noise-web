import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-copes-harness-testing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': "Copes tested Huang's claim that AI equals the model plus its harness and tools"}


def check(ctx):
    return ctx.require('nvidia2', r'One sentence from Huang jumped out', r'AI is the model and its harnesses and all of the access of tools', r'I saw this firsthand.*benchmarked Mistral 5 Flash and Nano', r'dropped that same Nano model into OpenCode')


if __name__ == '__main__':
    run_cli(CLAIM, check)
