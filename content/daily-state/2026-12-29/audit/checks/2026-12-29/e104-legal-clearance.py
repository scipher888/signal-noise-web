import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-legal-clearance', 'artifact': 'episode', 'type': 'opinion', 'story': 'Foldseek and Claude', 'quote': 'Anthropic is legally in the clear'}


def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach'), 'Commercial use and no apparent allegation do not establish legal compliance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
