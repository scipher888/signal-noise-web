import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-ligo-benchmark', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'With Ligo Biosciences, OpenAI introduced CryoAnalysisBench'}


def check(ctx):
    return ctx.require('openai', r'We are introducing CryoAnalysisBench', r'we built CryoAnalysisBench with Ligo Biosciences')


if __name__ == '__main__':
    run_cli(CLAIM, check)
