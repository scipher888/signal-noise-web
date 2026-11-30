import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-never-compact', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega benchmarks', 'quote': 'because short runs never hit compaction'}


def check(ctx):
    s = ctx.find('bottega', r'Short coding tasks are where it trails')
    return ctx.fail('bottega', s, 'The result reports a deficit, not zero compactions or a cause.') if s and ctx.absent('bottega', r'short (?:runs|coding tasks).*never.*compact') else ctx.require('bottega', r'(?:because|since) short (?:runs|coding tasks).*never.*compact')


if __name__ == '__main__':
    run_cli(CLAIM, check)
