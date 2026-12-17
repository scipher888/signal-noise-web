import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-patch-queues', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Titanium', 'quote': 'Automated bug discovery is already outrunning human patch queues'}


def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'pipeline for identifying and patching vulnerabilities landed over 2,000 security fixes in 2026'), 'Need comparable discovery and patch-throughput evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
