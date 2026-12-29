import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-three-voices', 'artifact': 'episode', 'type': 'number', 'story': 'Open versus closed', 'quote': 'the open-versus-closed debate sharpened across three voices'}


def check(ctx):
    q = ctx.find('snowden', r'Hinton fears an AI.*wants open weights banned')
    if q and ctx.find('ezradulis', r'Edward Snowden says ChatGPT.*closed-weight') and ctx.find('snowden2', r'DeepSeek engineer Liu Shengyu reflects'):
        return ctx.ok('snowden', q, 'The three named perspectives are documented; sharpened is editorial characterization.')
    return ctx.need('snowden', q, 'Need all three named voices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
