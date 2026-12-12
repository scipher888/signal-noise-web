import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-injectbench-outcomes', 'artifact': 'episode', 'type': 'comparison', 'story': 'InjectBench', 'quote': 'in InjectBench, agent injectors hijacked workers where inexperienced humans could not keep up'}


def check(ctx):
    return ctx.require('metr', r'In InjectBench, .*many injector agents succeeded, even against very strong workers', r'Two humans without prior experience in prompt injection were unable to divert the worker agent', r'the human baseliners could not keep up with the worker model’s activity', note='Success means diversion to a side task, not general control of a worker.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
