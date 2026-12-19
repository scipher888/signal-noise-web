import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-mccandlish-announcement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Sam McCandlish announced yesterday that starting with its next Opus model, Anthropic will block Claude from assisting with large language model pretraining research'}


def check(ctx):
    if not ctx.art_has(r'December 19th, 2026'):
        return ctx.need(None, None, 'Cannot resolve yesterday without the episode date.')
    return ctx.require('anthropic', r'Published\s*Dec 18, 2026', r'By Sam McCandlish', r'expanding safeguards on the use of Claude for AI research', r'Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
