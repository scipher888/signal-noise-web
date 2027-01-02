import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-lora', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'three LoRA rounds'}


def check(ctx):
    return ctx.require('pewdiepie', r'Fine-tune: three LoRA rounds')


if __name__ == '__main__':
    run_cli(CLAIM, check)
