import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't23-closed-status', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Mistral Discovery', 'quote': 'closed rivals'}


def check(ctx):
    return ctx.require('mistral', r'closed(?:-weight)? (?:models|rivals).*Muse Wonder\s*Full.*Gemini 4 Argon', note='The flattened charts list names and scores but do not explicitly label their weight availability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
