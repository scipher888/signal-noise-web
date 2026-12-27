import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-four-bit-overstatement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed AI', 'quote': 'running four-bit locally on a forty-eight-gigabyte MacBook Pro'}


def check(ctx):
    return ctx.support_or_contradict('open', r'all three.*ran at 4-bit.*48GB MacBook Pro', r'we ran a short.*on a 48GB MacBook Pro.*across several quantization and file-format schemes', 'The local runs used multiple schemes, and the headline ECI scores use native precision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
