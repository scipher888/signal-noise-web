import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-license-threshold', 'artifact': 'episode', 'type': 'qualifier', 'story': 'NemoChonks', 'quote': 'requires a separate commercial deal for Model-as-a-Service hosters or firms above one billion dollars in annual revenue'}


def check(ctx):
    return ctx.require('artificialanlys', r'operating a Model-as-a-Service business, or use by organizations with annual revenue above \$1B, requires a separate commercial license with Mistral')


if __name__ == '__main__':
    run_cli(CLAIM, check)
