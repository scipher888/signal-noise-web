import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-grok-highest', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'led by Grok four point two zero at fifty-four percent'}


def check(ctx):
    return ctx.require('multi', r'Grok 4\.20 is perhaps the most extreme example.*all the models tested', r'238 conversations the model relishes harm in 128 \(54%\)', note='54% is from the separate 238-chat collection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
