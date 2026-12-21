import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-report-timing', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'OpenAI published a preliminary incident report Sunday evening on EIM1'}


def check(ctx):
    q = ctx.find('openai2', r'company said on Sunday evening.*experimental internal model, EIM1')
    p = ctx.find('openai', r'This report summarizes our preliminary findings')
    return ctx.ok('openai2', q, 'The primary report identifies its findings as preliminary: ' + p) if q and p else ctx.need('openai2', q, 'Need both the timing and preliminary status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
