import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-foreground', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'Its dual-stream design runs a foreground voice model for turn-taking and interruptions'}


def check(ctx):
    s = ctx.find('qwen', r'foreground model interprets user intent, responds naturally, and manages turn-taking')
    if not s: return ctx.need('qwen', None, 'Foreground role not confirmed.')
    return ctx.require('alibaba_qwen', r'Interleaved dual-stream architecture', r'model corrects barge-ins and false stops', note=s)


if __name__ == '__main__':
    run_cli(CLAIM, check)
