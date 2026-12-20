import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-contributor-reaction', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude boycott', 'quote': 'You cannot build on years of open tooling and publishing, quietly degrade models or gate pretraining research, and expect contributors to stay polite'}


def check(ctx):
    return ctx.need('fchollet', ctx.find('fchollet', r'Anthropic was built on JAX'), 'Opinion about the reaction developers should expect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
