import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-all-trials', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Adaptive exploits', 'quote': 'achieved remote code execution in every trial'}


def check(ctx):
    return ctx.require('dynamic', r'GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed', r'Our tests also expanded on public reports by showing that the vulnerability can yield both information disclosure and remote code execution', note='Applies to the reported test conditions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
