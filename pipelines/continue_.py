from pipelines.base import Pipeline, PipelineStep


def create(args=None):
    steps = {
        "continue": PipelineStep(
            name="continue",
            instruction="continue",
            tool=None,
            next={"default": None}
        ),
    }
    return Pipeline.create("continue", steps, "continue", args)
