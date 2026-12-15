import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-astra-recaps', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'GPT-6.3 Astra gave upbeat literal cron recaps and stopped'}


def check(ctx):
    return ctx.require('silent', r'GPT-6\.3 Astra \(0/3 autonomous; literal cron recap\)', r'Upbeat literal cron recap \(0/3\)', r'framed every reply around the December cron test.*and stopped')


if __name__ == '__main__':
    run_cli(CLAIM, check)
