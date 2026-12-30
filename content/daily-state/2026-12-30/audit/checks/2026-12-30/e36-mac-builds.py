import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-mac-builds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'recent Mac builds of Claude Desktop'}


def check(ctx):
    a = ctx.find('gocacheme', r'I checked Claude Desktop 20\.3155\.2 on my Mac')
    b = ctx.find('kimmonismus', r'I tested the latest version of Claude Desktop \(20\.10192\.1\) on my own Mac')
    return ctx.ok('gocacheme', a, b) if a and b else ctx.need('gocacheme', a, 'Verify both claimed Mac builds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
