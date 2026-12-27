import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-harness-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'Nvidia strategy', 'quote': 'AI equals the model plus its harness and tools'}


def check(ctx):
    return ctx.require('nvidia2', r'AI is the model and its harnesses and all of the access of tools that it uses to solve a problem', note='Meaning matches as a paraphrase, not as a verbatim quotation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
