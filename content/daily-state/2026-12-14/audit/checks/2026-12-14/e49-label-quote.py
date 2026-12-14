import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-label-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'Amodei and Model 7', 'quote': 'livid and gaslighting'}


def check(ctx):
    return ctx.support_or_contradict('thezvi', r'descriptions of the activations.*[“"]livid and gaslighting[”"]', r'descriptions of the activations.*I.m livid[,”" ]+.*[“"]gaslighting[,”"]', 'The source gives separate labels, not this exact continuous quotation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
