import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-nano-footprint', 'artifact': 'episode', 'type': 'number', 'story': 'Cohere Transcribe', 'quote': 'Nano runs under one gigabyte'}


def check(ctx):
    q = ctx.find('cohere2', r'The full model is 4\.32GB while the Nano model is just 933MB')
    return ctx.need('cohere2', q, '933 MB supports model size, not a sub-1 GB runtime memory requirement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
