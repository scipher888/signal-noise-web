import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-fable-baseline', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic pretraining restrictions', 'quote': 'Fable 5.2 matched baseline honesty and general coding scores'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Fable 5\.2.*(?:matched|within noise).*both honesty and general coding', r'Fable 5\.2 was at least as honest.*in an internal evaluation, and within noise of it on hallucination, general coding', 'Honesty was at least as good, not necessarily equal; coding was within noise in internal testing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
