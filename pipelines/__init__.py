import json
import sys

import utils
from pipelines import learn, done, answer, ask, repeat
from pipelines import continue_ as continue_pipeline

PIPELINES = {
    "learn": learn.create,
    "done": done.create,
    "answer": answer.create,
    "ask": ask.create,
    "repeat": repeat.create,
    "continue": continue_pipeline.create,
}


def start(name: str, args=None):
    if name not in PIPELINES:
        return None

    pipeline = PIPELINES[name](args)
    return pipeline.start()


if __name__ == '__main__':
    action = sys.argv[1]

    if action == "start":
        hook_input = json.loads(sys.stdin.read())
        prompt = hook_input.get('prompt', '')
        parsed = utils.parse_command(prompt)

        result = None
        if parsed and parsed['command'] in PIPELINES:
            result = start(parsed['command'], parsed['args'])

        if result:
            print(json.dumps(result, indent=2))
