import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-flash-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': 'DeepSeek V4.1 Flash at under three dollars versus four dollars and fifty cents'}


def check(ctx):
    return ctx.support_or_contradict('bottega', r'\$2\.79 against \$4\.50\b', r'\$2\.79 against \$4\.52\b', 'The DeepSeek row meets the under-$3 bound but lists $4.52, not $4.50.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
