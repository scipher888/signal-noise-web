import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-distinct-errors', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': "Grok five's distinct error patterns"}


def check(ctx):
    return ctx.require('spacexsi2', r'GDPx domain scores diverge sharply from Claude.s profile.*failure-mode analysis shows fundamentally different error patterns', note='Patel’s assessment, not proof of training provenance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
