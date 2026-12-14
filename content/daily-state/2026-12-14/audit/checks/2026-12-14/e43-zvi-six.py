import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-zvi-six', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Analysts including Zvi Mowshowitz also highlighted that six of eight safety claims grew weaker in the update'}


def check(ctx):
    return ctx.require('thezvi', r'Lining up this update with the previous report, how are our eight safety claims doing', r'Six out of eight arguments are now weaker than they were before', r'(?:other analysts|analysts including).*six out of eight', note='The supplied commentary establishes Zvi’s tally but not the plural attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
