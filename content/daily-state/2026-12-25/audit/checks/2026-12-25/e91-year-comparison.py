import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-year-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI capability index', 'quote': 'its top score climbed roughly twenty-two points in twenty twenty-six after a nine-point gain in twenty twenty-five'}


def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025')
    return ctx.fail('openai2', q, 'Both gains are approximate; the artifact retains that qualifier only for 2026.') if q else ctx.need('openai2', None, 'Need both gains and qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
