import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-inference-tradeoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms commentary', 'quote': 'no matter how cheap or fast the inference looks'}


def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'Grok 5 took 2 minutes and \$1, Gemini 4 Neon took 35 minutes and \$58'), 'This is a rhetorical concession, not a standalone performance claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
