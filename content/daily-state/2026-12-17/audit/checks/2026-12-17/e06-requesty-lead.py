import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-requesty-lead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': 'a Requesty benchmark putting DeepSeek V4.1 Flash 1214 ahead of Gemini 4 Neon and GPT-6.3 Astra'}


def check(ctx):
    q = ctx.find('requestyai', r'DeepSeek v4\.1 Flash.*internal coding benchmark.*beating Gemini 4 Neon.*including 6\.3 Astra')
    v = ctx.find('deepseek', r'DeepSeek V4\.1 Flash 1214 solved 113 of 129 real Go backend tasks')
    return ctx.ok('requestyai', q, v) if q and v else ctx.need('requestyai', q, 'Verify both comparisons and the exact build.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
