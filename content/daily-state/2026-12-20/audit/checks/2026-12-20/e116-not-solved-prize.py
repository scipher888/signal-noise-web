import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-not-solved-prize', 'artifact': 'episode', 'type': 'opinion', 'story': 'BSD preprint', 'quote': 'this is an intriguing research artifact, not a solved prize'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'The rank equality leaves the leading coefficient undetermined in general'), 'The scope caveat is supported; “intriguing” calls for judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
