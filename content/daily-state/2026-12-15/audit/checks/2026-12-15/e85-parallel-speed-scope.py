import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-parallel-speed-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': 'it uses parallel tool calls to speed up coding and computer use'}


def check(ctx):
    q = ctx.find('deepseek', r'uses parallel tool calls to significantly reduce the number of waits for tool results and greatly shortens end-to-end task time')
    return ctx.need('deepseek', q, 'General task speedup is reported; the supplied wording does not isolate parallel calls as the speedup mechanism in both task classes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
