import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-harder', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent memory', 'quote': 'a harder engineering problem around keeping foreground interaction and background state in sync'}


def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'makes the hard part the gap'), 'A commenter identifies a difficulty but does not measure relative engineering difficulty.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
