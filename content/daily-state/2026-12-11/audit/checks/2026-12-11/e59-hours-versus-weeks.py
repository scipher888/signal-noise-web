import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-hours-versus-weeks', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'in hours instead of weeks'}


def check(ctx):
    return ctx.require('openai2', r'3D map of a protein in hours—an analysis that usually takes weeks', note='A reported example compared with usual analysis time, not a benchmark-wide speedup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
