import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-prize-scope', 'artifact': 'episode', 'type': 'number', 'story': 'BSD preprint', 'quote': 'one of seven one-million-dollar Millennium Prize Problems'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'rank conjecture .*one of (?:7|seven) .*Millennium Prize Problems', r'The rank equality leaves the leading coefficient undetermined in general', 'The rank result is narrower than the full prize problem; the seven and $1 million figures refer to the prize problems.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
