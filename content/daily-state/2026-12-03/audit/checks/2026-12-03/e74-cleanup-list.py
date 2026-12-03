import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-cleanup-list', 'artifact': 'episode', 'type': 'attribution', 'story': 'Vox audit prompt', 'quote': 'flags older MD5, SHA-1, and AES-128 cleanup'}


def check(ctx):
    return ctx.require('voxyz_ai', r'Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256', note='The prompt distinguishes legacy hash cleanup from the AES key-length recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
