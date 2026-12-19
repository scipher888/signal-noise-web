import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-labs-tighten-controls', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'flagship labs tighten controls over who can push frontier research in the cloud'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Starting with our next Opus model, we will block research on pretraining'), 'One lab’s policy does not establish a trend across flagship labs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
