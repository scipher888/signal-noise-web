import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-commercial-line', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok distillation', 'quote': "Training a rival coding model on a supplier's outputs through proxy workarounds crosses a clear commercial line"}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Anthropic’s terms of service don’t allow it'), 'The commercial judgment is editorial; the underlying conduct is reported, not adjudicated here.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
