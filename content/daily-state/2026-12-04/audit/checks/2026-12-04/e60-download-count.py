import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-download-count', 'artifact': 'episode', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'the first MedGemma passed ten million downloads'}


def check(ctx):
    return ctx.require('medgemma', r'MedGemma has been downloaded over 10 million times')


if __name__ == '__main__':
    run_cli(CLAIM, check)
