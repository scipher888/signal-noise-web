import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-streaming-configuration', 'artifact': 'episode', 'type': 'attribution', 'story': 'Offline Ergo', 'quote': 'streaming unmodified four-bit weights across three solid-state drives at nearly four gigabytes per second'}


def check(ctx):
    return ctx.require('open', r'four-bit \(MXFP4\) expert weights and no further\s+quantization or pruning', r'The model is read from the drives while it runs, from three drives at once, at\s+nearly four gigabytes a second', r'DrivesInternal: Micron 2500 1 TB NVMe\. External: two SSK 1 TB portable SSDs', note='Four-bit describes the expert weights, not every weight in the model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
