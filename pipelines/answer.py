from pipelines.base import Pipeline, PipelineStep


def create(args=None):
    steps = {
        "answer": PipelineStep(
            name="answer",
            instruction="answer",
            tool=None,
            next={"default": None}
        ),
    }
    return Pipeline.create("answer", steps, "answer", args)
